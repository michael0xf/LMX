# Framebuffers and render targets

Framebuffers and render targets — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-framebuffers"></a>
## Framebuffers and render targets

A framebuffer selects the destinations for color, depth and stencil. Attach images or renderbuffers, check completeness and begin rendering. The result can then be presented, copied or sampled as a texture.

For example, one pass renders a scene into a texture and a second pass samples that image. The first pass’s target and the second pass’s input must identify the matching resource.

<a id="family-framebuffers-pass"></a>
### Beginning a pass and choosing a target

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer`, `fb`, `renderbuffer`, `renderbuffers`, `target`, `renderbuffertarget` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `renderer`, `command_buffer`, `render_pass`, `pass`, `desc` | Renderer/command buffer and description of the render pass to begin. |
| `color_target_infos`, `num_color_targets`, `depth_stencil_target_info` | Color-target array and count, plus a separate depth/stencil-target description. |
| `texture`, `image`, `attachment`, `texunit` | Image/texture, framebuffer attachment point and texture unit. |
| `width`, `height`, `internalformat`, `samples`, `colorSamples`, `coverageSamples`, `storageSamples` | Dimensions and storage format; sample parameters specify color, coverage or storage sample counts. |
| `n`, `maxRenderbuffers`, `numRenderbuffers`, `pname`, `params` | Object count/list capacity and returned count, or selected renderbuffer property. |

- [`image\gpu\BeginGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L8286) — Begins a render pass on a command buffer.
- [`image\gpu\EndGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L27763) — Ends the given render pass.
- [`image\gpu\GetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L27831) — Get the current render target.
- [`image\gpu\SetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L28036) — Set a texture as the current rendering target.
- [`image\gpu\glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/image.lm2#L24587)
- [`image\gpu\glBindFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L31724)
- [`image\gpu\glBindFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31729)
- [`image\gpu\glBindRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L31983)
- [`image\gpu\glBindRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31988)
- [`image\gpu\glCreateRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L5039)
- [`image\gpu\glDeleteRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L5044)
- [`image\gpu\glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L5049)
- [`image\gpu\glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/image.lm2#L13943)
- [`image\gpu\glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L7442)
- [`image\gpu\glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L31676)
- [`image\gpu\glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31681)
- [`image\gpu\glGenRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L5054)
- [`image\gpu\glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L5059)
- [`image\gpu\glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L20887)
- [`image\gpu\glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L20892)
- [`image\gpu\glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21535)
- [`image\gpu\glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L21540)
- [`image\gpu\glIsRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L31310)
- [`image\gpu\glIsRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31315)
- [`image\gpu\glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32233)
- [`image\gpu\glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L29844)
- [`image\gpu\glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L29849)
- [`image\gpu\glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L17538)
- [`image\gpu\glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L17543)
- [`image\gpu\glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L12529)
- [`image\gpu\glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L10946)
- [`image\gpu\glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/image.lm2#L10931)
- [`image\gpu\glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L12534)
- [`image\gpu\glRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L17556)
- [`image\gpu\glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L17561)
- [`image\gpu\glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L12567)
- [`image\gpu\glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/image.lm2#L12572)
- [`image\gpu\glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/image.lm2#L12577)
- [`image\gpu\glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L10976)
- [`image\gpu\glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L10961)
- [`image\gpu\glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L12582)
- [`image\gpu\glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L12587)
- [`image\gpu\glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L12592)
- [`image\gpu\glTexRenderbufferNV`](../../docs/core_catalog/bindings/image.lm2#L31993)
- [`image\gpu\glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32170)
- [`image\gpu\sfb_render`](../../docs/core_catalog/bindings/image.lm2#L64910)
- [`image\gpu\sfb_render_ex`](../../docs/core_catalog/bindings/image.lm2#L63830)
- [`image\gpu\sg_begin_pass`](../../docs/core_catalog/bindings/image.lm2#L65625)
- [`image\gpu\sg_end_pass`](../../docs/core_catalog/bindings/image.lm2#L64417)
- [`image\gpu\sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L64517)

<a id="family-framebuffers-lifetime"></a>
### Creation and release

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `fb`, `framebuffers`, `n`, `desc` | Framebuffer or ID array and count; desc describes attached images. Creation fills IDs, deletion reads them. |

- [`image\gpu\glCreateFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L4816)
- [`image\gpu\glDeleteFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L4821)
- [`image\gpu\glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L4826)
- [`image\gpu\glGenFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L4831)
- [`image\gpu\glGenFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L4836)
- [`image\gpu\sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L64890)
- [`image\gpu\sfb_make_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L65413)

<a id="family-framebuffers-attachments"></a>
### Attachments and storage

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer`, `target` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `attachment`, `texture`, `textarget`, `level`, `layer`, `face`, `zoffset` | Attachment point, texture, mip level and image layer/face. |
| `baseViewIndex`, `numViews`, `samples` | First multiview layer, view count and multisample count. |
| `pname`, `params`, `size`, `xscale`, `yscale` | Selected attachment property, output data and per-axis resolution scale. |

- [`image\gpu\glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L9013)
- [`image\gpu\glFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L22382)
- [`image\gpu\glFramebufferTexture1D`](../../docs/core_catalog/bindings/image.lm2#L24087)
- [`image\gpu\glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L24092)
- [`image\gpu\glFramebufferTexture2D`](../../docs/core_catalog/bindings/image.lm2#L24097)
- [`image\gpu\glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L24180)
- [`image\gpu\glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L24102)
- [`image\gpu\glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L24133)
- [`image\gpu\glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L24138)
- [`image\gpu\glFramebufferTexture3D`](../../docs/core_catalog/bindings/image.lm2#L24153)
- [`image\gpu\glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L24158)
- [`image\gpu\glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/image.lm2#L24163)
- [`image\gpu\glFramebufferTextureARB`](../../docs/core_catalog/bindings/image.lm2#L22387)
- [`image\gpu\glFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L22392)
- [`image\gpu\glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/image.lm2#L22943)
- [`image\gpu\glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L22948)
- [`image\gpu\glFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L22489)
- [`image\gpu\glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/image.lm2#L22494)
- [`image\gpu\glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L22564)
- [`image\gpu\glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L22499)
- [`image\gpu\glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L22580)
- [`image\gpu\glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L22515)
- [`image\gpu\glFramebufferTextureOES`](../../docs/core_catalog/bindings/image.lm2#L22397)
- [`image\gpu\glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L23657)
- [`image\gpu\glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L23662)
- [`image\gpu\glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L31579)
- [`image\gpu\glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L23358)
- [`image\gpu\glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L23363)
- [`image\gpu\glNamedFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L22338)
- [`image\gpu\glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L24068)
- [`image\gpu\glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L24073)
- [`image\gpu\glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L24118)
- [`image\gpu\glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L22343)
- [`image\gpu\glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L22929)
- [`image\gpu\glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L22456)
- [`image\gpu\glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L22461)

<a id="family-framebuffers-copy"></a>
### Copying and clearing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer`, `target` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `readFramebuffer`, `drawFramebuffer`, `srcGpu`, `dstGpu` | Source and destination framebuffers; GPU IDs for cross-device copies. |
| `srcX0`, `srcY0`, `srcX1`, `srcY1`, `dstX0`, `dstY0`, `dstX1`, `dstY1`, `x`, `y`, `width`, `height` | Source/destination rectangles, or the region whose contents may be discarded. |
| `mask`, `filter` | Color/depth/stencil mask and blit scaling filter. |
| `buffer`, `drawbuffer`, `value`, `depth`, `stencil` | Selected color/auxiliary buffer and clear values. |
| `attachments`, `numAttachments` | Attachments to invalidate and their count. |

- [`image\gpu\glBlitFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L3762)
- [`image\gpu\glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/image.lm2#L3767)
- [`image\gpu\glBlitFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L3772)
- [`image\gpu\glBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L3777)
- [`image\gpu\glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L17763)
- [`image\gpu\glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/image.lm2#L18384)
- [`image\gpu\glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/image.lm2#L18398)
- [`image\gpu\glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/image.lm2#L18403)
- [`image\gpu\glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/image.lm2#L18408)
- [`image\gpu\glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L11798)
- [`image\gpu\glInvalidateFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L11803)
- [`image\gpu\glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/image.lm2#L11400)
- [`image\gpu\glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/image.lm2#L11927)
- [`image\gpu\glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L11943)
- [`image\gpu\glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L17784)
- [`image\gpu\glClear`](../../docs/core_catalog/bindings/image.lm2#L30332)

<a id="family-framebuffers-query"></a>
### Completeness and properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer`, `target` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `pname`, `param`, `params`, `values` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `framebuffers`, `maxFramebuffers`, `numFramebuffers` | Framebuffer output array, capacity and returned object count. |
| `numsamples`, `pixelindex`, `size` | Sample count, pixel index and output sample-position array size. |

- [`image\gpu\glCheckFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L31534)
- [`image\gpu\glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L31539)
- [`image\gpu\glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L29898)
- [`image\gpu\glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L29903)
- [`image\gpu\glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L7377)
- [`image\gpu\glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L24289)
- [`image\gpu\glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21430)
- [`image\gpu\glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L20217)
- [`image\gpu\glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/image.lm2#L21435)
- [`image\gpu\glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L24249)
- [`image\gpu\glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L20205)
- [`image\gpu\glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L20222)
- [`image\gpu\glIsFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L29826)
- [`image\gpu\glIsFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L29831)
- [`image\gpu\glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24847)

<a id="family-framebuffers-destination"></a>
### Read and draw buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `buf`, `bufs`, `n`, `src`, `mode` | Selected read buffer, or draw-buffer array and count. |
| `index`, `indices`, `location` | Target indices and corresponding shader output locations. |

- [`image\gpu\glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L29871)
- [`image\gpu\glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L11383)
- [`image\gpu\glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L29876)
- [`image\gpu\glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L29860)
- [`image\gpu\glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L11388)
- [`image\gpu\glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L29887)
- [`image\gpu\glDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L30459)
- [`image\gpu\glDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L4759)
- [`image\gpu\glDrawBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L4764)
- [`image\gpu\glDrawBuffersATI`](../../docs/core_catalog/bindings/image.lm2#L4769)
- [`image\gpu\glDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L4774)
- [`image\gpu\glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L5371)
- [`image\gpu\glDrawBuffersNV`](../../docs/core_catalog/bindings/image.lm2#L4779)
- [`image\gpu\glReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L30504)
- [`image\gpu\glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L8953)
- [`image\gpu\glReadBufferNV`](../../docs/core_catalog/bindings/image.lm2#L30509)

<a id="family-framebuffers-parameters"></a>
### Framebuffer parameters and sample locations

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer`, `target` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `pname`, `param`, `values` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `count`, `start`, `numsamples`, `pixelindex`, `v`, `gpu` | Sample-position count/range start, pixel/GPU index and coordinate array. |
| `numLayers`, `layer`, `focalPointsPerLayer`, `focalPoint`, `focalX`, `focalY`, `gainX`, `gainY`, `foveaArea` | Foveated-rendering layers/focal points: point count, coordinates, gain and high-detail area. |
| `requestedFeatures`, `providedFeatures` | Requested and actually available foveated-rendering flags. |

- [`image\gpu\glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/image.lm2#L24356)
- [`image\gpu\glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L23220)
- [`image\gpu\glFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L17457)
- [`image\gpu\glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/image.lm2#L17462)
- [`image\gpu\glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L18652)
- [`image\gpu\glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L18657)
- [`image\gpu\glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L23757)
- [`image\gpu\glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L22688)
- [`image\gpu\glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L17314)
- [`image\gpu\glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L17319)
- [`image\gpu\glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L18421)
- [`image\gpu\glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L18426)
- [`image\gpu\glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L23376)

<a id="family-framebuffers-managed"></a>
### Framebuffer setup and resizing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `fb`, `desc` | Framebuffer and its attachment/state description. |

- [`image\gpu\sfb_resize`](../../docs/core_catalog/bindings/image.lm2#L63835)
- [`image\gpu\sfb_setup`](../../docs/core_catalog/bindings/image.lm2#L65418)
- [`image\gpu\sfb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L64347)
- [`image\gpu\sfb_update`](../../docs/core_catalog/bindings/image.lm2#L63840)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
