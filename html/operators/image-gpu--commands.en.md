# Commands and graphics pipelines

Commands and graphics pipelines — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L50695) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2277) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glCreateStatesNV`](../../docs/core_catalog/bindings/image.lm2#L27973)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCreateStatesNV(n := input_n; states := input_states)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10036)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61504481a477b1fc).

- [`image\gpu\glDeleteStatesNV`](../../docs/core_catalog/bindings/image.lm2#L27300)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteStatesNV(n := input_n; states := input_states)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10037)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bee1c983f9a3a29).

- [`image\gpu\glGetCommandHeaderNV`](../../docs/core_catalog/bindings/image.lm2#L21043)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetCommandHeaderNV(tokenID := input_tokenID; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10040)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c596e1873e1dff2).

- [`image\gpu\glIsStateNV`](../../docs/core_catalog/bindings/image.lm2#L7451)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsStateNV(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10038)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bf4aec05381329b).

- [`image\gpu\glStateCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L28912)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStateCaptureNV(state := input_state; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10039)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8636e275507803aa).

- [`image\gpu\scb_destroy_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L51336)

  destroy cmdbuf object

  **Call shape:**

  ```lm2
  image\gpu\sokol\scb_destroy_cmdbuf(cb := input_cb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_cmdbuf.h:410](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L410) · [sokol_cmdbuf.h:411](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_62571f3d562178bd).

- [`image\gpu\scb_make_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L50906)

  create a cmdbuf object

  **Call shape:**

  ```lm2
  image\gpu\sokol\scb_make_cmdbuf(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_cmdbuf.h:408](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L408) · [sokol_cmdbuf.h:409](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6dbac76ff62de967).

- [`image\gpu\sg_commit`](../../docs/core_catalog/bindings/image.lm2#L54592)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_commit()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6325](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6325)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e1680854d18b5ae7).

- [`image\gpu\sg_mtl_command_queue`](../../docs/core_catalog/bindings/image.lm2#L54062)

  Metal: return __bridge-casted MTLCommandQueue

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_mtl_command_queue()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6569](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6569) · [sokol_gfx.h:6570](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6570)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d13017f1192edad6).

- [`image\gpu\sg_mtl_compute_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L54068)

  Metal: return __bridge-casted MTLComputeCommandEncoder when inside compute pass (otherwise zero)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_mtl_compute_command_encoder()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6567](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6567) · [sokol_gfx.h:6568](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6568)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_53d1e166447e156b).

- [`image\gpu\sg_reset_state_cache`](../../docs/core_catalog/bindings/image.lm2#L54618)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_reset_state_cache()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6289](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6289)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b34ef914245948fc).

- [`image\gpu\sg_wgpu_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L54086)

  WebGPU: return this frame's WGPUCommandEncoder

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_wgpu_command_encoder()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6586](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6586) · [sokol_gfx.h:6587](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6587)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_522afd885b313bbe).

