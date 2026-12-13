# Commands and graphics pipelines

Commands and graphics pipelines — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56224) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2633) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-commands"></a>
## Commands and graphics pipelines

A pipeline combines processing state; a command buffer records an ordered sequence of GPU work. Prepare resources, record commands in dependency order and submit them for execution.

<a id="family-commands-record"></a>
### Recording and submitting commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `cb`, `command_buffer`, `desc` | Command buffer or creation/submission description. |
| `state`, `states`, `n`, `size`, `tokenID`, `mode` | State object/array, entry count, command size and command token/mode. |

- [`image\gpu\glCreateStatesNV`](../../docs/core_catalog/bindings/image.lm2#L30552)

  **Call shape [`glCreateStatesNV`](../../docs/core_catalog/bindings/image.lm2#L30552):**

  ```lm2
  image\gpu\sdl\glCreateStatesNV(input_n input_states)
  ```

  Source: [SDL_opengl_glext.h:10036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10036) · [LMX adapter: image.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30545) · [gl.xml:10522](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61504481a477b1fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteStatesNV`](../../docs/core_catalog/bindings/image.lm2#L30962)

  **Call shape [`glDeleteStatesNV`](../../docs/core_catalog/bindings/image.lm2#L30962):**

  ```lm2
  image\gpu\sdl\glDeleteStatesNV(input_n input_states)
  ```

  Source: [SDL_opengl_glext.h:10037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10037) · [LMX adapter: image.lm2:30955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30955) · [gl.xml:10892](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10892)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bee1c983f9a3a29).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCommandHeaderNV`](../../docs/core_catalog/bindings/image.lm2#L23790)

  **Call shape [`glGetCommandHeaderNV`](../../docs/core_catalog/bindings/image.lm2#L23790):**

  ```lm2
  image\gpu\sdl\glGetCommandHeaderNV(input_tokenID input_size)
  ```

  Source: [SDL_opengl_glext.h:10040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10040) · [LMX adapter: image.lm2:23783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23783) · [gl.xml:13415](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13415)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c596e1873e1dff2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsStateNV`](../../docs/core_catalog/bindings/image.lm2#L9346)

  **Call shape [`glIsStateNV`](../../docs/core_catalog/bindings/image.lm2#L9346):**

  ```lm2
  image\gpu\sdl\glIsStateNV(input_state)
  ```

  Source: [SDL_opengl_glext.h:10038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10038) · [LMX adapter: image.lm2:9341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9341) · [gl.xml:17065](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bf4aec05381329b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStateCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L32171)

  **Call shape [`glStateCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L32171):**

  ```lm2
  image\gpu\sdl\glStateCaptureNV(input_state input_mode)
  ```

  Source: [SDL_opengl_glext.h:10039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10039) · [LMX adapter: image.lm2:32164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32164) · [gl.xml:23599](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23599)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8636e275507803aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_destroy_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L59402)

  destroy cmdbuf object

  **Call shape [`scb_destroy_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L59402):**

  ```lm2
  image\gpu\sokol\scb_destroy_cmdbuf(input_cb)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1284) · [LMX adapter: image.lm2:59397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59397)

  Source: [sokol_cmdbuf.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-410) · [LMX adapter: image.lm2:59397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59397) · [sokol_cmdbuf.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-411) · [LMX adapter: image.lm2:59397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59397)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_62571f3d562178bd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_make_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L58852)

  create a cmdbuf object

  **Call shape [`scb_make_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L58852):**

  ```lm2
  image\gpu\sokol\scb_make_cmdbuf(input_desc)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1270) · [LMX adapter: image.lm2:58846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58846)

  Source: [sokol_cmdbuf.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-408) · [LMX adapter: image.lm2:58846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58846) · [sokol_cmdbuf.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-409) · [LMX adapter: image.lm2:58846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58846)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6dbac76ff62de967).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_commit`](../../docs/core_catalog/bindings/image.lm2#L58643)

  **Call shape [`sg_commit`](../../docs/core_catalog/bindings/image.lm2#L58643):**

  ```lm2
  image\gpu\sokol\sg_commit()
  ```

  **Implementation in header:** [sokol_gfx.h:29857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29857) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gfx.h:6325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6325) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e1680854d18b5ae7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6325 (sokol: sg_commit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6325) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sg_mtl_command_queue`](../../docs/core_catalog/bindings/image.lm2#L58046)

  Metal: return __bridge-casted MTLCommandQueue

  **Call shape [`sg_mtl_command_queue`](../../docs/core_catalog/bindings/image.lm2#L58046):**

  ```lm2
  image\gpu\sokol\sg_mtl_command_queue()
  ```

  **Implementation in header:** [sokol_gfx.h:30696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30696) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_gfx.h:6569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6569) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_gfx.h:6570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6570) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d13017f1192edad6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6570 (sokol: sg_mtl_command_queue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6570) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

- [`image\gpu\sg_mtl_compute_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L58052)

  Metal: return __bridge-casted MTLComputeCommandEncoder when inside compute pass (otherwise zero)

  **Call shape [`sg_mtl_compute_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L58052):**

  ```lm2
  image\gpu\sokol\sg_mtl_compute_command_encoder()
  ```

  **Implementation in header:** [sokol_gfx.h:30684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30684) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_gfx.h:6567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6567) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_gfx.h:6568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6568) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_53d1e166447e156b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6568 (sokol: sg_mtl_compute_command_encoder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6568) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

- [`image\gpu\sg_reset_state_cache`](../../docs/core_catalog/bindings/image.lm2#L58669)

  **Call shape [`sg_reset_state_cache`](../../docs/core_catalog/bindings/image.lm2#L58669):**

  ```lm2
  image\gpu\sokol\sg_reset_state_cache()
  ```

  **Implementation in header:** [sokol_gfx.h:29868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29868) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gfx.h:6289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6289) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b34ef914245948fc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6289 (sokol: sg_reset_state_cache)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6289) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sg_wgpu_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L58070)

  WebGPU: return this frame's WGPUCommandEncoder

  **Call shape [`sg_wgpu_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L58070):**

  ```lm2
  image\gpu\sokol\sg_wgpu_command_encoder()
  ```

  **Implementation in header:** [sokol_gfx.h:30826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30826) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_gfx.h:6586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6586) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_gfx.h:6587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6587) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_522afd885b313bbe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6587 (sokol: sg_wgpu_command_encoder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6587) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

- [`image\gpu\sgl_end`](../../docs/core_catalog/bindings/image.lm2#L58732)

  **Call shape [`sgl_end`](../../docs/core_catalog/bindings/image.lm2#L58732):**

  ```lm2
  image\gpu\sokol\sgl_end()
  ```

  **Implementation in header:** [sokol_gl.h:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4046) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gl.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-937) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ede828c53c755b2d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:937 (sokol: sgl_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-937) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sgl_num_commands`](../../docs/core_catalog/bindings/image.lm2#L58192)

  **Call shape [`sgl_num_commands`](../../docs/core_catalog/bindings/image.lm2#L58192):**

  ```lm2
  image\gpu\sokol\sgl_num_commands()
  ```

  **Implementation in header:** [sokol_gl.h:3786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3786) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  Source: [sokol_gl.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-848) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a6dc6bb289b51c75).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:848 (sokol: sgl_num_commands)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-848) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

