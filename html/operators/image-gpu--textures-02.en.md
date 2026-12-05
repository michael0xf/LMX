# Textures, images and samplers — 2

Textures, images and samplers — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70158) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glMultiTexGendEXT`](../../docs/core_catalog/bindings/image.lm2#L79963)
- [`image\gpu\glMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L79964)
- [`image\gpu\glMultiTexGenfEXT`](../../docs/core_catalog/bindings/image.lm2#L79965)
- [`image\gpu\glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79966)
- [`image\gpu\glMultiTexGeniEXT`](../../docs/core_catalog/bindings/image.lm2#L79967)
- [`image\gpu\glMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L79968)
- [`image\gpu\glPathTexGenNV`](../../docs/core_catalog/bindings/image.lm2#L80119)
- [`image\gpu\glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L80130)
- [`image\gpu\glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L80131)
- [`image\gpu\glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/image.lm2#L80132)
- [`image\gpu\glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L80133)
- [`image\gpu\glPixelTexGenSGIX`](../../docs/core_catalog/bindings/image.lm2#L80134)
- [`image\gpu\glTexGend`](../../docs/core_catalog/bindings/image.lm2#L80748)
- [`image\gpu\glTexGendv`](../../docs/core_catalog/bindings/image.lm2#L80749)
- [`image\gpu\glTexGenf`](../../docs/core_catalog/bindings/image.lm2#L80750)
- [`image\gpu\glTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L80751)
- [`image\gpu\glTexGeni`](../../docs/core_catalog/bindings/image.lm2#L80752)
- [`image\gpu\glTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L80753)
- [`image\gpu\glTexGenxOES`](../../docs/core_catalog/bindings/image.lm2#L80754)
- [`image\gpu\glTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L80755)
- [`image\gpu\glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L80759)
- [`image\gpu\glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L80763)
- [`image\gpu\glTexStorage1D`](../../docs/core_catalog/bindings/image.lm2#L80782)
- [`image\gpu\glTexStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L80783)
- [`image\gpu\glTexStorage2D`](../../docs/core_catalog/bindings/image.lm2#L80784)
- [`image\gpu\glTexStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L80785)
- [`image\gpu\glTexStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L80786)
- [`image\gpu\glTexStorage3D`](../../docs/core_catalog/bindings/image.lm2#L80787)
- [`image\gpu\glTexStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L80788)
- [`image\gpu\glTexStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L80789)
- [`image\gpu\glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/image.lm2#L80790)
- [`image\gpu\glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/image.lm2#L80791)
- [`image\gpu\glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/image.lm2#L80792)
- [`image\gpu\glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L80793)
- [`image\gpu\glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L80794)
- [`image\gpu\glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L80795)
- [`image\gpu\glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L80796)
- [`image\gpu\glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L80797)
- [`image\gpu\glTexStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L80798)
- [`image\gpu\glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L80818)
- [`image\gpu\glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L80821)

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

- [`image\gpu\glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L79969)
- [`image\gpu\glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L79970)
- [`image\gpu\glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L79971)
- [`image\gpu\glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L79979)
- [`image\gpu\glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L79980)
- [`image\gpu\glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L79981)
- [`image\gpu\glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L79986)
- [`image\gpu\glTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L80756)
- [`image\gpu\glTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L80757)
- [`image\gpu\glTexImage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L80758)
- [`image\gpu\glTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L80760)
- [`image\gpu\glTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L80761)
- [`image\gpu\glTexImage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L80762)
- [`image\gpu\glTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L80764)
- [`image\gpu\glTexImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L80765)
- [`image\gpu\glTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L80799)
- [`image\gpu\glTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L80800)
- [`image\gpu\glTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L80801)
- [`image\gpu\glTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L80802)
- [`image\gpu\glTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L80803)
- [`image\gpu\glTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L80804)
- [`image\gpu\glTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L80805)
- [`image\gpu\glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L80806)
- [`image\gpu\glTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L80816)
- [`image\gpu\glTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L80817)
- [`image\gpu\glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L80819)
- [`image\gpu\glTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L80820)
- [`image\gpu\glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L80822)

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

- [`image\gpu\glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L79972)
- [`image\gpu\glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79973)
- [`image\gpu\glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L79974)
- [`image\gpu\glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79975)
- [`image\gpu\glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L79976)
- [`image\gpu\glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79977)
- [`image\gpu\glSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L80499)
- [`image\gpu\glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L80500)
- [`image\gpu\glSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L80501)
- [`image\gpu\glSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L80502)
- [`image\gpu\glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L80503)
- [`image\gpu\glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L80504)
- [`image\gpu\glSamplerParameterf`](../../docs/core_catalog/bindings/image.lm2#L80505)
- [`image\gpu\glSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L80506)
- [`image\gpu\glSamplerParameteri`](../../docs/core_catalog/bindings/image.lm2#L80507)
- [`image\gpu\glSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L80508)
- [`image\gpu\glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L80654)
- [`image\gpu\glTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L80655)
- [`image\gpu\glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L80747)
- [`image\gpu\glTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L80769)
- [`image\gpu\glTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L80770)
- [`image\gpu\glTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L80771)
- [`image\gpu\glTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L80772)
- [`image\gpu\glTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L80773)
- [`image\gpu\glTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L80774)
- [`image\gpu\glTexParameterf`](../../docs/core_catalog/bindings/image.lm2#L80775)
- [`image\gpu\glTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L80776)
- [`image\gpu\glTexParameteri`](../../docs/core_catalog/bindings/image.lm2#L80777)
- [`image\gpu\glTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L80778)
- [`image\gpu\glTexParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L80779)
- [`image\gpu\glTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L80780)
- [`image\gpu\glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L80815)
- [`image\gpu\glTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L80828)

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

- [`image\gpu\glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/image.lm2#L79889)
- [`image\gpu\glMultiTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L79890)
- [`image\gpu\glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/image.lm2#L79891)
- [`image\gpu\glMultiTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L79892)
- [`image\gpu\glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/image.lm2#L79893)
- [`image\gpu\glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L79894)
- [`image\gpu\glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L79895)
- [`image\gpu\glMultiTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L79896)
- [`image\gpu\glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/image.lm2#L79897)
- [`image\gpu\glMultiTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L79898)
- [`image\gpu\glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/image.lm2#L79899)
- [`image\gpu\glMultiTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L79900)
- [`image\gpu\glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/image.lm2#L79901)
- [`image\gpu\glMultiTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L79902)
- [`image\gpu\glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/image.lm2#L79903)
- [`image\gpu\glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L79904)
- [`image\gpu\glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L79905)
- [`image\gpu\glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L79906)
- [`image\gpu\glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L79907)
- [`image\gpu\glMultiTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L79908)
- [`image\gpu\glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/image.lm2#L79909)
- [`image\gpu\glMultiTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L79910)
- [`image\gpu\glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/image.lm2#L79911)
- [`image\gpu\glMultiTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L79912)
- [`image\gpu\glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/image.lm2#L79913)
- [`image\gpu\glMultiTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L79914)
- [`image\gpu\glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/image.lm2#L79915)
- [`image\gpu\glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L79916)
- [`image\gpu\glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L79917)
- [`image\gpu\glMultiTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L79918)
- [`image\gpu\glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/image.lm2#L79919)
- [`image\gpu\glMultiTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L79920)
- [`image\gpu\glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/image.lm2#L79921)
- [`image\gpu\glMultiTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L79922)
- [`image\gpu\glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/image.lm2#L79923)
- [`image\gpu\glMultiTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L79924)
- [`image\gpu\glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/image.lm2#L79925)
- [`image\gpu\glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L79926)
- [`image\gpu\glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L79927)
- [`image\gpu\glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L79928)
- [`image\gpu\glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L79929)
- [`image\gpu\glMultiTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L79930)
- [`image\gpu\glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/image.lm2#L79931)
- [`image\gpu\glMultiTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L79932)
- [`image\gpu\glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/image.lm2#L79933)
- [`image\gpu\glMultiTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L79934)
- [`image\gpu\glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/image.lm2#L79935)
- [`image\gpu\glMultiTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L79936)
- [`image\gpu\glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/image.lm2#L79937)
- [`image\gpu\glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L79938)
- [`image\gpu\glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L79939)
- [`image\gpu\glMultiTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L79940)
- [`image\gpu\glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/image.lm2#L79941)
- [`image\gpu\glMultiTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L79942)
- [`image\gpu\glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/image.lm2#L79943)
- [`image\gpu\glMultiTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L79944)
- [`image\gpu\glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/image.lm2#L79945)
- [`image\gpu\glMultiTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L79946)
- [`image\gpu\glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/image.lm2#L79947)
- [`image\gpu\glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L79948)
- [`image\gpu\glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L79949)
- [`image\gpu\glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L79950)
- [`image\gpu\glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L79951)
- [`image\gpu\glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L79952)
- [`image\gpu\glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L79953)
- [`image\gpu\glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L79954)
- [`image\gpu\glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L79955)
- [`image\gpu\glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L79956)
- [`image\gpu\glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L79957)
- [`image\gpu\glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L79958)
- [`image\gpu\glPassTexCoordATI`](../../docs/core_catalog/bindings/image.lm2#L80092)
- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80465)
- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80466)
- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80467)
- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80468)
- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80469)
- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80470)
- [`image\gpu\glTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L80656)
- [`image\gpu\glTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L80657)
- [`image\gpu\glTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L80658)
- [`image\gpu\glTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L80659)
- [`image\gpu\glTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L80660)
- [`image\gpu\glTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L80661)
- [`image\gpu\glTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L80662)
- [`image\gpu\glTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L80663)
- [`image\gpu\glTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L80664)
- [`image\gpu\glTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L80665)
- [`image\gpu\glTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L80666)
- [`image\gpu\glTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L80667)
- [`image\gpu\glTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L80668)
- [`image\gpu\glTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L80669)
- [`image\gpu\glTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L80670)
- [`image\gpu\glTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L80671)
- [`image\gpu\glTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L80672)
- [`image\gpu\glTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L80673)
- [`image\gpu\glTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L80674)
- [`image\gpu\glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80675)
- [`image\gpu\glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80676)
- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80677)
- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80678)
- [`image\gpu\glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80679)
- [`image\gpu\glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80680)
- [`image\gpu\glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80681)
- [`image\gpu\glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80682)
- [`image\gpu\glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80683)
- [`image\gpu\glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80684)
- [`image\gpu\glTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L80685)
- [`image\gpu\glTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L80686)
- [`image\gpu\glTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L80687)
- [`image\gpu\glTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L80688)
- [`image\gpu\glTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L80689)
- [`image\gpu\glTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L80690)
- [`image\gpu\glTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L80691)
- [`image\gpu\glTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L80692)
- [`image\gpu\glTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L80693)
- [`image\gpu\glTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L80694)
- [`image\gpu\glTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L80695)
- [`image\gpu\glTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L80696)
- [`image\gpu\glTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L80697)
- [`image\gpu\glTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L80698)
- [`image\gpu\glTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L80699)
- [`image\gpu\glTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L80700)
- [`image\gpu\glTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L80701)
- [`image\gpu\glTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L80702)
- [`image\gpu\glTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L80703)
- [`image\gpu\glTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L80704)
- [`image\gpu\glTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L80705)
- [`image\gpu\glTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L80706)
- [`image\gpu\glTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L80707)
- [`image\gpu\glTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L80708)
- [`image\gpu\glTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L80709)
- [`image\gpu\glTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L80710)
- [`image\gpu\glTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L80711)
- [`image\gpu\glTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L80712)
- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L80713)
- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80714)
- [`image\gpu\glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L80715)
- [`image\gpu\glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80716)
- [`image\gpu\glTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L80717)
- [`image\gpu\glTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L80718)
- [`image\gpu\glTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L80719)
- [`image\gpu\glTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L80720)
- [`image\gpu\glTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L80721)
- [`image\gpu\glTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L80722)
- [`image\gpu\glTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L80723)
- [`image\gpu\glTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L80724)
- [`image\gpu\glTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L80725)
- [`image\gpu\glTexCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L80726)
- [`image\gpu\glTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L80727)
- [`image\gpu\glTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L80728)
- [`image\gpu\glTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L80729)
- [`image\gpu\glTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L80730)
- [`image\gpu\glTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L80731)
- [`image\gpu\glTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L80732)
- [`image\gpu\glTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L80733)
- [`image\gpu\glTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L80734)
- [`image\gpu\glTexCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L80735)
- [`image\gpu\glTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L80736)
- [`image\gpu\glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L80737)
- [`image\gpu\glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L80738)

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

- [`image\gpu\glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/image.lm2#L79959)
- [`image\gpu\glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79960)
- [`image\gpu\glMultiTexEnviEXT`](../../docs/core_catalog/bindings/image.lm2#L79961)
- [`image\gpu\glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L79962)
- [`image\gpu\glPrioritizeTextures`](../../docs/core_catalog/bindings/image.lm2#L80185)
- [`image\gpu\glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L80186)
- [`image\gpu\glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/image.lm2#L80187)
- [`image\gpu\glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L80591)
- [`image\gpu\glTexEnvf`](../../docs/core_catalog/bindings/image.lm2#L80739)
- [`image\gpu\glTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L80740)
- [`image\gpu\glTexEnvi`](../../docs/core_catalog/bindings/image.lm2#L80741)
- [`image\gpu\glTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L80742)
- [`image\gpu\glTexEnvxOES`](../../docs/core_catalog/bindings/image.lm2#L80743)
- [`image\gpu\glTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L80744)
- [`image\gpu\glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L80814)
- [`image\gpu\glTextureLightEXT`](../../docs/core_catalog/bindings/image.lm2#L80823)
- [`image\gpu\glTextureMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L80824)
- [`image\gpu\glTextureNormalEXT`](../../docs/core_catalog/bindings/image.lm2#L80825)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `buffer`, `memory`, `offset`, `size` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |
| `level`, `layer`, `xoffset`, `yoffset`, `zoffset`, `width`, `height`, `depth`, `commit` | Sparse-texture region and whether its pages are committed or released. |

- [`image\gpu\glTexAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L80646)
- [`image\gpu\glTexBuffer`](../../docs/core_catalog/bindings/image.lm2#L80647)
- [`image\gpu\glTexBufferARB`](../../docs/core_catalog/bindings/image.lm2#L80648)
- [`image\gpu\glTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L80649)
- [`image\gpu\glTexBufferOES`](../../docs/core_catalog/bindings/image.lm2#L80650)
- [`image\gpu\glTexBufferRange`](../../docs/core_catalog/bindings/image.lm2#L80651)
- [`image\gpu\glTexBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L80652)
- [`image\gpu\glTexBufferRangeOES`](../../docs/core_catalog/bindings/image.lm2#L80653)
- [`image\gpu\glTexPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L80766)
- [`image\gpu\glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L80767)
- [`image\gpu\glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L80768)
- [`image\gpu\glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L80807)
- [`image\gpu\glTextureBuffer`](../../docs/core_catalog/bindings/image.lm2#L80810)
- [`image\gpu\glTextureBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L80811)
- [`image\gpu\glTextureBufferRange`](../../docs/core_catalog/bindings/image.lm2#L80812)
- [`image\gpu\glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L80813)
- [`image\gpu\glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L80826)
- [`image\gpu\glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L80827)

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ref`, `target` | Equal-sized input images: GL_R8 or an EGLImage with a luminance plane. Dimensions are multiples of the motion-search block size. |
| `output` | GL_RGBA16F output texture with one texel per search block. R/G receives X/Y displacement in pixels. |
| `mask` | GL_R8UI texture matching output dimensions. Zero skips the corresponding block; a nonzero texel enables it. |

- [`image\gpu\glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/image.lm2#L80745)
- [`image\gpu\glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/image.lm2#L80746)

<a id="family-textures-coordinates-extra"></a>
### Texture coordinates and matrix

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `u`, `v` | Two texture coordinates of the current vertex. The texture-matrix selection method takes no arguments. |

- [`image\gpu\sgl_t2f`](../../docs/core_catalog/bindings/image.lm2#L81860)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