- [`image\gpu\sgl_end`](../../docs/core_catalog/bindings/image.lm2#L54681)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_end()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:937](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L937)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ede828c53c755b2d).

- [`image\gpu\sgl_num_commands`](../../docs/core_catalog/bindings/image.lm2#L54488)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_num_commands()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:848](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L848)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a6dc6bb289b51c75).

- [`image\gpu\AcquireGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L44620)

  Acquire a command buffer.

  **Result:** a command buffer, or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  image\gpu\sdl\AcquireGPUCommandBuffer(device := input_device)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.c:1642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/gpu/SDL_gpu.c#L1642) · [SDL_gpu.h:3151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3151)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f819a397c0fc9d2).

- [`image\gpu\CancelGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L44504)

  Cancels a command buffer.

  **Result:** true on success, false on error; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  image\gpu\sdl\CancelGPUCommandBuffer(command_buffer := input_command_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:4418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4418) · [SDL_gpu.h:4440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3164a13a9eee4575).

- [`image\gpu\SubmitGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L44511)

  Submits a command buffer so its commands can be processed on the GPU.

  **Result:** true on success, false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  image\gpu\sdl\SubmitGPUCommandBuffer(command_buffer := input_command_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:4367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4367) · [SDL_gpu.h:4388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4388)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e116e81882fc4655).

<a id="family-commands-bindings"></a>
### Resource and state selection

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cb`, `bindings` | Command buffer and description of vertex/index buffers, images and samplers to bind. |

- [`image\gpu\glGetGraphicsResetStatus`](../../docs/core_catalog/bindings/image.lm2#L44088)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatus()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:3118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_209741b799e677d0).

- [`image\gpu\glGetGraphicsResetStatusARB`](../../docs/core_catalog/bindings/image.lm2#L44093)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatusARB()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:4259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4259)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b418ebf97445fa19).

- [`image\gpu\glGetGraphicsResetStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L44390)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatusEXT()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengles2_gl2ext.h:1776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1776)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_330a09c7b2109ea6).

- [`image\gpu\glGetGraphicsResetStatusKHR`](../../docs/core_catalog/bindings/image.lm2#L44395)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatusKHR()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengles2_gl2ext.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ffa7bd32f5000a3).

- [`image\gpu\scb_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L53041)

  record apply bindings command

  **Call shape:**

  ```lm2
  image\gpu\sokol\scb_apply_bindings(cb := input_cb; bindings := input_bindings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_cmdbuf.h:427](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L427) · [sokol_cmdbuf.h:428](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_00feed6ad57d195a).

- [`image\gpu\scb_reset`](../../docs/core_catalog/bindings/image.lm2#L51342)

  reset a recorded command buffer, discarding its content

  **Call shape:**

  ```lm2
  image\gpu\sokol\scb_reset(cb := input_cb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_cmdbuf.h:414](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L414) · [sokol_cmdbuf.h:415](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f70805c15cb5d53d).

- [`image\gpu\sg_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L50988)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_apply_bindings(bindings := input_bindings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6317](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6317)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5ef6423c728e1edd).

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

- [`image\gpu\glGetBooleanIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L22605)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetBooleanIndexedvEXT(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7438)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a89499e7f98a1bbd).

- [`image\gpu\glGetBooleani_v`](../../docs/core_catalog/bindings/image.lm2#L22612)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetBooleani_v(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1503)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a74944d99a68efc).

- [`image\gpu\glGetBooleanv`](../../docs/core_catalog/bindings/image.lm2#L24126)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetBooleanv(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L847)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b785777db3c81cc5).

- [`image\gpu\glGetDoubleIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L22639)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetDoubleIndexedvEXT(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7432)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24399e151d394652).

- [`image\gpu\glGetDoublei_v`](../../docs/core_catalog/bindings/image.lm2#L22646)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetDoublei_v(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2317)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9d91bb1db21a9b8).

- [`image\gpu\glGetDoublei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L22626)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetDoublei_vEXT(pname := input_pname; index := input_index; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7519)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d728b30c36e0806c).

- [`image\gpu\glGetDoublev`](../../docs/core_catalog/bindings/image.lm2#L24160)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetDoublev(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L849)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a51ed5aee7bd4d70).

- [`image\gpu\glGetFixedvOES`](../../docs/core_catalog/bindings/image.lm2#L24183)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFixedvOES(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5535)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4589fe4bfd740e82).

- [`image\gpu\glGetFloatIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L22713)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFloatIndexedvEXT(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7431)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39c5b7df00d330ea).

- [`image\gpu\glGetFloati_v`](../../docs/core_catalog/bindings/image.lm2#L22720)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFloati_v(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2316)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa86b8bf00dc24e9).

- [`image\gpu\glGetFloati_vEXT`](../../docs/core_catalog/bindings/image.lm2#L22680)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFloati_vEXT(pname := input_pname; index := input_index; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7518)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fcce6350b55086a0).

- [`image\gpu\glGetFloati_vNV`](../../docs/core_catalog/bindings/image.lm2#L22733)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFloati_vNV(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3744)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cb6a29ded258858).

- [`image\gpu\glGetFloati_vOES`](../../docs/core_catalog/bindings/image.lm2#L22740)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFloati_vOES(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a3659b6f73140ec).

- [`image\gpu\glGetFloatv`](../../docs/core_catalog/bindings/image.lm2#L24245)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFloatv(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f52d410ffbd24d7).

- [`image\gpu\glGetFragDataIndex`](../../docs/core_catalog/bindings/image.lm2#L40112)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFragDataIndex(program := input_program; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1869)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78bd1a6eb729b93c).

- [`image\gpu\glGetFragDataIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L40158)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFragDataIndexEXT(program := input_program; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1137)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f24e0e99b0a47c6).

- [`image\gpu\glGetHandleARB`](../../docs/core_catalog/bindings/image.lm2#L3637)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetHandleARB(pname := input_pname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cfa098b432ccc1ea).

- [`image\gpu\glGetInfoLogARB`](../../docs/core_catalog/bindings/image.lm2#L24550)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetInfoLogARB(obj := input_obj; maxLength := input_maxLength; length := input_length; infoLog := input_infoLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2bea27df27f6578e).

- [`image\gpu\glGetInteger64i_v`](../../docs/core_catalog/bindings/image.lm2#L22828)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetInteger64i_v(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1781)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_75d5434c2729a1d5).

- [`image\gpu\glGetInteger64v`](../../docs/core_catalog/bindings/image.lm2#L24308)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetInteger64v(pname := input_pname; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1779)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5653ecf5db8fa12).

- [`image\gpu\glGetInteger64vAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24330)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetInteger64vAPPLE(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1017)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27fc76203dc0b3e9).

- [`image\gpu\glGetInteger64vEXT`](../../docs/core_catalog/bindings/image.lm2#L24319)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetInteger64vEXT(pname := input_pname; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1307)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ea739eb0be3aae6).

- [`image\gpu\glGetIntegerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L22774)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetIntegerIndexedvEXT(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4268b7ffdb7c75d8).

- [`image\gpu\glGetIntegeri_v`](../../docs/core_catalog/bindings/image.lm2#L22781)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetIntegeri_v(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1504)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6edb090d87855b2f).

- [`image\gpu\glGetIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L22794)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetIntegeri_vEXT(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1672)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86b7fe368634c3d8).

- [`image\gpu\glGetIntegerui64i_vNV`](../../docs/core_catalog/bindings/image.lm2#L22903)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetIntegerui64i_vNV(value := input_value; index := input_index; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11928)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c007a7505aafd70).

- [`image\gpu\glGetIntegerui64vNV`](../../docs/core_catalog/bindings/image.lm2#L24366)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetIntegerui64vNV(value := input_value; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_692c02be82fb0035).

- [`image\gpu\glGetIntegerv`](../../docs/core_catalog/bindings/image.lm2#L24296)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetIntegerv(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L853)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e59f2ac1ea2fe3fc).

- [`image\gpu\glGetInternalformati64v`](../../docs/core_catalog/bindings/image.lm2#L12312)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetInternalformati64v(target := input_target; internalformat := input_internalformat; pname := input_pname; count := input_count; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2776)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a120f37fe03c960b).

- [`image\gpu\glGetInternalformativ`](../../docs/core_catalog/bindings/image.lm2#L12294)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetInternalformativ(target := input_target; internalformat := input_internalformat; pname := input_pname; count := input_count; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f93326311622dc9).

- [`image\gpu\glGetMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L15725)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMapParameterfvNV(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10230)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70e407c056276ac2).

- [`image\gpu\glGetMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L15994)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMapParameterivNV(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10229)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2ec76366a54ce35).

- [`image\gpu\glGetMapdv`](../../docs/core_catalog/bindings/image.lm2#L15485)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMapdv(target := input_target; query := input_query; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1420)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59869dbff33b80c2).

- [`image\gpu\glGetMapfv`](../../docs/core_catalog/bindings/image.lm2#L15800)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMapfv(target := input_target; query := input_query; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1421)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53a78ea1c4db4c9c).

- [`image\gpu\glGetMapiv`](../../docs/core_catalog/bindings/image.lm2#L16138)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMapiv(target := input_target; query := input_query; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1422)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_184e9a5efd320591).

- [`image\gpu\glGetMapxvOES`](../../docs/core_catalog/bindings/image.lm2#L15559)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMapxvOES(target := input_target; query := input_query; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5577)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53175003e11fc451).

- [`image\gpu\glGetMinmax`](../../docs/core_catalog/bindings/image.lm2#L11460)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMinmax(target := input_target; reset := input_reset; format := input_format; types := input_types; values := input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2429)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b448011cdbb7c9ef).

- [`image\gpu\glGetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L11425)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMinmaxEXT(target := input_target; reset := input_reset; format := input_format; type := input_type; values := input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7972)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bde0f2d8816c239b).

- [`image\gpu\glGetMinmaxParameterfv`](../../docs/core_catalog/bindings/image.lm2#L15773)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameterfv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad167bcf914e6d95).

- [`image\gpu\glGetMinmaxParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L15732)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameterfvEXT(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7973)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f38e407db84aa35).

- [`image\gpu\glGetMinmaxParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16091)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameteriv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2436)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_395f06c24952bdd8).

- [`image\gpu\glGetMinmaxParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16001)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameterivEXT(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7974)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76ec04a4df6fd07b).

- [`image\gpu\glGetObjectParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24476)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetObjectParameterfvARB(obj := input_obj; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4480)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef74ff3b93dc5823).

- [`image\gpu\glGetObjectParameterivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L21332)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetObjectParameterivAPPLE(objectType := input_objectType; name := input_name; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6210)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d02211b8814166c0).

- [`image\gpu\glGetObjectParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L24490)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetObjectParameterivARB(obj := input_obj; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4481)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac79d96647af90b2).

- [`image\gpu\glGetPerfCounterInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L39896)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetPerfCounterInfoINTEL(queryId := input_queryId; counterId := input_counterId; counterNameLength := input_counterNameLength; counterName := input_counterName; counterDescLength := input_counterDescLength; counterDesc := input_counterDesc; counterOffset := input_counterOffset; counterDataSize := input_counterDataSize; counterTypeEnum := input_counterTypeEnum; counterDataTypeEnum := input_counterDataTypeEnum; rawCounterMaxValue := input_rawCounterMaxValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9652)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f21b57ff3483819f).

- [`image\gpu\glGetStageIndexNV`](../../docs/core_catalog/bindings/image.lm2#L3739)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetStageIndexNV(shadertype := input_shadertype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10041)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e98c9e850ec58a53).

- [`image\gpu\glGetUnsignedBytei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L22842)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetUnsignedBytei_vEXT(target := input_target; index := input_index; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8075)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90eb663c9feb25de).

- [`image\gpu\glGetUnsignedBytevEXT`](../../docs/core_catalog/bindings/image.lm2#L24342)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetUnsignedBytevEXT(pname := input_pname; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8074)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f15e21583c74f26).

- [`image\gpu\glGetVideoi64vNV`](../../docs/core_catalog/bindings/image.lm2#L32735)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetVideoi64vNV(video_slot := input_video_slot; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11166)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60223b5561a83f7a).

- [`image\gpu\glGetVideoivNV`](../../docs/core_catalog/bindings/image.lm2#L32661)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetVideoivNV(video_slot := input_video_slot; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ead5e78a8955e0a).

- [`image\gpu\glGetVideoui64vNV`](../../docs/core_catalog/bindings/image.lm2#L32950)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetVideoui64vNV(video_slot := input_video_slot; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11167)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d7d6acf832acd06).

- [`image\gpu\glGetVideouivNV`](../../docs/core_catalog/bindings/image.lm2#L32869)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetVideouivNV(video_slot := input_video_slot; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11165)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e26051c6b747af55).

- [`image\gpu\glGetVkProcAddrNV`](../../docs/core_catalog/bindings/image.lm2#L8073)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetVkProcAddrNV(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10182)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2fe065a8399d5f68).

- [`image\gpu\glGetnMapdv`](../../docs/core_catalog/bindings/image.lm2#L14351)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnMapdv(target := input_target; query := input_query; bufSize := input_bufSize; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_549289d9cf88a044).

- [`image\gpu\glGetnMapdvARB`](../../docs/core_catalog/bindings/image.lm2#L14359)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnMapdvARB(target := input_target; query := input_query; bufSize := input_bufSize; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4267)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5dd8429a27e5f220).

- [`image\gpu\glGetnMapfv`](../../docs/core_catalog/bindings/image.lm2#L14375)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnMapfv(target := input_target; query := input_query; bufSize := input_bufSize; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3127)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4c452aaa87db29c).

- [`image\gpu\glGetnMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L14383)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnMapfvARB(target := input_target; query := input_query; bufSize := input_bufSize; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4268)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fea42da6e1a3ca73).

- [`image\gpu\glGetnMapiv`](../../docs/core_catalog/bindings/image.lm2#L14399)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnMapiv(target := input_target; query := input_query; bufSize := input_bufSize; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f3f19c3d89a6af7).

- [`image\gpu\glGetnMapivARB`](../../docs/core_catalog/bindings/image.lm2#L14407)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnMapivARB(target := input_target; query := input_query; bufSize := input_bufSize; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6c8f6c9ce896898).

- [`image\gpu\glGetnMinmax`](../../docs/core_catalog/bindings/image.lm2#L11388)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnMinmax(target := input_target; reset := input_reset; format := input_format; type := input_type; bufSize := input_bufSize; values := input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3137)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d30e321c933474f9).

- [`image\gpu\glGetnMinmaxARB`](../../docs/core_catalog/bindings/image.lm2#L11398)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnMinmaxARB(target := input_target; reset := input_reset; format := input_format; type := input_type; bufSize := input_bufSize; values := input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4278)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe7ae71d09c90c70).

- [`image\gpu\glIsNameAMD`](../../docs/core_catalog/bindings/image.lm2#L20730)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsNameAMD(identifier := input_identifier; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5935)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2197c95ff40548af).

- [`image\gpu\sgl_get_context`](../../docs/core_catalog/bindings/image.lm2#L54360)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_get_context()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:843](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L843)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_959fe8d6c4661cbd).

<a id="family-commands-lifetime"></a>
### Context setup and shutdown

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `desc`, `view` | Graphics context, its configuration or resource view. Setup/Make takes a description; Destroy/Shutdown ends the corresponding state. |

- [`image\gpu\scb_setup`](../../docs/core_catalog/bindings/image.lm2#L50916)

  setup sokol-cmdbuf

  **Call shape:**

  ```lm2
  image\gpu\sokol\scb_setup(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_cmdbuf.h:403](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L403) · [sokol_cmdbuf.h:404](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L404)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f2d045ae349cc935).

- [`image\gpu\scb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L54547)

  shutdown sokol-cmdbuf

  **Call shape:**

  ```lm2
  image\gpu\sokol\scb_shutdown()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_cmdbuf.h:405](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L405) · [sokol_cmdbuf.h:406](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2688487161835955).

- [`image\gpu\sg_alloc_view`](../../docs/core_catalog/bindings/image.lm2#L54347)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_alloc_view()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6396](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6396)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_20c05f0bb70312b2).

- [`image\gpu\sg_dealloc_view`](../../docs/core_catalog/bindings/image.lm2#L52112)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_dealloc_view(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6402](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6402)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_549f65daf73ae24c).

- [`image\gpu\sg_destroy_view`](../../docs/core_catalog/bindings/image.lm2#L52117)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_destroy_view(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6308](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6308)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fef051df395644fd).

- [`image\gpu\sg_fail_view`](../../docs/core_catalog/bindings/image.lm2#L52122)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_fail_view(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6420](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6420)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c95080c32278c875).

- [`image\gpu\sg_init_view`](../../docs/core_catalog/bindings/image.lm2#L53376)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_init_view(view := input_view; desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6408](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6408)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_500ff17eb1bddbbf).

- [`image\gpu\sg_make_view`](../../docs/core_catalog/bindings/image.lm2#L51162)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_make_view(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6302](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6302)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c9ca93e6bdaa04fd).

- [`image\gpu\sg_setup`](../../docs/core_catalog/bindings/image.lm2#L51046)

  setup and misc functions

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_setup(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6285](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6285) · [sokol_gfx.h:6286](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6286)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5ba4459c1b7e019e).

- [`image\gpu\sg_shutdown`](../../docs/core_catalog/bindings/image.lm2#L54623)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_shutdown()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6287](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6287)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_09a464e7d00e3bb1).

- [`image\gpu\sg_uninit_view`](../../docs/core_catalog/bindings/image.lm2#L52127)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_uninit_view(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6414](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6414)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b2fa4220d459b45c).

- [`image\gpu\sgl_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L52150)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_destroy_context(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:841](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L841)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1b036cec16ffaf27).

- [`image\gpu\sgl_make_context`](../../docs/core_catalog/bindings/image.lm2#L51211)

  context functions

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_make_context(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:839](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L839) · [sokol_gl.h:840](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L840)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2424232952d893dd).

- [`image\gpu\sgl_setup`](../../docs/core_catalog/bindings/image.lm2#L51221)

  setup/shutdown/misc

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_setup(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:831](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L831) · [sokol_gl.h:832](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L832)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a220f83c6ade6f9e).

- [`image\gpu\sgl_shutdown`](../../docs/core_catalog/bindings/image.lm2#L54733)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_shutdown()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:833](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L833)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_92e388445e1634fc).

<a id="family-commands-storage"></a>
### Allowing object-storage reclamation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `objectType`, `name` | Object kind and ID. |
| `option` | Option allowing backing storage to be discarded or requesting its recovery. The returned state reports whether contents survived. |

- [`image\gpu\glObjectPurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L21189)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glObjectPurgeableAPPLE(objectType := input_objectType; name := input_name; option := input_option)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6208)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e67777a98137c46).

- [`image\gpu\glObjectUnpurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L21196)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glObjectUnpurgeableAPPLE(objectType := input_objectType; name := input_name; option := input_option)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6209)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bead1b42371a10a5).

<a id="family-commands-submit"></a>
### Submitting recorded commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cb` | Previously recorded command buffer to submit to the GPU. |

- [`image\gpu\scb_submit`](../../docs/core_catalog/bindings/image.lm2#L51348)

  submit command buffer to sokol-gfx and rewind the command buffer (call inside a sokol-gfx pass)

  **Call shape:**

  ```lm2
  image\gpu\sokol\scb_submit(cb := input_cb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_cmdbuf.h:412](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L412) · [sokol_cmdbuf.h:413](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9473501d55c3ffb2).

<a id="family-commands-trace"></a>
### Tracing API calls

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `trace_hooks` | Sokol call-tracing callbacks. Installation returns the previous callback set. |

- [`image\gpu\sg_install_trace_hooks`](../../docs/core_catalog/bindings/image.lm2#L51152)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_install_trace_hooks(trace_hooks := input_trace_hooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6290](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6290)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fc707a7d40365aa3).

<a id="family-commands-native"></a>
### Native queue and command encoder

**Arguments**

No arguments: these methods return the WebGPU queue or current compute-pass encoder from the active Sokol context.

- [`image\gpu\sg_wgpu_compute_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L54092)

  WebGPU: return WGPUComputePassEncoder of current pass (returns 0 when outside pass or in a render pass)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_wgpu_compute_pass_encoder()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6590](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6590) · [sokol_gfx.h:6591](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6591)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b441dc324649bf94).

- [`image\gpu\sg_wgpu_queue`](../../docs/core_catalog/bindings/image.lm2#L54104)

  WebGPU: return WGPUQueue object

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_wgpu_queue()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6584](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6584) · [sokol_gfx.h:6585](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6585)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c0bac260a452ffbb).

<a id="family-commands-context"></a>
### Context, layer and queue size

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `layer_id` | Context or layer index whose queue state is queried or drawing is performed. |

- [`image\gpu\sgl_default_context`](../../docs/core_catalog/bindings/image.lm2#L54355)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_default_context()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:844](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L844)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1df259ab971c3aaa).

- [`image\gpu\sgl_defaults`](../../docs/core_catalog/bindings/image.lm2#L54660)

  render state functions

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_defaults()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:861](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L861) · [sokol_gl.h:862](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L862)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ff35791416f95e1d).

- [`image\gpu\sgl_layer`](../../docs/core_catalog/bindings/image.lm2#L52925)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_layer(layer_id := input_layer_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:870](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L870)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e7867dcf1ed726f9).

- [`image\gpu\sgl_num_vertices`](../../docs/core_catalog/bindings/image.lm2#L54494)

  get information about recorded vertices and commands in current context

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_num_vertices()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:846](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L846) · [sokol_gl.h:847](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L847)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1f329286b6de9c34).

- [`image\gpu\sgl_set_context`](../../docs/core_catalog/bindings/image.lm2#L52155)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_set_context(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:842](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L842)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_44240057f52ebd0d).

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