- [`image\gpu\AcquireGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L48676)

  Acquire a command buffer.

  **Result:** a command buffer, or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_AcquireGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L48676):**

  ```lm2
  image\gpu\sdl\AcquireGPUCommandBuffer(input_device)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This command buffer is managed by the implementation and should not be
  freed by the user. The command buffer may only be used on the thread it was
  acquired on. The command buffer should be submitted on the thread it was
  acquired on.

  It is valid to acquire multiple command buffers on the same thread at once.
  In fact a common design pattern is to acquire two command buffers per frame
  where one is dedicated to render and compute passes and the other is
  dedicated to copy passes and other preparatory work such as generating
  mipmaps. Interleaving commands between the two command buffers reduces the
  total amount of passes overall which improves rendering performance.

  Command Buffer

  since: This function is available since SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBuffer
  sa: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **C implementation:** [SDL_gpu.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1644)

  Source: [SDL_gpu.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1642) · [SDL_gpu.h:3151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3151) · [LMX adapter: image.lm2:48669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48669)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f819a397c0fc9d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_AcquireGPUCommandBuffer](https://wiki.libsdl.org/SDL3/SDL_AcquireGPUCommandBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CancelGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L48560)

  Cancels a command buffer.

  **Result:** true on success, false on error; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CancelGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L48560):**

  ```lm2
  image\gpu\sdl\CancelGPUCommandBuffer(input_command_buffer)
  ```

  <a id="worked-capi_3164a13a9eee4575"></a>
  **LMX example · `SDL_CancelGPUCommandBuffer`**

  Record the answer from `CancelGPUCommandBuffer` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\CancelGPUCommandBuffer(command_buffer)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  None of the enqueued commands are executed.

  It is an error to call this function after a swapchain texture has been
  acquired.

  This must be called from the thread the command buffer was acquired on.

  You must not reference the command buffer after calling this function.

  since: This function is available since SDL 3.2.0.

  sa: SDL_WaitAndAcquireGPUSwapchainTexture
  sa: SDL_AcquireGPUCommandBuffer
  sa: SDL_AcquireGPUSwapchainTexture

  </details>

  **C implementation:** [SDL_gpu.c:3476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3476)

  Source: [SDL_gpu.h:4418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4418) · [LMX adapter: image.lm2:48553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48553) · [SDL_gpu.h:4440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4440) · [LMX adapter: image.lm2:48553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48553)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3164a13a9eee4575).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CancelGPUCommandBuffer](https://wiki.libsdl.org/SDL3/SDL_CancelGPUCommandBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SubmitGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L48567)

  Submits a command buffer so its commands can be processed on the GPU.

  **Result:** true on success, false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SubmitGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L48567):**

  ```lm2
  image\gpu\sdl\SubmitGPUCommandBuffer(input_command_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is invalid to use the command buffer after this is called.

  This must be called from the thread the command buffer was acquired on.

  All commands in the submission are guaranteed to begin executing before any
  command in a subsequent submission begins executing.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AcquireGPUCommandBuffer
  sa: SDL_WaitAndAcquireGPUSwapchainTexture
  sa: SDL_AcquireGPUSwapchainTexture
  sa: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **C implementation:** [SDL_gpu.c:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3422)

  Source: [SDL_gpu.h:4367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4367) · [LMX adapter: image.lm2:48553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48553) · [SDL_gpu.h:4388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4388) · [LMX adapter: image.lm2:48553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48553)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e116e81882fc4655).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_SubmitGPUCommandBuffer](https://wiki.libsdl.org/SDL3/SDL_SubmitGPUCommandBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-commands-bindings"></a>
### Resource and state selection

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cb`, `bindings` | Command buffer and description of vertex/index buffers, images and samplers to bind. |

