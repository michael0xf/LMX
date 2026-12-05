# Framebuffers and render targets

Framebuffers and render targets — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-framebuffers"></a>
## Framebuffers and render targets

A framebuffer selects the destinations for color, depth and stencil. Attach images or renderbuffers, check completeness and begin rendering. The result can then be presented, copied or sampled as a texture.

For example, one pass renders a scene into a texture and a second pass samples that image. The first pass’s target and the second pass’s input must identify the matching resource.

<a id="family-framebuffers-pass"></a>
### Beginning a pass and choosing a target

- `image\gpu\SDL_BeginGPURenderPass` — Begins a render pass on a command buffer.
- `image\gpu\SDL_EndGPURenderPass` — Ends the given render pass.
- `image\gpu\SDL_GetRenderTarget` — Get the current render target.
- `image\gpu\SDL_SetRenderTarget` — Set a texture as the current rendering target.
- `image\gpu\glApplyFramebufferAttachmentCMAAINTEL`
- `image\gpu\glBindFramebuffer`
- `image\gpu\glBindFramebufferEXT`
- `image\gpu\glBindRenderbuffer`
- `image\gpu\glBindRenderbufferEXT`
- `image\gpu\glCreateRenderbuffers`
- `image\gpu\glDeleteRenderbuffers`
- `image\gpu\glDeleteRenderbuffersEXT`
- `image\gpu\glEGLImageTargetRenderbufferStorageOES`
- `image\gpu\glExtGetRenderbuffersQCOM`
- `image\gpu\glFramebufferRenderbuffer`
- `image\gpu\glFramebufferRenderbufferEXT`
- `image\gpu\glGenRenderbuffers`
- `image\gpu\glGenRenderbuffersEXT`
- `image\gpu\glGetNamedRenderbufferParameteriv`
- `image\gpu\glGetNamedRenderbufferParameterivEXT`
- `image\gpu\glGetRenderbufferParameteriv`
- `image\gpu\glGetRenderbufferParameterivEXT`
- `image\gpu\glIsRenderbuffer`
- `image\gpu\glIsRenderbufferEXT`
- `image\gpu\glMultiTexRenderbufferEXT`
- `image\gpu\glNamedFramebufferRenderbuffer`
- `image\gpu\glNamedFramebufferRenderbufferEXT`
- `image\gpu\glNamedRenderbufferStorage`
- `image\gpu\glNamedRenderbufferStorageEXT`
- `image\gpu\glNamedRenderbufferStorageMultisample`
- `image\gpu\glNamedRenderbufferStorageMultisampleAdvancedAMD`
- `image\gpu\glNamedRenderbufferStorageMultisampleCoverageEXT`
- `image\gpu\glNamedRenderbufferStorageMultisampleEXT`
- `image\gpu\glRenderbufferStorage`
- `image\gpu\glRenderbufferStorageEXT`
- `image\gpu\glRenderbufferStorageMultisample`
- `image\gpu\glRenderbufferStorageMultisampleANGLE`
- `image\gpu\glRenderbufferStorageMultisampleAPPLE`
- `image\gpu\glRenderbufferStorageMultisampleAdvancedAMD`
- `image\gpu\glRenderbufferStorageMultisampleCoverageNV`
- `image\gpu\glRenderbufferStorageMultisampleEXT`
- `image\gpu\glRenderbufferStorageMultisampleIMG`
- `image\gpu\glRenderbufferStorageMultisampleNV`
- `image\gpu\glTexRenderbufferNV`
- `image\gpu\glTextureRenderbufferEXT`
- `image\gpu\sfb_render`
- `image\gpu\sfb_render_ex`
- `image\gpu\sg_begin_pass`
- `image\gpu\sg_end_pass`
- `image\gpu\sg_wgpu_render_pass_encoder`

<a id="family-framebuffers-lifetime"></a>
### Creation and release

- `image\gpu\glCreateFramebuffers`
- `image\gpu\glDeleteFramebuffers`
- `image\gpu\glDeleteFramebuffersEXT`
- `image\gpu\glGenFramebuffers`
- `image\gpu\glGenFramebuffersEXT`
- `image\gpu\sfb_destroy_framebuffer`
- `image\gpu\sfb_make_framebuffer`

<a id="family-framebuffers-attachments"></a>
### Attachments and storage

- `image\gpu\glFramebufferPixelLocalStorageSizeEXT`
- `image\gpu\glFramebufferTexture`
- `image\gpu\glFramebufferTexture1D`
- `image\gpu\glFramebufferTexture1DEXT`
- `image\gpu\glFramebufferTexture2D`
- `image\gpu\glFramebufferTexture2DDownsampleIMG`
- `image\gpu\glFramebufferTexture2DEXT`
- `image\gpu\glFramebufferTexture2DMultisampleEXT`
- `image\gpu\glFramebufferTexture2DMultisampleIMG`
- `image\gpu\glFramebufferTexture3D`
- `image\gpu\glFramebufferTexture3DEXT`
- `image\gpu\glFramebufferTexture3DOES`
- `image\gpu\glFramebufferTextureARB`
- `image\gpu\glFramebufferTextureEXT`
- `image\gpu\glFramebufferTextureFaceARB`
- `image\gpu\glFramebufferTextureFaceEXT`
- `image\gpu\glFramebufferTextureLayer`
- `image\gpu\glFramebufferTextureLayerARB`
- `image\gpu\glFramebufferTextureLayerDownsampleIMG`
- `image\gpu\glFramebufferTextureLayerEXT`
- `image\gpu\glFramebufferTextureMultisampleMultiviewOVR`
- `image\gpu\glFramebufferTextureMultiviewOVR`
- `image\gpu\glFramebufferTextureOES`
- `image\gpu\glGetFramebufferAttachmentParameteriv`
- `image\gpu\glGetFramebufferAttachmentParameterivEXT`
- `image\gpu\glGetFramebufferPixelLocalStorageSizeEXT`
- `image\gpu\glGetNamedFramebufferAttachmentParameteriv`
- `image\gpu\glGetNamedFramebufferAttachmentParameterivEXT`
- `image\gpu\glNamedFramebufferTexture`
- `image\gpu\glNamedFramebufferTexture1DEXT`
- `image\gpu\glNamedFramebufferTexture2DEXT`
- `image\gpu\glNamedFramebufferTexture3DEXT`
- `image\gpu\glNamedFramebufferTextureEXT`
- `image\gpu\glNamedFramebufferTextureFaceEXT`
- `image\gpu\glNamedFramebufferTextureLayer`
- `image\gpu\glNamedFramebufferTextureLayerEXT`

<a id="family-framebuffers-copy"></a>
### Copying and clearing

- `image\gpu\glBlitFramebuffer`
- `image\gpu\glBlitFramebufferANGLE`
- `image\gpu\glBlitFramebufferEXT`
- `image\gpu\glBlitFramebufferNV`
- `image\gpu\glBlitNamedFramebuffer`
- `image\gpu\glClearNamedFramebufferfi`
- `image\gpu\glClearNamedFramebufferfv`
- `image\gpu\glClearNamedFramebufferiv`
- `image\gpu\glClearNamedFramebufferuiv`
- `image\gpu\glDiscardFramebufferEXT`
- `image\gpu\glInvalidateFramebuffer`
- `image\gpu\glInvalidateNamedFramebufferData`
- `image\gpu\glInvalidateNamedFramebufferSubData`
- `image\gpu\glInvalidateSubFramebuffer`
- `image\gpu\glMulticastBlitFramebufferNV`
- `image\gpu\glClear`

<a id="family-framebuffers-query"></a>
### Completeness and properties

- `image\gpu\glCheckFramebufferStatus`
- `image\gpu\glCheckFramebufferStatusEXT`
- `image\gpu\glCheckNamedFramebufferStatus`
- `image\gpu\glCheckNamedFramebufferStatusEXT`
- `image\gpu\glExtGetFramebuffersQCOM`
- `image\gpu\glGetFramebufferParameterfvAMD`
- `image\gpu\glGetFramebufferParameteriv`
- `image\gpu\glGetFramebufferParameterivEXT`
- `image\gpu\glGetFramebufferParameterivMESA`
- `image\gpu\glGetNamedFramebufferParameterfvAMD`
- `image\gpu\glGetNamedFramebufferParameteriv`
- `image\gpu\glGetNamedFramebufferParameterivEXT`
- `image\gpu\glIsFramebuffer`
- `image\gpu\glIsFramebufferEXT`
- `image\gpu\glResolveMultisampleFramebufferAPPLE`

<a id="family-framebuffers-destination"></a>
### Read and draw buffers

- `image\gpu\glFramebufferDrawBufferEXT`
- `image\gpu\glFramebufferDrawBuffersEXT`
- `image\gpu\glFramebufferReadBufferEXT`
- `image\gpu\glNamedFramebufferDrawBuffer`
- `image\gpu\glNamedFramebufferDrawBuffers`
- `image\gpu\glNamedFramebufferReadBuffer`
- `image\gpu\glDrawBuffer`
- `image\gpu\glDrawBuffers`
- `image\gpu\glDrawBuffersARB`
- `image\gpu\glDrawBuffersATI`
- `image\gpu\glDrawBuffersEXT`
- `image\gpu\glDrawBuffersIndexedEXT`
- `image\gpu\glDrawBuffersNV`
- `image\gpu\glReadBuffer`
- `image\gpu\glReadBufferIndexedEXT`
- `image\gpu\glReadBufferNV`

<a id="family-framebuffers-parameters"></a>
### Framebuffer parameters and sample locations

- `image\gpu\glFramebufferFoveationConfigQCOM`
- `image\gpu\glFramebufferFoveationParametersQCOM`
- `image\gpu\glFramebufferParameteri`
- `image\gpu\glFramebufferParameteriMESA`
- `image\gpu\glFramebufferSampleLocationsfvARB`
- `image\gpu\glFramebufferSampleLocationsfvNV`
- `image\gpu\glFramebufferSamplePositionsfvAMD`
- `image\gpu\glMulticastFramebufferSampleLocationsfvNV`
- `image\gpu\glNamedFramebufferParameteri`
- `image\gpu\glNamedFramebufferParameteriEXT`
- `image\gpu\glNamedFramebufferSampleLocationsfvARB`
- `image\gpu\glNamedFramebufferSampleLocationsfvNV`
- `image\gpu\glNamedFramebufferSamplePositionsfvAMD`

<a id="family-framebuffers-managed"></a>
### Framebuffer setup and resizing

- `image\gpu\sfb_resize`
- `image\gpu\sfb_setup`
- `image\gpu\sfb_shutdown`
- `image\gpu\sfb_update`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