- [`image\gpu\glGetGraphicsResetStatus`](../../docs/core_catalog/bindings/image.lm2#L48133)

  **Call shape [`glGetGraphicsResetStatus`](../../docs/core_catalog/bindings/image.lm2#L48133):**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatus()
  ```

  Source: [SDL_opengl_glext.h:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3118) · [LMX adapter: image.lm2:48128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_209741b799e677d0).

  **Further reading:** [DevDocs: glGetGraphicsResetStatus](https://devdocs.io/opengl~4/glgetgraphicsresetstatus.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetGraphicsResetStatusARB`](../../docs/core_catalog/bindings/image.lm2#L48138)

  **Call shape [`glGetGraphicsResetStatusARB`](../../docs/core_catalog/bindings/image.lm2#L48138):**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatusARB()
  ```

  Source: [SDL_opengl_glext.h:4259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4259) · [LMX adapter: image.lm2:48128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b418ebf97445fa19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetGraphicsResetStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L48435)

  **Call shape [`glGetGraphicsResetStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L48435):**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatusEXT()
  ```

  Source: [SDL_opengles2_gl2ext.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1776) · [LMX adapter: image.lm2:48430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48430)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_330a09c7b2109ea6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetGraphicsResetStatusKHR`](../../docs/core_catalog/bindings/image.lm2#L48440)

  **Call shape [`glGetGraphicsResetStatusKHR`](../../docs/core_catalog/bindings/image.lm2#L48440):**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatusKHR()
  ```

  Source: [SDL_opengles2_gl2ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-173) · [LMX adapter: image.lm2:48430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48430)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ffa7bd32f5000a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L57613)

  record apply bindings command

  **Call shape [`scb_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L57613):**

  ```lm2
  image\gpu\sokol\scb_apply_bindings(input_cb input_bindings)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1373) · [LMX adapter: image.lm2:57606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57606)

  Source: [sokol_cmdbuf.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-427) · [LMX adapter: image.lm2:57606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57606) · [sokol_cmdbuf.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-428) · [LMX adapter: image.lm2:57606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57606)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_00feed6ad57d195a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_reset`](../../docs/core_catalog/bindings/image.lm2#L59408)

  reset a recorded command buffer, discarding its content

  **Call shape [`scb_reset`](../../docs/core_catalog/bindings/image.lm2#L59408):**

  ```lm2
  image\gpu\sokol\scb_reset(input_cb)
  ```

  <a id="worked-capi_f70805c15cb5d53d"></a>
  **LMX example · `scb_reset`**

  Call `scb_reset` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sokol\scb_reset(cb)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [sokol_cmdbuf.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1512) · [LMX adapter: image.lm2:59397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59397)

  Source: [sokol_cmdbuf.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-414) · [LMX adapter: image.lm2:59397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59397) · [sokol_cmdbuf.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-415) · [LMX adapter: image.lm2:59397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59397)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f70805c15cb5d53d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L58936)

  **Call shape [`sg_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L58936):**

  ```lm2
  image\gpu\sokol\sg_apply_bindings(input_bindings)
  ```

  **Implementation in header:** [sokol_gfx.h:29628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29628) · [LMX adapter: image.lm2:58932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58932)

  Source: [sokol_gfx.h:6317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6317) · [LMX adapter: image.lm2:58932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58932)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5ef6423c728e1edd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6317 (sokol: sg_apply_bindings)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6317) · [LMX adapter: image.lm2:58932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58932)

<a id="family-commands-query"></a>
### Reading current parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target`, `pname`, `index`, `name`, `identifier`, `objectType`, `obj`, `program`, `query`, `queryId`, `counterId`, `video_slot`, `shadertype` | Object/counter, index and selected property. |
| `params`, `v`, `value`, `values`, `result`, `data`, `type`, `types`, `format`, `internalformat` | Output value/array; type/format selects its representation. |
| `bufSize`, `maxLength`, `length`, `count`, `infoLog`, `counterName`, `counterNameLength`, `counterDesc`, `counterDescLength` | String/log buffers, capacities and returned lengths/counts. |
| `counterOffset`, `counterDataSize`, `counterTypeEnum`, `counterDataTypeEnum`, `rawCounterMaxValue` | Counter description outputs: record offset/size, kind, data type and maximum raw value. |
| `reset` | Whether accumulated data should be reset after reading. |

- [`image\gpu\glGetBooleanIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L25207)

  **Call shape [`glGetBooleanIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L25207):**

  ```lm2
  image\gpu\sdl\glGetBooleanIndexedvEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:7438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7438) · [LMX adapter: image.lm2:25197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25197) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a89499e7f98a1bbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBooleani_v`](../../docs/core_catalog/bindings/image.lm2#L25215)

  **Call shape [`glGetBooleani_v`](../../docs/core_catalog/bindings/image.lm2#L25215):**

  ```lm2
  image\gpu\sdl\glGetBooleani_v(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1503) · [LMX adapter: image.lm2:25197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25197) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a74944d99a68efc).

  **Further reading:** [DevDocs: glGetBooleani_v](https://devdocs.io/opengl~4/glget.xhtml#glGetBooleani_v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBooleanv`](../../docs/core_catalog/bindings/image.lm2#L25946)

  **Call shape [`glGetBooleanv`](../../docs/core_catalog/bindings/image.lm2#L25946):**

  ```lm2
  image\gpu\sdl\glGetBooleanv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-847) · [LMX adapter: image.lm2:25938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25938) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b785777db3c81cc5).

  **Further reading:** [DevDocs: glGetBooleanv](https://devdocs.io/opengl~4/glget.xhtml#glGetBooleanv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDoubleIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L25244)

  **Call shape [`glGetDoubleIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L25244):**

  ```lm2
  image\gpu\sdl\glGetDoubleIndexedvEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:7432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7432) · [LMX adapter: image.lm2:25234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25234) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24399e151d394652).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDoublei_v`](../../docs/core_catalog/bindings/image.lm2#L25252)

  **Call shape [`glGetDoublei_v`](../../docs/core_catalog/bindings/image.lm2#L25252):**

  ```lm2
  image\gpu\sdl\glGetDoublei_v(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2317) · [LMX adapter: image.lm2:25234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25234) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9d91bb1db21a9b8).

  **Further reading:** [DevDocs: glGetDoublei_v](https://devdocs.io/opengl~4/glget.xhtml#glGetDoublei_v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDoublei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L25230)

  **Call shape [`glGetDoublei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L25230):**

  ```lm2
  image\gpu\sdl\glGetDoublei_vEXT(input_pname input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7519) · [LMX adapter: image.lm2:25220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25220) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d728b30c36e0806c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDoublev`](../../docs/core_catalog/bindings/image.lm2#L25984)

  **Call shape [`glGetDoublev`](../../docs/core_catalog/bindings/image.lm2#L25984):**

  ```lm2
  image\gpu\sdl\glGetDoublev(input_pname input_params)
  ```

  Source: [SDL_opengl.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-849) · [LMX adapter: image.lm2:25976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25976) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a51ed5aee7bd4d70).

  **Further reading:** [DevDocs: glGetDoublev](https://devdocs.io/opengl~4/glget.xhtml#glGetDoublev) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFixedvOES`](../../docs/core_catalog/bindings/image.lm2#L26007)

  **Call shape [`glGetFixedvOES`](../../docs/core_catalog/bindings/image.lm2#L26007):**

  ```lm2
  image\gpu\sdl\glGetFixedvOES(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5535) · [LMX adapter: image.lm2:26000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26000) · [gl.xml:13650](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13650)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4589fe4bfd740e82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloatIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L25321)

  **Call shape [`glGetFloatIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L25321):**

  ```lm2
  image\gpu\sdl\glGetFloatIndexedvEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:7431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7431) · [LMX adapter: image.lm2:25311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25311) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39c5b7df00d330ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloati_v`](../../docs/core_catalog/bindings/image.lm2#L25329)

  **Call shape [`glGetFloati_v`](../../docs/core_catalog/bindings/image.lm2#L25329):**

  ```lm2
  image\gpu\sdl\glGetFloati_v(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2316) · [LMX adapter: image.lm2:25311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25311) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa86b8bf00dc24e9).

  **Further reading:** [DevDocs: glGetFloati_v](https://devdocs.io/opengl~4/glget.xhtml#glGetFloati_v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloati_vEXT`](../../docs/core_catalog/bindings/image.lm2#L25287)

  **Call shape [`glGetFloati_vEXT`](../../docs/core_catalog/bindings/image.lm2#L25287):**

  ```lm2
  image\gpu\sdl\glGetFloati_vEXT(input_pname input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7518) · [LMX adapter: image.lm2:25277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25277) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fcce6350b55086a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloati_vNV`](../../docs/core_catalog/bindings/image.lm2#L25343)

  **Call shape [`glGetFloati_vNV`](../../docs/core_catalog/bindings/image.lm2#L25343):**

  ```lm2
  image\gpu\sdl\glGetFloati_vNV(input_target input_index input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3744) · [LMX adapter: image.lm2:25333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25333) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cb6a29ded258858).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloati_vOES`](../../docs/core_catalog/bindings/image.lm2#L25351)

  **Call shape [`glGetFloati_vOES`](../../docs/core_catalog/bindings/image.lm2#L25351):**

  ```lm2
  image\gpu\sdl\glGetFloati_vOES(input_target input_index input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-784) · [LMX adapter: image.lm2:25333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25333) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a3659b6f73140ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloatv`](../../docs/core_catalog/bindings/image.lm2#L26072)

  **Call shape [`glGetFloatv`](../../docs/core_catalog/bindings/image.lm2#L26072):**

  ```lm2
  image\gpu\sdl\glGetFloatv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-851) · [LMX adapter: image.lm2:26064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26064) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f52d410ffbd24d7).

  **Further reading:** [DevDocs: glGetFloatv](https://devdocs.io/opengl~4/glget.xhtml#glGetFloatv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragDataIndex`](../../docs/core_catalog/bindings/image.lm2#L44162)

  **Call shape [`glGetFragDataIndex`](../../docs/core_catalog/bindings/image.lm2#L44162):**

  ```lm2
  image\gpu\sdl\glGetFragDataIndex(input_program input_name)
  ```

  Source: [SDL_opengl_glext.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1869) · [LMX adapter: image.lm2:44148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44148) · [gl.xml:13699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13699)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78bd1a6eb729b93c).

  **Further reading:** [DevDocs: glGetFragDataIndex](https://devdocs.io/opengl~4/glgetfragdataindex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragDataIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L44209)

  **Call shape [`glGetFragDataIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L44209):**

  ```lm2
  image\gpu\sdl\glGetFragDataIndexEXT(input_program input_name)
  ```

  Source: [SDL_opengles2_gl2ext.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1137) · [LMX adapter: image.lm2:44202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44202) · [gl.xml:13704](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13704)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f24e0e99b0a47c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHandleARB`](../../docs/core_catalog/bindings/image.lm2#L5084)

  **Call shape [`glGetHandleARB`](../../docs/core_catalog/bindings/image.lm2#L5084):**

  ```lm2
  image\gpu\sdl\glGetHandleARB(input_pname)
  ```

  <a id="worked-capi_cfa098b432ccc1ea"></a>
  **LMX example · `glGetHandleARB`**

  Collect the inputs of `glGetHandleARB` in one method description.

  ```lm2
  ReadGlGetHandleARB:
      image\gpu\sdl\GLenum: pname
      return: image\gpu\sdl\GLAPI_GLhandleARB_APIENTRY
      run:
          return: image\gpu\sdl\glGetHandleARB(pname)
  ```

  Calling `run` yields a `GLAPI_GLhandleARB_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4451) · [LMX adapter: image.lm2:5079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5079)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cfa098b432ccc1ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInfoLogARB`](../../docs/core_catalog/bindings/image.lm2#L27514)

  **Call shape [`glGetInfoLogARB`](../../docs/core_catalog/bindings/image.lm2#L27514):**

  ```lm2
  image\gpu\sdl\glGetInfoLogARB(input_obj input_maxLength input_length input_infoLog)
  ```

  Source: [SDL_opengl_glext.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4482) · [LMX adapter: image.lm2:27503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27503) · [gl.xml:13900](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13900)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2bea27df27f6578e).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInteger64i_v`](../../docs/core_catalog/bindings/image.lm2#L25442)

  **Call shape [`glGetInteger64i_v`](../../docs/core_catalog/bindings/image.lm2#L25442):**

  ```lm2
  image\gpu\sdl\glGetInteger64i_v(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:1781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1781) · [LMX adapter: image.lm2:25432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25432) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_75d5434c2729a1d5).

  **Further reading:** [DevDocs: glGetInteger64i_v](https://devdocs.io/opengl~4/glget.xhtml#glGetInteger64i_v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInteger64v`](../../docs/core_catalog/bindings/image.lm2#L26137)

  **Call shape [`glGetInteger64v`](../../docs/core_catalog/bindings/image.lm2#L26137):**

  ```lm2
  image\gpu\sdl\glGetInteger64v(input_pname input_data)
  ```

  Source: [SDL_opengl_glext.h:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1779) · [LMX adapter: image.lm2:26129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26129) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5653ecf5db8fa12).

  **Further reading:** [DevDocs: glGetInteger64v](https://devdocs.io/opengl~4/glget.xhtml#glGetInteger64v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInteger64vAPPLE`](../../docs/core_catalog/bindings/image.lm2#L26161)

  **Call shape [`glGetInteger64vAPPLE`](../../docs/core_catalog/bindings/image.lm2#L26161):**

  ```lm2
  image\gpu\sdl\glGetInteger64vAPPLE(input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1017) · [LMX adapter: image.lm2:26153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26153) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27fc76203dc0b3e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInteger64vEXT`](../../docs/core_catalog/bindings/image.lm2#L26149)

  **Call shape [`glGetInteger64vEXT`](../../docs/core_catalog/bindings/image.lm2#L26149):**

  ```lm2
  image\gpu\sdl\glGetInteger64vEXT(input_pname input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1307) · [LMX adapter: image.lm2:26141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26141) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ea739eb0be3aae6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L25386)

  **Call shape [`glGetIntegerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L25386):**

  ```lm2
  image\gpu\sdl\glGetIntegerIndexedvEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:7437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7437) · [LMX adapter: image.lm2:25376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25376) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4268b7ffdb7c75d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegeri_v`](../../docs/core_catalog/bindings/image.lm2#L25394)

  **Call shape [`glGetIntegeri_v`](../../docs/core_catalog/bindings/image.lm2#L25394):**

  ```lm2
  image\gpu\sdl\glGetIntegeri_v(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1504) · [LMX adapter: image.lm2:25376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25376) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6edb090d87855b2f).

  **Further reading:** [DevDocs: glGetIntegeri_v](https://devdocs.io/opengl~4/glget.xhtml#glGetIntegeri_v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L25407)

  **Call shape [`glGetIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L25407):**

  ```lm2
  image\gpu\sdl\glGetIntegeri_vEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1672) · [LMX adapter: image.lm2:25398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25398) · [gl.xml:13948](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13948)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86b7fe368634c3d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegerui64i_vNV`](../../docs/core_catalog/bindings/image.lm2#L25517)

  **Call shape [`glGetIntegerui64i_vNV`](../../docs/core_catalog/bindings/image.lm2#L25517):**

  ```lm2
  image\gpu\sdl\glGetIntegerui64i_vNV(input_value input_index input_result)
  ```

  Source: [SDL_opengl_glext.h:11928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11928) · [LMX adapter: image.lm2:25508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25508) · [gl.xml:13954](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13954)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c007a7505aafd70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegerui64vNV`](../../docs/core_catalog/bindings/image.lm2#L26199)

  **Call shape [`glGetIntegerui64vNV`](../../docs/core_catalog/bindings/image.lm2#L26199):**

  ```lm2
  image\gpu\sdl\glGetIntegerui64vNV(input_value input_result)
  ```

  Source: [SDL_opengl_glext.h:11400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11400) · [LMX adapter: image.lm2:26192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26192) · [gl.xml:13960](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13960)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_692c02be82fb0035).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegerv`](../../docs/core_catalog/bindings/image.lm2#L26124)

  **Call shape [`glGetIntegerv`](../../docs/core_catalog/bindings/image.lm2#L26124):**

  ```lm2
  image\gpu\sdl\glGetIntegerv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-853) · [LMX adapter: image.lm2:26116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26116) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e59f2ac1ea2fe3fc).

  **Further reading:** [DevDocs: glGetIntegerv](https://devdocs.io/opengl~4/glget.xhtml#glGetIntegerv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInternalformati64v`](../../docs/core_catalog/bindings/image.lm2#L13712)

  **Call shape [`glGetInternalformati64v`](../../docs/core_catalog/bindings/image.lm2#L13712):**

  ```lm2
  image\gpu\sdl\glGetInternalformati64v(input_target input_internalformat input_pname input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2776) · [LMX adapter: image.lm2:13695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13695) · [glGetInternalformat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetInternalformat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a120f37fe03c960b).

  **Further reading:** [DevDocs: glGetInternalformati64v](https://devdocs.io/opengl~4/glgetinternalformat.xhtml#glGetInternalformati64v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInternalformativ`](../../docs/core_catalog/bindings/image.lm2#L13690)

  **Call shape [`glGetInternalformativ`](../../docs/core_catalog/bindings/image.lm2#L13690):**

  ```lm2
  image\gpu\sdl\glGetInternalformativ(input_target input_internalformat input_pname input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2451) · [LMX adapter: image.lm2:13673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13673) · [glGetInternalformat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetInternalformat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f93326311622dc9).

  **Further reading:** [DevDocs: glGetInternalformativ](https://devdocs.io/opengl~4/glgetinternalformat.xhtml#glGetInternalformativ) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17097)

  **Call shape [`glGetMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17097):**

  ```lm2
  image\gpu\sdl\glGetMapParameterfvNV(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10230) · [LMX adapter: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70e407c056276ac2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L17412)

  **Call shape [`glGetMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L17412):**

  ```lm2
  image\gpu\sdl\glGetMapParameterivNV(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10229) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2ec76366a54ce35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapdv`](../../docs/core_catalog/bindings/image.lm2#L16845)

  **Call shape [`glGetMapdv`](../../docs/core_catalog/bindings/image.lm2#L16845):**

  ```lm2
  image\gpu\sdl\glGetMapdv(input_target input_query input_v)
  ```

  Source: [SDL_opengl.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1420) · [LMX adapter: image.lm2:16831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16831) · [glGetMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59869dbff33b80c2).

  **Further reading:** [DevDocs: glGetMapdv](https://devdocs.io/opengl~2.1/glgetmap.xml#glGetMapdv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapfv`](../../docs/core_catalog/bindings/image.lm2#L17203)

  **Call shape [`glGetMapfv`](../../docs/core_catalog/bindings/image.lm2#L17203):**

  ```lm2
  image\gpu\sdl\glGetMapfv(input_target input_query input_v)
  ```

  Source: [SDL_opengl.h:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1421) · [LMX adapter: image.lm2:17189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17189) · [glGetMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53a78ea1c4db4c9c).

  **Further reading:** [DevDocs: glGetMapfv](https://devdocs.io/opengl~2.1/glgetmap.xml#glGetMapfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapiv`](../../docs/core_catalog/bindings/image.lm2#L17628)

  **Call shape [`glGetMapiv`](../../docs/core_catalog/bindings/image.lm2#L17628):**

  ```lm2
  image\gpu\sdl\glGetMapiv(input_target input_query input_v)
  ```

  Source: [SDL_opengl.h:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1422) · [LMX adapter: image.lm2:17614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17614) · [glGetMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_184e9a5efd320591).

  **Further reading:** [DevDocs: glGetMapiv](https://devdocs.io/opengl~2.1/glgetmap.xml#glGetMapiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapxvOES`](../../docs/core_catalog/bindings/image.lm2#L16919)

  **Call shape [`glGetMapxvOES`](../../docs/core_catalog/bindings/image.lm2#L16919):**

  ```lm2
  image\gpu\sdl\glGetMapxvOES(input_target input_query input_v)
  ```

  Source: [SDL_opengl_glext.h:5577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5577) · [LMX adapter: image.lm2:16910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16910) · [gl.xml:14133](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53175003e11fc451).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmax`](../../docs/core_catalog/bindings/image.lm2#L12863)

  **Call shape [`glGetMinmax`](../../docs/core_catalog/bindings/image.lm2#L12863):**

  ```lm2
  image\gpu\sdl\glGetMinmax(input_target input_reset input_format input_types input_values)
  ```

  Source: [SDL_opengl.h:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2429) · [LMX adapter: image.lm2:12843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12843) · [glGetMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMinmax.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b448011cdbb7c9ef).

  **Further reading:** [DevDocs: glGetMinmax](https://devdocs.io/opengl~2.1/glgetminmax.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L12814)

  **Call shape [`glGetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L12814):**

  ```lm2
  image\gpu\sdl\glGetMinmaxEXT(input_target input_reset input_format input_type input_values)
  ```

  Source: [SDL_opengl_glext.h:7972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7972) · [LMX adapter: image.lm2:12792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12792) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bde0f2d8816c239b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmaxParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17155)

  **Call shape [`glGetMinmaxParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17155):**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2433) · [LMX adapter: image.lm2:17115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17115) · [glGetMinmaxParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMinmaxParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad167bcf914e6d95).

  **Further reading:** [DevDocs: glGetMinmaxParameterfv](https://devdocs.io/opengl~2.1/glgetminmaxparameter.xml#glGetMinmaxParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmaxParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17104)

  **Call shape [`glGetMinmaxParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17104):**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7973) · [LMX adapter: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f38e407db84aa35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmaxParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17549)

  **Call shape [`glGetMinmaxParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17549):**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2436) · [LMX adapter: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17509) · [glGetMinmaxParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMinmaxParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_395f06c24952bdd8).

  **Further reading:** [DevDocs: glGetMinmaxParameteriv](https://devdocs.io/opengl~2.1/glgetminmaxparameter.xml#glGetMinmaxParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmaxParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17419)

  **Call shape [`glGetMinmaxParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17419):**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7974) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76ec04a4df6fd07b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L27456)

  **Call shape [`glGetObjectParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L27456):**

  ```lm2
  image\gpu\sdl\glGetObjectParameterfvARB(input_obj input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:4480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4480) · [LMX adapter: image.lm2:27447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27447) · [gl.xml:14529](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14529)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef74ff3b93dc5823).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectParameterivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24081)

  **Call shape [`glGetObjectParameterivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24081):**

  ```lm2
  image\gpu\sdl\glGetObjectParameterivAPPLE(input_objectType input_name input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6210) · [LMX adapter: image.lm2:24070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24070) · [gl.xml:14535](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14535)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d02211b8814166c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L27470)

  **Call shape [`glGetObjectParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L27470):**

  ```lm2
  image\gpu\sdl\glGetObjectParameterivARB(input_obj input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:4481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4481) · [LMX adapter: image.lm2:27461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27461) · [gl.xml:14542](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14542)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac79d96647af90b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPerfCounterInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L43800)

  **Call shape [`glGetPerfCounterInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L43800):**

  ```lm2
  image\gpu\sdl\glGetPerfCounterInfoINTEL(input_queryId input_counterId input_counterNameLength input_counterName input_counterDescLength input_counterDesc input_counterOffset input_counterDataSize input_counterTypeEnum input_counterDataTypeEnum input_rawCounterMaxValue)
  ```

  Source: [SDL_opengl_glext.h:9652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9652) · [LMX adapter: image.lm2:43775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43775) · [gl.xml:14662](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14662)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f21b57ff3483819f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetStageIndexNV`](../../docs/core_catalog/bindings/image.lm2#L5205)

  **Call shape [`glGetStageIndexNV`](../../docs/core_catalog/bindings/image.lm2#L5205):**

  ```lm2
  image\gpu\sdl\glGetStageIndexNV(input_shadertype)
  ```

  Source: [SDL_opengl_glext.h:10041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10041) · [LMX adapter: image.lm2:5200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5200) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e98c9e850ec58a53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUnsignedBytei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L25456)

  **Call shape [`glGetUnsignedBytei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L25456):**

  ```lm2
  image\gpu\sdl\glGetUnsignedBytei_vEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8075) · [LMX adapter: image.lm2:25447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25447) · [gl.xml:15915](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15915)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90eb663c9feb25de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUnsignedBytevEXT`](../../docs/core_catalog/bindings/image.lm2#L26173)

  **Call shape [`glGetUnsignedBytevEXT`](../../docs/core_catalog/bindings/image.lm2#L26173):**

  ```lm2
  image\gpu\sdl\glGetUnsignedBytevEXT(input_pname input_data)
  ```

  Source: [SDL_opengl_glext.h:8074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8074) · [LMX adapter: image.lm2:26166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26166) · [gl.xml:15910](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15910)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f15e21583c74f26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoi64vNV`](../../docs/core_catalog/bindings/image.lm2#L35942)

  **Call shape [`glGetVideoi64vNV`](../../docs/core_catalog/bindings/image.lm2#L35942):**

  ```lm2
  image\gpu\sdl\glGetVideoi64vNV(input_video_slot input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11166) · [LMX adapter: image.lm2:35933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35933) · [gl.xml:16194](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16194)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60223b5561a83f7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoivNV`](../../docs/core_catalog/bindings/image.lm2#L35856)

  **Call shape [`glGetVideoivNV`](../../docs/core_catalog/bindings/image.lm2#L35856):**

  ```lm2
  image\gpu\sdl\glGetVideoivNV(input_video_slot input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11164) · [LMX adapter: image.lm2:35847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35847) · [gl.xml:16200](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16200)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ead5e78a8955e0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoui64vNV`](../../docs/core_catalog/bindings/image.lm2#L36198)

  **Call shape [`glGetVideoui64vNV`](../../docs/core_catalog/bindings/image.lm2#L36198):**

  ```lm2
  image\gpu\sdl\glGetVideoui64vNV(input_video_slot input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11167) · [LMX adapter: image.lm2:36189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36189) · [gl.xml:16206](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16206)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d7d6acf832acd06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideouivNV`](../../docs/core_catalog/bindings/image.lm2#L36109)

  **Call shape [`glGetVideouivNV`](../../docs/core_catalog/bindings/image.lm2#L36109):**

  ```lm2
  image\gpu\sdl\glGetVideouivNV(input_video_slot input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11165) · [LMX adapter: image.lm2:36100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36100) · [gl.xml:16212](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16212)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e26051c6b747af55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVkProcAddrNV`](../../docs/core_catalog/bindings/image.lm2#L49060)

  **Call shape [`glGetVkProcAddrNV`](../../docs/core_catalog/bindings/image.lm2#L49060):**

  ```lm2
  image\gpu\sdl\glGetVkProcAddrNV(input_name)
  ```

  Source: [SDL_opengl_glext.h:10182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10182) · [LMX adapter: image.lm2:49055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49055) · [gl.xml:29710](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29710)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2fe065a8399d5f68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapdv`](../../docs/core_catalog/bindings/image.lm2#L16102)

  **Call shape [`glGetnMapdv`](../../docs/core_catalog/bindings/image.lm2#L16102):**

  ```lm2
  image\gpu\sdl\glGetnMapdv(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:3126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3126) · [LMX adapter: image.lm2:16091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16091) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_549289d9cf88a044).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapdvARB`](../../docs/core_catalog/bindings/image.lm2#L16110)

  **Call shape [`glGetnMapdvARB`](../../docs/core_catalog/bindings/image.lm2#L16110):**

  ```lm2
  image\gpu\sdl\glGetnMapdvARB(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:4267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4267) · [LMX adapter: image.lm2:16091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16091) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5dd8429a27e5f220).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapfv`](../../docs/core_catalog/bindings/image.lm2#L16126)

  **Call shape [`glGetnMapfv`](../../docs/core_catalog/bindings/image.lm2#L16126):**

  ```lm2
  image\gpu\sdl\glGetnMapfv(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:3127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3127) · [LMX adapter: image.lm2:16115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16115) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4c452aaa87db29c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L16134)

  **Call shape [`glGetnMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L16134):**

  ```lm2
  image\gpu\sdl\glGetnMapfvARB(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:4268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4268) · [LMX adapter: image.lm2:16115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16115) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fea42da6e1a3ca73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapiv`](../../docs/core_catalog/bindings/image.lm2#L16150)

  **Call shape [`glGetnMapiv`](../../docs/core_catalog/bindings/image.lm2#L16150):**

  ```lm2
  image\gpu\sdl\glGetnMapiv(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:3128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3128) · [LMX adapter: image.lm2:16139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16139) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f3f19c3d89a6af7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapivARB`](../../docs/core_catalog/bindings/image.lm2#L16158)

  **Call shape [`glGetnMapivARB`](../../docs/core_catalog/bindings/image.lm2#L16158):**

  ```lm2
  image\gpu\sdl\glGetnMapivARB(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:4269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4269) · [LMX adapter: image.lm2:16139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16139) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6c8f6c9ce896898).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMinmax`](../../docs/core_catalog/bindings/image.lm2#L12777)

  **Call shape [`glGetnMinmax`](../../docs/core_catalog/bindings/image.lm2#L12777):**

  ```lm2
  image\gpu\sdl\glGetnMinmax(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3137) · [LMX adapter: image.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12742) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d30e321c933474f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMinmaxARB`](../../docs/core_catalog/bindings/image.lm2#L12787)

  **Call shape [`glGetnMinmaxARB`](../../docs/core_catalog/bindings/image.lm2#L12787):**

  ```lm2
  image\gpu\sdl\glGetnMinmaxARB(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:4278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4278) · [LMX adapter: image.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12742) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe7ae71d09c90c70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsNameAMD`](../../docs/core_catalog/bindings/image.lm2#L23459)

  **Call shape [`glIsNameAMD`](../../docs/core_catalog/bindings/image.lm2#L23459):**

  ```lm2
  image\gpu\sdl\glIsNameAMD(input_identifier input_name)
  ```

  Source: [SDL_opengl_glext.h:5935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5935) · [LMX adapter: image.lm2:23452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23452) · [gl.xml:16960](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16960)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2197c95ff40548af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sgl_get_context`](../../docs/core_catalog/bindings/image.lm2#L58524)

  **Call shape [`sgl_get_context`](../../docs/core_catalog/bindings/image.lm2#L58524):**

  ```lm2
  image\gpu\sokol\sgl_get_context()
  ```

  **Implementation in header:** [sokol_gl.h:3767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3767) · [LMX adapter: image.lm2:58514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58514)

  Source: [sokol_gl.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-843) · [LMX adapter: image.lm2:58514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58514)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_959fe8d6c4661cbd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:843 (sokol: sgl_get_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-843) · [LMX adapter: image.lm2:58514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58514)

<a id="family-commands-lifetime"></a>
### Context setup and shutdown

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `desc`, `view` | Graphics context, its configuration or resource view. Setup/Make takes a description; Destroy/Shutdown ends the corresponding state. |

- [`image\gpu\scb_setup`](../../docs/core_catalog/bindings/image.lm2#L58862)

  setup sokol-cmdbuf

  **Call shape [`scb_setup`](../../docs/core_catalog/bindings/image.lm2#L58862):**

  ```lm2
  image\gpu\sokol\scb_setup(input_desc)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1254) · [LMX adapter: image.lm2:58857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58857)

  Source: [sokol_cmdbuf.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-403) · [LMX adapter: image.lm2:58857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58857) · [sokol_cmdbuf.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-404) · [LMX adapter: image.lm2:58857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58857)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f2d045ae349cc935).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58598)

  shutdown sokol-cmdbuf

  **Call shape [`scb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58598):**

  ```lm2
  image\gpu\sokol\scb_shutdown()
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1263) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_cmdbuf.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-405) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_cmdbuf.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-406) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2688487161835955).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_alloc_view`](../../docs/core_catalog/bindings/image.lm2#L58511)

  **Call shape [`sg_alloc_view`](../../docs/core_catalog/bindings/image.lm2#L58511):**

  ```lm2
  image\gpu\sokol\sg_alloc_view()
  ```

  **Implementation in header:** [sokol_gfx.h:28950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28950) · [LMX adapter: image.lm2:58506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58506)

  Source: [sokol_gfx.h:6396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6396) · [LMX adapter: image.lm2:58506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58506)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_20c05f0bb70312b2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6396 (sokol: sg_alloc_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6396) · [LMX adapter: image.lm2:58506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58506)

- [`image\gpu\sg_dealloc_view`](../../docs/core_catalog/bindings/image.lm2#L60958)

  **Call shape [`sg_dealloc_view`](../../docs/core_catalog/bindings/image.lm2#L60958):**

  ```lm2
  image\gpu\sokol\sg_dealloc_view(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:29022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29022) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

  Source: [sokol_gfx.h:6402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6402) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_549f65daf73ae24c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6402 (sokol: sg_dealloc_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6402) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

- [`image\gpu\sg_destroy_view`](../../docs/core_catalog/bindings/image.lm2#L60963)

  **Call shape [`sg_destroy_view`](../../docs/core_catalog/bindings/image.lm2#L60963):**

  ```lm2
  image\gpu\sokol\sg_destroy_view(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:29505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29505) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

  Source: [sokol_gfx.h:6308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6308) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fef051df395644fd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6308 (sokol: sg_destroy_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6308) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

- [`image\gpu\sg_fail_view`](../../docs/core_catalog/bindings/image.lm2#L60968)

  **Call shape [`sg_fail_view`](../../docs/core_catalog/bindings/image.lm2#L60968):**

  ```lm2
  image\gpu\sokol\sg_fail_view(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:29280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29280) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

  Source: [sokol_gfx.h:6420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6420) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c95080c32278c875).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6420 (sokol: sg_fail_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6420) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

- [`image\gpu\sg_init_view`](../../docs/core_catalog/bindings/image.lm2#L57822)

  **Call shape [`sg_init_view`](../../docs/core_catalog/bindings/image.lm2#L57822):**

  ```lm2
  image\gpu\sokol\sg_init_view(input_view input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29115) · [LMX adapter: image.lm2:57816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57816)

  Source: [sokol_gfx.h:6408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6408) · [LMX adapter: image.lm2:57816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57816)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_500ff17eb1bddbbf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6408 (sokol: sg_init_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6408) · [LMX adapter: image.lm2:57816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57816)

- [`image\gpu\sg_make_view`](../../docs/core_catalog/bindings/image.lm2#L59114)

  **Call shape [`sg_make_view`](../../docs/core_catalog/bindings/image.lm2#L59114):**

  ```lm2
  image\gpu\sokol\sg_make_view(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29410) · [LMX adapter: image.lm2:59109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59109)

  Source: [sokol_gfx.h:6302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6302) · [LMX adapter: image.lm2:59109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59109)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c9ca93e6bdaa04fd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6302 (sokol: sg_make_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6302) · [LMX adapter: image.lm2:59109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59109)

- [`image\gpu\sg_setup`](../../docs/core_catalog/bindings/image.lm2#L58998)

  setup and misc functions

  **Call shape [`sg_setup`](../../docs/core_catalog/bindings/image.lm2#L58998):**

  ```lm2
  image\gpu\sokol\sg_setup(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:28793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28793) · [LMX adapter: image.lm2:58992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58992)

  Source: [sokol_gfx.h:6285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6285) · [LMX adapter: image.lm2:58992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58992) · [sokol_gfx.h:6286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6286) · [LMX adapter: image.lm2:58992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58992)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5ba4459c1b7e019e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6286 (sokol: sg_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6286) · [LMX adapter: image.lm2:58992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58992)

- [`image\gpu\sg_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58674)

  **Call shape [`sg_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58674):**

  ```lm2
  image\gpu\sokol\sg_shutdown()
  ```

  **Implementation in header:** [sokol_gfx.h:28809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28809) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gfx.h:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6287) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_09a464e7d00e3bb1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6287 (sokol: sg_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6287) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sg_uninit_view`](../../docs/core_catalog/bindings/image.lm2#L60973)

  **Call shape [`sg_uninit_view`](../../docs/core_catalog/bindings/image.lm2#L60973):**

  ```lm2
  image\gpu\sokol\sg_uninit_view(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:29201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29201) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

  Source: [sokol_gfx.h:6414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6414) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b2fa4220d459b45c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6414 (sokol: sg_uninit_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6414) · [LMX adapter: image.lm2:60954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60954)

- [`image\gpu\sgl_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L61116)

  **Call shape [`sgl_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L61116):**

  ```lm2
  image\gpu\sokol\sgl_destroy_context(input_ctx)
  ```

  **Implementation in header:** [sokol_gl.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3744) · [LMX adapter: image.lm2:61107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61107)

  Source: [sokol_gl.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-841) · [LMX adapter: image.lm2:61107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61107)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1b036cec16ffaf27).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:841 (sokol: sgl_destroy_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-841) · [LMX adapter: image.lm2:61107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61107)

- [`image\gpu\sgl_make_context`](../../docs/core_catalog/bindings/image.lm2#L59166)

  context functions

  **Call shape [`sgl_make_context`](../../docs/core_catalog/bindings/image.lm2#L59166):**

  ```lm2
  image\gpu\sokol\sgl_make_context(input_desc)
  ```

  <a id="worked-capi_2424232952d893dd"></a>
  **LMX example · `sgl_make_context`**

  Collect the inputs of `sgl_make_context` in one method description.

  ```lm2
  ReadSglMakeContext:
      const: @image\gpu\sokol\sgl_context_desc_t: desc
      return: image\gpu\sokol\sgl_context
      run:
          return: image\gpu\sokol\sgl_make_context(desc)
  ```

  Calling `run` yields a `sgl_context` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_gl.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3739) · [LMX adapter: image.lm2:59159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59159)

  Source: [sokol_gl.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-839) · [LMX adapter: image.lm2:59159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59159) · [sokol_gl.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-840) · [LMX adapter: image.lm2:59159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59159)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2424232952d893dd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:840 (sokol: sgl_make_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-840) · [LMX adapter: image.lm2:59159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59159)

- [`image\gpu\sgl_setup`](../../docs/core_catalog/bindings/image.lm2#L59176)

  setup/shutdown/misc

  **Call shape [`sgl_setup`](../../docs/core_catalog/bindings/image.lm2#L59176):**

  ```lm2
  image\gpu\sokol\sgl_setup(input_desc)
  ```

  **Implementation in header:** [sokol_gl.h:3676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3676) · [LMX adapter: image.lm2:59171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59171)

  Source: [sokol_gl.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-831) · [LMX adapter: image.lm2:59171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59171) · [sokol_gl.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-832) · [LMX adapter: image.lm2:59171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59171)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a220f83c6ade6f9e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:832 (sokol: sgl_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-832) · [LMX adapter: image.lm2:59171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59171)

- [`image\gpu\sgl_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58784)

  **Call shape [`sgl_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58784):**

  ```lm2
  image\gpu\sokol\sgl_shutdown()
  ```

  **Implementation in header:** [sokol_gl.h:3690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3690) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gl.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-833) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_92e388445e1634fc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:833 (sokol: sgl_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-833) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

<a id="family-commands-storage"></a>
### Allowing object-storage reclamation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `objectType`, `name` | Object kind and ID. |
| `option` | Option allowing backing storage to be discarded or requesting its recovery. The returned state reports whether contents survived. |

- [`image\gpu\glObjectPurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23936)

  **Call shape [`glObjectPurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23936):**

  ```lm2
  image\gpu\sdl\glObjectPurgeableAPPLE(input_objectType input_name input_option)
  ```

  <a id="worked-capi_2e67777a98137c46"></a>
  **LMX example · `glObjectPurgeableAPPLE`**

  Collect the inputs of `glObjectPurgeableAPPLE` in one method description.

  ```lm2
  ReadGlObjectPurgeableAPPLE:
      image\gpu\sdl\GLenum: objectType
      image\gpu\sdl\GLuint: name
      image\gpu\sdl\GLenum: option
      return: image\gpu\sdl\GLAPI_GLenum_APIENTRY
      run:
          return: image\gpu\sdl\glObjectPurgeableAPPLE(objectType name option)
  ```

  Calling `run` yields a `GLAPI_GLenum_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:6208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6208) · [LMX adapter: image.lm2:23927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23927) · [gl.xml:19928](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19928)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e67777a98137c46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glObjectUnpurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23943)

  **Call shape [`glObjectUnpurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23943):**

  ```lm2
  image\gpu\sdl\glObjectUnpurgeableAPPLE(input_objectType input_name input_option)
  ```

  Source: [SDL_opengl_glext.h:6209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6209) · [LMX adapter: image.lm2:23927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23927) · [gl.xml:19934](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19934)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bead1b42371a10a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-commands-submit"></a>
### Submitting recorded commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cb` | Previously recorded command buffer to submit to the GPU. |

- [`image\gpu\scb_submit`](../../docs/core_catalog/bindings/image.lm2#L59414)

  submit command buffer to sokol-gfx and rewind the command buffer (call inside a sokol-gfx pass)

  **Call shape [`scb_submit`](../../docs/core_catalog/bindings/image.lm2#L59414):**

  ```lm2
  image\gpu\sokol\scb_submit(input_cb)
  ```

  <a id="worked-capi_9473501d55c3ffb2"></a>
  **LMX example · `scb_submit`**

  Count calls to `scb_submit` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sokol\scb_submit(cb)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_cmdbuf.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1445) · [LMX adapter: image.lm2:59397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59397)

  Source: [sokol_cmdbuf.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-412) · [LMX adapter: image.lm2:59397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59397) · [sokol_cmdbuf.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-413) · [LMX adapter: image.lm2:59397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59397)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9473501d55c3ffb2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="family-commands-trace"></a>
### Tracing API calls

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `trace_hooks` | Sokol call-tracing callbacks. Installation returns the previous callback set. |

- [`image\gpu\sg_install_trace_hooks`](../../docs/core_catalog/bindings/image.lm2#L59104)

  **Call shape [`sg_install_trace_hooks`](../../docs/core_catalog/bindings/image.lm2#L59104):**

  ```lm2
  image\gpu\sokol\sg_install_trace_hooks(input_trace_hooks)
  ```

  <a id="worked-capi_fc707a7d40365aa3"></a>
  **LMX example · `sg_install_trace_hooks`**

  Collect the inputs of `sg_install_trace_hooks` in one method description.

  ```lm2
  ReadSgInstallTraceHooks:
      const: @image\gpu\sokol\sg_trace_hooks: trace_hooks
      return: image\gpu\sokol\sg_trace_hooks
      run:
          return: image\gpu\sokol\sg_install_trace_hooks(trace_hooks)
  ```

  Calling `run` yields a `sg_trace_hooks` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_gfx.h:28901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28901) · [LMX adapter: image.lm2:59099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59099)

  Source: [sokol_gfx.h:6290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6290) · [LMX adapter: image.lm2:59099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59099) · [sokol_gfx.h:6290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6290) · [LMX adapter: image.lm2:59099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59099)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fc707a7d40365aa3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6290 (sokol: sg_install_trace_hooks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6290) · [LMX adapter: image.lm2:59099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59099)

<a id="family-commands-native"></a>
### Native queue and command encoder

**Arguments**

No arguments: these methods return the WebGPU queue or current compute-pass encoder from the active Sokol context.

- [`image\gpu\sg_wgpu_compute_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L58076)

  WebGPU: return WGPUComputePassEncoder of current pass (returns 0 when outside pass or in a render pass)

  **Call shape [`sg_wgpu_compute_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L58076):**

  ```lm2
  image\gpu\sokol\sg_wgpu_compute_pass_encoder()
  ```

  **Implementation in header:** [sokol_gfx.h:30842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30842) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_gfx.h:6590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6590) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_gfx.h:6591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6591) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b441dc324649bf94).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6591 (sokol: sg_wgpu_compute_pass_encoder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6591) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

- [`image\gpu\sg_wgpu_queue`](../../docs/core_catalog/bindings/image.lm2#L58088)

  WebGPU: return WGPUQueue object

  **Call shape [`sg_wgpu_queue`](../../docs/core_catalog/bindings/image.lm2#L58088):**

  ```lm2
  image\gpu\sokol\sg_wgpu_queue()
  ```

  <a id="worked-capi_c0bac260a452ffbb"></a>
  **LMX example · `sg_wgpu_queue`**

  Save the address returned by `sg_wgpu_queue` and check it before accessing the data.

  ```lm2
  const: @: address := image\gpu\sokol\sg_wgpu_queue()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [sokol_gfx.h:30818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30818) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_gfx.h:6584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6584) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_gfx.h:6585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6585) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c0bac260a452ffbb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6585 (sokol: sg_wgpu_queue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6585) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

<a id="family-commands-context"></a>
### Context, layer and queue size

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `layer_id` | Context or layer index whose queue state is queried or drawing is performed. |

- [`image\gpu\sgl_default_context`](../../docs/core_catalog/bindings/image.lm2#L58519)

  **Call shape [`sgl_default_context`](../../docs/core_catalog/bindings/image.lm2#L58519):**

  ```lm2
  image\gpu\sokol\sgl_default_context()
  ```

  **Implementation in header:** [sokol_gl.h:3772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3772) · [LMX adapter: image.lm2:58514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58514)

  Source: [sokol_gl.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-844) · [LMX adapter: image.lm2:58514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58514)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1df259ab971c3aaa).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:844 (sokol: sgl_default_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-844) · [LMX adapter: image.lm2:58514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58514)

- [`image\gpu\sgl_defaults`](../../docs/core_catalog/bindings/image.lm2#L58711)

  render state functions

  **Call shape [`sgl_defaults`](../../docs/core_catalog/bindings/image.lm2#L58711):**

  ```lm2
  image\gpu\sokol\sgl_defaults()
  ```

  **Implementation in header:** [sokol_gl.h:3870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3870) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gl.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-861) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_gl.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-862) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ff35791416f95e1d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:862 (sokol: sgl_defaults)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-862) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sgl_layer`](../../docs/core_catalog/bindings/image.lm2#L56935)

  **Call shape [`sgl_layer`](../../docs/core_catalog/bindings/image.lm2#L56935):**

  ```lm2
  image\gpu\sokol\sgl_layer(input_layer_id)
  ```

  **Implementation in header:** [sokol_gl.h:3891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3891) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915)

  Source: [sokol_gl.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-870) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915) · [sokol_gl.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-870) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e7867dcf1ed726f9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:870 (sokol: sgl_layer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-870) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915)

- [`image\gpu\sgl_num_vertices`](../../docs/core_catalog/bindings/image.lm2#L58198)

  get information about recorded vertices and commands in current context

  **Call shape [`sgl_num_vertices`](../../docs/core_catalog/bindings/image.lm2#L58198):**

  ```lm2
  image\gpu\sokol\sgl_num_vertices()
  ```

  <a id="worked-capi_1f329286b6de9c34"></a>
  **LMX example · `sgl_num_vertices`**

  Compare the result of `sgl_num_vertices` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := image\gpu\sokol\sgl_num_vertices()
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [sokol_gl.h:3776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3776) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  Source: [sokol_gl.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-846) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133) · [sokol_gl.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-847) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1f329286b6de9c34).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:847 (sokol: sgl_num_vertices)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-847) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

- [`image\gpu\sgl_set_context`](../../docs/core_catalog/bindings/image.lm2#L61121)

  **Call shape [`sgl_set_context`](../../docs/core_catalog/bindings/image.lm2#L61121):**

  ```lm2
  image\gpu\sokol\sgl_set_context(input_ctx)
  ```

  **Implementation in header:** [sokol_gl.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3756) · [LMX adapter: image.lm2:61107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61107)

  Source: [sokol_gl.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-842) · [LMX adapter: image.lm2:61107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61107)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_44240057f52ebd0d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:842 (sokol: sgl_set_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-842) · [LMX adapter: image.lm2:61107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61107)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
