# Diagnostics and implementation information

Diagnostics and implementation information — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-diagnostics"></a>
## Diagnostics and implementation information

Driver and capability information guides configuration. Debug labels and groups associate GPU diagnostics with particular objects and frame stages; a callback receives diagnostic messages.

For example, label a buffer and bracket a frame stage with a debug group. A driver message can then be associated with the named resource and processing stage.

<a id="family-diagnostics-markers"></a>
### Object labels and message groups

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `identifier`, `object`, `name`, `ptr`, `id` | Object kind/ID, sync address or message-group ID. |
| `label`, `message`, `marker`, `string`, `text`, `length`, `len`, `bufSize` | Label/message text and length; for reads, bufSize bounds output storage and length returns actual length. |
| `source`, `type`, `range`, `command_buffer` | Message source/type, named-object range or command buffer receiving the marker. |

- [`image.gpu\InsertGPUDebugLabel`](../../docs/core_catalog/bindings/image.lm2#L43483)

  Inserts an arbitrary string label into the command buffer callstream.

  **Call shape [`SDL_InsertGPUDebugLabel`](../../docs/core_catalog/bindings/image.lm2#L43483):**

  ```lm2
  image.gpu\sdl\InsertGPUDebugLabel(input_command_buffer input_text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Useful for debugging.

  On Direct3D 12, using SDL_InsertGPUDebugLabel requires
  WinPixEventRuntime.dll to be in your PATH or in the same directory as your
  executable. See
  [here](https://devblogs.microsoft.com/pix/winpixeventruntime/)
  for instructions on how to obtain it.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1475)

  Source: [SDL_gpu.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2984) · [LMX adapter: image.lm2:43476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43476) · [SDL_gpu.h:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3000) · [LMX adapter: image.lm2:43476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43476)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0678c502ace02201).

  <a id="reading-method-capi_0678c502ace02201"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\PopGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L46418)

  Ends the most-recently pushed debug group.

  **Call shape [`SDL_PopGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L46418):**

  ```lm2
  image.gpu\sdl\PopGPUDebugGroup(input_command_buffer)
  ```

  <a id="worked-capi_1b2e4bdc5810f645"></a>
  **LMX example · `SDL_PopGPUDebugGroup`**

  Count calls to `PopGPUDebugGroup` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\PopGPUDebugGroup(command_buffer)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  On Direct3D 12, using SDL_PopGPUDebugGroup requires WinPixEventRuntime.dll
  to be in your PATH or in the same directory as your executable. See
  [here](https://devblogs.microsoft.com/pix/winpixeventruntime/)
  for instructions on how to obtain it.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PushGPUDebugGroup

  </details>

  **C implementation:** [SDL_gpu.c:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1519)

  Source: [SDL_gpu.h:3034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3034) · [LMX adapter: image.lm2:46413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46413) · [SDL_gpu.h:3048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3048) · [LMX adapter: image.lm2:46413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46413)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b2e4bdc5810f645).

  <a id="reading-method-capi_1b2e4bdc5810f645"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\PushGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L43472)

  Begins a debug group with an arbitrary name.

  **Call shape [`SDL_PushGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L43472):**

  ```lm2
  image.gpu\sdl\PushGPUDebugGroup(input_command_buffer input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Used for denoting groups of calls when viewing the command buffer
  callstream in a graphics debugging tool.

  Each call to SDL_PushGPUDebugGroup must have a corresponding call to
  SDL_PopGPUDebugGroup.

  On Direct3D 12, using SDL_PushGPUDebugGroup requires WinPixEventRuntime.dll
  to be in your PATH or in the same directory as your executable. See
  [here](https://devblogs.microsoft.com/pix/winpixeventruntime/)
  for instructions on how to obtain it.

  On some backends (e.g. Metal), pushing a debug group during a
  render/blit/compute pass will create a group that is scoped to the native
  pass rather than the command buffer. For best results, if you push a debug
  group during a pass, always pop it in the same pass.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PopGPUDebugGroup

  </details>

  **C implementation:** [SDL_gpu.c:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1497)

  Source: [SDL_gpu.h:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3004) · [LMX adapter: image.lm2:43465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43465) · [SDL_gpu.h:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3030) · [LMX adapter: image.lm2:43465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43465)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e96422d3f2b6247).

  <a id="reading-method-capi_9e96422d3f2b6247"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L9213)

  **Call shape [`glAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L9213):**

  ```lm2
  image.gpu\sdl\glAsyncMarkerSGIX(input_marker)
  ```

  Source: [SDL_opengl_glext.h:12581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12581) · [LMX adapter: image.lm2:9208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9208) · [gl.xml:7417](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7417)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82d75b9c50f2de04).

  <a id="reading-method-capi_82d75b9c50f2de04"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L38709)

  **Call shape [`glDeleteAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L38709):**

  ```lm2
  image.gpu\sdl\glDeleteAsyncMarkersSGIX(input_marker input_range)
  ```

  Source: [SDL_opengl_glext.h:12585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12585) · [LMX adapter: image.lm2:38702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38702) · [gl.xml:10710](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10710)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b0ca935efce9835).

  <a id="reading-method-capi_9b0ca935efce9835"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L8422)

  **Call shape [`glGenAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L8422):**

  ```lm2
  image.gpu\sdl\glGenAsyncMarkersSGIX(input_range)
  ```

  Source: [SDL_opengl_glext.h:12584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12584) · [LMX adapter: image.lm2:8417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8417) · [gl.xml:12817](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12817)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_665aa3e8bd97889e).

  <a id="reading-method-capi_665aa3e8bd97889e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L22978)

  **Call shape [`glGetObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L22978):**

  ```lm2
  image.gpu\sdl\glGetObjectLabel(input_identifier input_name input_bufSize input_length input_label)
  ```

  Source: [SDL_opengl_glext.h:2809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2809) · [LMX adapter: image.lm2:22965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22965) · [gl.xml:14504](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14504)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8753daf2e299660).

  <a id="reading-method-capi_c8753daf2e299660"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetObjectLabelEXT`](../../docs/core_catalog/bindings/image.lm2#L23012)

  **Call shape [`glGetObjectLabelEXT`](../../docs/core_catalog/bindings/image.lm2#L23012):**

  ```lm2
  image.gpu\sdl\glGetObjectLabelEXT(input_type input_object input_bufSize input_length input_label)
  ```

  Source: [SDL_opengl_glext.h:7068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7068) · [LMX adapter: image.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22999) · [gl.xml:14512](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14512)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5cfa8fb3fefda302).

  <a id="reading-method-capi_5cfa8fb3fefda302"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L22995)

  **Call shape [`glGetObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L22995):**

  ```lm2
  image.gpu\sdl\glGetObjectLabelKHR(input_identifier input_name input_bufSize input_length input_label)
  ```

  Source: [SDL_opengles2_gl2ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-131) · [LMX adapter: image.lm2:22982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22982) · [gl.xml:14520](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14520)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f810203c55fb3e9a).

  <a id="reading-method-capi_f810203c55fb3e9a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L43254)

  **Call shape [`glGetObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L43254):**

  ```lm2
  image.gpu\sdl\glGetObjectPtrLabel(input_ptr input_bufSize input_length input_label)
  ```

  Source: [SDL_opengl_glext.h:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2811) · [LMX adapter: image.lm2:43243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43243) · [gl.xml:14548](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14548)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3a08173c9de62bf).

  <a id="reading-method-capi_c3a08173c9de62bf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L43269)

  **Call shape [`glGetObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L43269):**

  ```lm2
  image.gpu\sdl\glGetObjectPtrLabelKHR(input_ptr input_bufSize input_length input_label)
  ```

  Source: [SDL_opengles2_gl2ext.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-133) · [LMX adapter: image.lm2:43258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43258) · [gl.xml:14555](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14555)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e59075d43de0502).

  <a id="reading-method-capi_8e59075d43de0502"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glInsertEventMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L29148)

  **Call shape [`glInsertEventMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L29148):**

  ```lm2
  image.gpu\sdl\glInsertEventMarkerEXT(input_length input_marker)
  ```

  Source: [SDL_opengl_glext.h:7078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7078) · [LMX adapter: image.lm2:29141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29141) · [gl.xml:16781](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16781)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33ee9e6c298434e5).

  <a id="reading-method-capi_33ee9e6c298434e5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L9204)

  **Call shape [`glIsAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L9204):**

  ```lm2
  image.gpu\sdl\glIsAsyncMarkerSGIX(input_marker)
  ```

  Source: [SDL_opengl_glext.h:12586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12586) · [LMX adapter: image.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9199) · [gl.xml:16863](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16863)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9653442c48e7a59e).

  <a id="reading-method-capi_9653442c48e7a59e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLabelObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L23088)

  **Call shape [`glLabelObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L23088):**

  ```lm2
  image.gpu\sdl\glLabelObjectEXT(input_type input_object input_length input_label)
  ```

  Source: [SDL_opengl_glext.h:7067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7067) · [LMX adapter: image.lm2:23077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23077) · [gl.xml:17161](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e370064ec8a28002).

  <a id="reading-method-capi_e370064ec8a28002"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L23028)

  **Call shape [`glObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L23028):**

  ```lm2
  image.gpu\sdl\glObjectLabel(input_identifier input_name input_length input_label)
  ```

  Source: [SDL_opengl_glext.h:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2808) · [LMX adapter: image.lm2:23017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23017) · [gl.xml:19900](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19900)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25903e32b91b893e).

  <a id="reading-method-capi_25903e32b91b893e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L23043)

  **Call shape [`glObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L23043):**

  ```lm2
  image.gpu\sdl\glObjectLabelKHR(input_identifier input_name input_length input_label)
  ```

  Source: [SDL_opengles2_gl2ext.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-130) · [LMX adapter: image.lm2:23032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23032) · [gl.xml:19907](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19907)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70f5c6dd6fde358f).

  <a id="reading-method-capi_70f5c6dd6fde358f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L43283)

  **Call shape [`glObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L43283):**

  ```lm2
  image.gpu\sdl\glObjectPtrLabel(input_ptr input_length input_label)
  ```

  Source: [SDL_opengl_glext.h:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2810) · [LMX adapter: image.lm2:43274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43274) · [gl.xml:19915](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19915)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b516d637a0b41738).

  <a id="reading-method-capi_b516d637a0b41738"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L43296)

  **Call shape [`glObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L43296):**

  ```lm2
  image.gpu\sdl\glObjectPtrLabelKHR(input_ptr input_length input_label)
  ```

  Source: [SDL_opengles2_gl2ext.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-132) · [LMX adapter: image.lm2:43287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43287) · [gl.xml:19921](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19921)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56f64d2464fdcd6e).

  <a id="reading-method-capi_56f64d2464fdcd6e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPopDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L46121)

  **Call shape [`glPopDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L46121):**

  ```lm2
  image.gpu\sdl\glPopDebugGroup()
  ```

  Source: [SDL_opengl_glext.h:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2807) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a71c71e2b97a0190).

  <a id="reading-method-capi_a71c71e2b97a0190"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPopDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L46271)

  **Call shape [`glPopDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L46271):**

  ```lm2
  image.gpu\sdl\glPopDebugGroupKHR()
  ```

  Source: [SDL_opengles2_gl2ext.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-129) · [LMX adapter: image.lm2:46261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46261)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4f89d879f9c346f).

  <a id="reading-method-capi_a4f89d879f9c346f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPopGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L46126)

  **Call shape [`glPopGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L46126):**

  ```lm2
  image.gpu\sdl\glPopGroupMarkerEXT()
  ```

  Source: [SDL_opengl_glext.h:7080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7080) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c994696837fe8a6b).

  <a id="reading-method-capi_c994696837fe8a6b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPushDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L23058)

  **Call shape [`glPushDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L23058):**

  ```lm2
  image.gpu\sdl\glPushDebugGroup(input_source input_id input_length input_message)
  ```

  Source: [SDL_opengl_glext.h:2806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2806) · [LMX adapter: image.lm2:23047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23047) · [gl.xml:22098](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22098)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_456cb9e8bb862ee4).

  <a id="reading-method-capi_456cb9e8bb862ee4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPushDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L23073)

  **Call shape [`glPushDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L23073):**

  ```lm2
  image.gpu\sdl\glPushDebugGroupKHR(input_source input_id input_length input_message)
  ```

  Source: [SDL_opengles2_gl2ext.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-128) · [LMX adapter: image.lm2:23062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23062) · [gl.xml:22105](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22105)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea09c3ff0a5776d4).

  <a id="reading-method-capi_ea09c3ff0a5776d4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPushGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L29154)

  **Call shape [`glPushGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L29154):**

  ```lm2
  image.gpu\sdl\glPushGroupMarkerEXT(input_length input_marker)
  ```

  Source: [SDL_opengl_glext.h:7079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7079) · [LMX adapter: image.lm2:29141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29141) · [gl.xml:22113](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22113)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b119a95ca527527d).

  <a id="reading-method-capi_b119a95ca527527d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStringMarkerGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L28699)

  **Call shape [`glStringMarkerGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L28699):**

  ```lm2
  image.gpu\sdl\glStringMarkerGREMEDY(input_len input_string)
  ```

  Source: [SDL_opengl_glext.h:9400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9400) · [LMX adapter: image.lm2:28692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28692) · [gl.xml:23745](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23745)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73fb423d9ea931bf).

  <a id="reading-method-capi_73fb423d9ea931bf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_pop_debug_group`](../../docs/core_catalog/bindings/image.lm2#L56292)

  **Call shape [`sg_pop_debug_group`](../../docs/core_catalog/bindings/image.lm2#L56292):**

  ```lm2
  image.gpu\sokol\sg_pop_debug_group()
  ```

  **Implementation in header:** [sokol_gfx.h:30113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30113) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gfx.h:6292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6292) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_37265cdaeacc12d3).

  <a id="reading-method-capi_37265cdaeacc12d3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_push_debug_group`](../../docs/core_catalog/bindings/image.lm2#L54111)

  **Call shape [`sg_push_debug_group`](../../docs/core_catalog/bindings/image.lm2#L54111):**

  ```lm2
  image.gpu\sokol\sg_push_debug_group(input_name)
  ```

  **Implementation in header:** [sokol_gfx.h:30106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30106) · [LMX adapter: image.lm2:54107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54107)

  Source: [sokol_gfx.h:6291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6291) · [LMX adapter: image.lm2:54107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54107) · [sokol_gfx.h:6291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6291) · [LMX adapter: image.lm2:54107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54107)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_553395a61496c229).

  <a id="reading-method-capi_553395a61496c229"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-diagnostics-messages"></a>
### Receiving and controlling messages

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `callback`, `userParam`, `user_data`, `ctx` | Message callback and its user data/context. Keep the data alive until the callback is removed. |
| `source`, `sources`, `type`, `types`, `severity`, `severities`, `category`, `categories`, `id`, `ids`, `count`, `enabled` | Source/type/severity/message-ID filters; enabled selects whether matching messages are enabled, and count gives entry count. |
| `message`, `messageLog`, `buf`, `bufSize`, `length`, `lengths` | Message text or log buffer, byte capacity and returned message lengths. |
| `renderer`, `str`, `x`, `y` | Renderer, text and screen coordinates for debug printing. |
| `fmt`, `varargs`, `filename`, `line_nr`, `tag`, `log_item`, `log_level` | Message format/arguments, file/line, subsystem and log item/level. |

- [`image.gpu\RenderDebugText`](../../docs/core_catalog/bindings/image.lm2#L44617)

  Draw debug text to an SDL_Renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderDebugText`](../../docs/core_catalog/bindings/image.lm2#L44617):**

  ```lm2
  image.gpu\sdl\RenderDebugText(input_renderer input_x input_y input_str)
  ```

  <a id="worked-capi_9909b83c0c330c66"></a>
  **LMX example · `SDL_RenderDebugText`**

  Record the answer from `RenderDebugText` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\RenderDebugText(renderer x y str)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function will render a string of text to an SDL_Renderer. Note that
  this is a convenience function for debugging, with severe limitations, and
  not intended to be used for production apps and games.

  Among these limitations:

  - It accepts UTF-8 strings, but will only renders ASCII characters.
  - It has a single, tiny size (8x8 pixels). You can use logical presentation
  or SDL_SetRenderScale() to adjust it.
  - It uses a simple, hardcoded bitmap font. It does not allow different font
  selections and it does not support truetype, for proper scaling.
  - It does no word-wrapping and does not treat newline characters as a line
  break. If the text goes out of the window, it's gone.

  For serious text rendering, there are several good options, such as
  SDL_ttf, stb_truetype, or other external libraries.

  On first use, this will create an internal texture for rendering glyphs.
  This texture will live until the renderer is destroyed.

  The text is drawn in the color specified by SDL_SetRenderDrawColor().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderDebugTextFormat
  sa: SDL_DEBUG_TEXT_FONT_CHARACTER_SIZE

  </details>

  **C implementation:** [SDL_render.c:6010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-6010)

  Source: [SDL_render.h:2817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2817) · [LMX adapter: image.lm2:44605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44605) · [SDL_render.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2856) · [LMX adapter: image.lm2:44605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44605)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9909b83c0c330c66).

  <a id="reading-method-capi_9909b83c0c330c66"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderDebugTextFormat`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad3ee8c3b4f8cb2b)

  Draw debug text to an SDL_Renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call form `SDL_RenderDebugTextFormat`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  This function will render a printf()-style format string to a renderer.
  Note that this is a convenience function for debugging, with severe
  limitations, and is not intended to be used for production apps and games.

  For the full list of limitations and other useful information, see
  SDL_RenderDebugText.

  ... additional parameters matching % tokens in the `fmt` string, if
  any.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderDebugText
  sa: SDL_DEBUG_TEXT_FONT_CHARACTER_SIZE

  </details>

  **C implementation:** [SDL_render.c:6039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-6039)

  Source: [SDL_render.h:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2858) · [LMX description: platform_extra_sdl3.lmx:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5774) · [SDL_render.h:2884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2884) · [LMX description: platform_extra_sdl3.lmx:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5774)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad3ee8c3b4f8cb2b).

  <a id="reading-method-capi_ad3ee8c3b4f8cb2b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\glDebugMessageCallback`](../../docs/core_catalog/bindings/image.lm2#L12062)

  **Call shape [`glDebugMessageCallback`](../../docs/core_catalog/bindings/image.lm2#L12062):**

  ```lm2
  image.gpu\sdl\glDebugMessageCallback(input_callback input_userParam)
  ```

  Source: [SDL_opengl_glext.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2804) · [LMX adapter: image.lm2:12055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12055) · [gl.xml:10573](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10573)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8465ab63cb5faf44).

  <a id="reading-method-capi_8465ab63cb5faf44"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDebugMessageCallbackAMD`](../../docs/core_catalog/bindings/image.lm2#L12026)

  **Call shape [`glDebugMessageCallbackAMD`](../../docs/core_catalog/bindings/image.lm2#L12026):**

  ```lm2
  image.gpu\sdl\glDebugMessageCallbackAMD(input_callback input_userParam)
  ```

  Source: [SDL_opengl_glext.h:5719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5719) · [LMX adapter: image.lm2:12019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12019) · [gl.xml:10578](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10578)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43461cddb74d8aad).

  <a id="reading-method-capi_43461cddb74d8aad"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDebugMessageCallbackARB`](../../docs/core_catalog/bindings/image.lm2#L12038)

  **Call shape [`glDebugMessageCallbackARB`](../../docs/core_catalog/bindings/image.lm2#L12038):**

  ```lm2
  image.gpu\sdl\glDebugMessageCallbackARB(input_callback input_userParam)
  ```

  Source: [SDL_opengl_glext.h:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3370) · [LMX adapter: image.lm2:12031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12031) · [gl.xml:10583](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10583)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f8ee3fb86ca90e6).

  <a id="reading-method-capi_8f8ee3fb86ca90e6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDebugMessageCallbackKHR`](../../docs/core_catalog/bindings/image.lm2#L12050)

  **Call shape [`glDebugMessageCallbackKHR`](../../docs/core_catalog/bindings/image.lm2#L12050):**

  ```lm2
  image.gpu\sdl\glDebugMessageCallbackKHR(input_callback input_userParam)
  ```

  Source: [SDL_opengles2_gl2ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-126) · [LMX adapter: image.lm2:12043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12043) · [gl.xml:10589](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10589)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0171df224bc5bab1).

  <a id="reading-method-capi_0171df224bc5bab1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDebugMessageControl`](../../docs/core_catalog/bindings/image.lm2#L13129)

  **Call shape [`glDebugMessageControl`](../../docs/core_catalog/bindings/image.lm2#L13129):**

  ```lm2
  image.gpu\sdl\glDebugMessageControl(input_source input_type input_severity input_count input_ids input_enabled)
  ```

  Source: [SDL_opengl_glext.h:2802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2802) · [LMX adapter: image.lm2:13115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13115) · [glDebugMessageControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDebugMessageControl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d13d382c10bca226).

  <a id="reading-method-capi_d13d382c10bca226"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDebugMessageControlARB`](../../docs/core_catalog/bindings/image.lm2#L13140)

  **Call shape [`glDebugMessageControlARB`](../../docs/core_catalog/bindings/image.lm2#L13140):**

  ```lm2
  image.gpu\sdl\glDebugMessageControlARB(input_source input_type input_severity input_count input_ids input_enabled)
  ```

  Source: [SDL_opengl_glext.h:3368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3368) · [LMX adapter: image.lm2:13115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13115) · [glDebugMessageControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDebugMessageControl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecf61f198be926ee).

  <a id="reading-method-capi_ecf61f198be926ee"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L13158)

  **Call shape [`glDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L13158):**

  ```lm2
  image.gpu\sdl\glDebugMessageControlKHR(input_source input_type input_severity input_count input_ids input_enabled)
  ```

  Source: [SDL_opengles2_gl2ext.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-124) · [LMX adapter: image.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13144) · [glDebugMessageControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDebugMessageControl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b4cc2741c92c867).

  <a id="reading-method-capi_0b4cc2741c92c867"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDebugMessageEnableAMD`](../../docs/core_catalog/bindings/image.lm2#L15329)

  **Call shape [`glDebugMessageEnableAMD`](../../docs/core_catalog/bindings/image.lm2#L15329):**

  ```lm2
  image.gpu\sdl\glDebugMessageEnableAMD(input_category input_severity input_count input_ids input_enabled)
  ```

  Source: [SDL_opengl_glext.h:5717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5717) · [LMX adapter: image.lm2:15317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15317) · [gl.xml:10624](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10624)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f2491980211e5a7).

  <a id="reading-method-capi_3f2491980211e5a7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDebugMessageInsert`](../../docs/core_catalog/bindings/image.lm2#L15448)

  **Call shape [`glDebugMessageInsert`](../../docs/core_catalog/bindings/image.lm2#L15448):**

  ```lm2
  image.gpu\sdl\glDebugMessageInsert(input_source input_type input_id input_severity input_length input_buf)
  ```

  Source: [SDL_opengl_glext.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2803) · [LMX adapter: image.lm2:15434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15434) · [gl.xml:10632](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10632)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37c4bacbc1125c1e).

  <a id="reading-method-capi_37c4bacbc1125c1e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDebugMessageInsertAMD`](../../docs/core_catalog/bindings/image.lm2#L15723)

  **Call shape [`glDebugMessageInsertAMD`](../../docs/core_catalog/bindings/image.lm2#L15723):**

  ```lm2
  image.gpu\sdl\glDebugMessageInsertAMD(input_category input_severity input_id input_length input_buf)
  ```

  Source: [SDL_opengl_glext.h:5718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5718) · [LMX adapter: image.lm2:15711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15711) · [gl.xml:10641](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10641)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5ce28063105d9e6).

  <a id="reading-method-capi_d5ce28063105d9e6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDebugMessageInsertARB`](../../docs/core_catalog/bindings/image.lm2#L15458)

  **Call shape [`glDebugMessageInsertARB`](../../docs/core_catalog/bindings/image.lm2#L15458):**

  ```lm2
  image.gpu\sdl\glDebugMessageInsertARB(input_source input_type input_id input_severity input_length input_buf)
  ```

  Source: [SDL_opengl_glext.h:3369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3369) · [LMX adapter: image.lm2:15434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15434) · [gl.xml:10649](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10649)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a74c07ece553b95).

  <a id="reading-method-capi_5a74c07ece553b95"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDebugMessageInsertKHR`](../../docs/core_catalog/bindings/image.lm2#L15476)

  **Call shape [`glDebugMessageInsertKHR`](../../docs/core_catalog/bindings/image.lm2#L15476):**

  ```lm2
  image.gpu\sdl\glDebugMessageInsertKHR(input_source input_type input_id input_severity input_length input_buf)
  ```

  Source: [SDL_opengles2_gl2ext.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-125) · [LMX adapter: image.lm2:15462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15462) · [gl.xml:10659](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10659)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb3de46ff5aab074).

  <a id="reading-method-capi_cb3de46ff5aab074"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetDebugMessageLog`](../../docs/core_catalog/bindings/image.lm2#L39115)

  **Call shape [`glGetDebugMessageLog`](../../docs/core_catalog/bindings/image.lm2#L39115):**

  ```lm2
  image.gpu\sdl\glGetDebugMessageLog(input_count input_bufSize input_sources input_types input_ids input_severities input_lengths input_messageLog)
  ```

  Source: [SDL_opengl_glext.h:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2805) · [LMX adapter: image.lm2:39096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39096) · [glGetDebugMessageLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetDebugMessageLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84a649ea6bd4eebf).

  <a id="reading-method-capi_84a649ea6bd4eebf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetDebugMessageLogAMD`](../../docs/core_catalog/bindings/image.lm2#L39172)

  **Call shape [`glGetDebugMessageLogAMD`](../../docs/core_catalog/bindings/image.lm2#L39172):**

  ```lm2
  image.gpu\sdl\glGetDebugMessageLogAMD(input_count input_bufSize input_categories input_severities input_ids input_lengths input_message)
  ```

  Source: [SDL_opengl_glext.h:5720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5720) · [LMX adapter: image.lm2:39156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39156) · [gl.xml:13537](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13537)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ebb4fbb669750fe).

  <a id="reading-method-capi_8ebb4fbb669750fe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetDebugMessageLogARB`](../../docs/core_catalog/bindings/image.lm2#L39128)

  **Call shape [`glGetDebugMessageLogARB`](../../docs/core_catalog/bindings/image.lm2#L39128):**

  ```lm2
  image.gpu\sdl\glGetDebugMessageLogARB(input_count input_bufSize input_sources input_types input_ids input_severities input_lengths input_messageLog)
  ```

  Source: [SDL_opengl_glext.h:3371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3371) · [LMX adapter: image.lm2:39096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39096) · [glGetDebugMessageLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetDebugMessageLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c1326e68d11e15a).

  <a id="reading-method-capi_8c1326e68d11e15a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetDebugMessageLogKHR`](../../docs/core_catalog/bindings/image.lm2#L39151)

  **Call shape [`glGetDebugMessageLogKHR`](../../docs/core_catalog/bindings/image.lm2#L39151):**

  ```lm2
  image.gpu\sdl\glGetDebugMessageLogKHR(input_count input_bufSize input_sources input_types input_ids input_severities input_lengths input_messageLog)
  ```

  Source: [SDL_opengles2_gl2ext.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-127) · [LMX adapter: image.lm2:39132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39132) · [glGetDebugMessageLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetDebugMessageLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2144c92a8341c85).

  <a id="reading-method-capi_e2144c92a8341c85"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetError`](../../docs/core_catalog/bindings/image.lm2#L45964)

  **Call shape [`glGetError`](../../docs/core_catalog/bindings/image.lm2#L45964):**

  ```lm2
  image.gpu\sdl\glGetError()
  ```

  Source: [SDL_opengl.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-868) · [LMX adapter: image.lm2:45959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45959)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bd5ca52e65cd25b).

  <a id="reading-method-capi_0bd5ca52e65cd25b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_context_error`](../../docs/core_catalog/bindings/image.lm2#L57730)

  **Call shape [`sgl_context_error`](../../docs/core_catalog/bindings/image.lm2#L57730):**

  ```lm2
  image.gpu\sokol\sgl_context_error(input_ctx)
  ```

  **Implementation in header:** [sokol_gl.h:3719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3719) · [LMX adapter: image.lm2:57725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57725)

  Source: [sokol_gl.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-837) · [LMX adapter: image.lm2:57725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57725)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e63e39ccee0d5ee3).

  <a id="reading-method-capi_e63e39ccee0d5ee3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_error`](../../docs/core_catalog/bindings/image.lm2#L56160)

  **Call shape [`sgl_error`](../../docs/core_catalog/bindings/image.lm2#L56160):**

  ```lm2
  image.gpu\sokol\sgl_error()
  ```

  **Implementation in header:** [sokol_gl.h:3707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3707) · [LMX adapter: image.lm2:56155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56155)

  Source: [sokol_gl.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-836) · [LMX adapter: image.lm2:56155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56155)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3153398117d01318).

  <a id="reading-method-capi_3153398117d01318"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\slog_func`](../../docs/core_catalog/bindings/image.lm2#L54692)

  Plug this function into the 'logger.func' struct item when initializing any of the sokol headers. For instance for sokol_audio.h it would look like this:

  **Call shape [`slog_func`](../../docs/core_catalog/bindings/image.lm2#L54692):**

  ```lm2
  image.gpu\sokol\slog_func(input_tag input_log_level input_log_item input_message input_line_nr input_filename input_user_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  saudio_setup(&(saudio_desc){
  .logger = {
  .func = slog_func
  }
  });

  </details>

  **Implementation in header:** [sokol_log.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=en#line-252) · [LMX adapter: image.lm2:54675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54675)

  Source: [sokol_log.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=en#line-124) · [LMX adapter: image.lm2:54675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54675) · [sokol_log.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=en#line-134) · [LMX adapter: image.lm2:54675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54675)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ccf8395681f46c77).

  <a id="reading-method-capi_ccf8395681f46c77"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-diagnostics-capabilities"></a>
### Drivers and capabilities

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `name`, `index` | Requested capability/driver string and index. |
| `driverControl`, `driverControls`, `num`, `size` | Driver-control ID or output list, capacity and returned count. |
| `driverControlString`, `bufSize`, `length` | Control-description buffer, capacity and returned string length. |

- [`image.gpu\GetGPUDriver`](../../docs/core_catalog/bindings/image.lm2#L10156)

  Get the name of a built in GPU driver.

  **Result:** the name of the GPU driver with the given **index**.

  **Call shape [`SDL_GetGPUDriver`](../../docs/core_catalog/bindings/image.lm2#L10156):**

  ```lm2
  image.gpu\sdl\GetGPUDriver(input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The GPU drivers are presented in the order in which they are normally
  checked during initialization.

  The names of drivers are all simple, low-ASCII identifiers, like "vulkan",
  "metal" or "direct3d12". These never have Unicode characters, and are not
  meant to be proper names.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumGPUDrivers

  </details>

  **C implementation:** [SDL_gpu.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-768)

  Source: [SDL_gpu.h:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2448) · [LMX adapter: image.lm2:10149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10149) · [SDL_gpu.h:2465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2465) · [LMX adapter: image.lm2:10149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10149)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b11dee73f3ca112e).

  <a id="reading-method-capi_b11dee73f3ca112e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\GetNumGPUDrivers`](../../docs/core_catalog/bindings/image.lm2#L46297)

  Get the number of GPU drivers compiled into SDL.

  **Result:** the number of built in GPU drivers.

  **Call shape [`SDL_GetNumGPUDrivers`](../../docs/core_catalog/bindings/image.lm2#L46297):**

  ```lm2
  image.gpu\sdl\GetNumGPUDrivers()
  ```

  <a id="worked-capi_30764ace3500210b"></a>
  **LMX example · `SDL_GetNumGPUDrivers`**

  Compare the result of `GetNumGPUDrivers` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := image.gpu\sdl\GetNumGPUDrivers(), atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGPUDriver

  </details>

  **C implementation:** [SDL_gpu.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-759)

  Source: [SDL_gpu.h:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2437) · [LMX adapter: image.lm2:46290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46290) · [SDL_gpu.h:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2446) · [LMX adapter: image.lm2:46290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30764ace3500210b).

  <a id="reading-method-capi_30764ace3500210b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\GetNumRenderDrivers`](../../docs/core_catalog/bindings/image.lm2#L46304)

  Get the number of 2D rendering drivers available for the current display.

  **Result:** the number of built in render drivers.

  **Call shape [`SDL_GetNumRenderDrivers`](../../docs/core_catalog/bindings/image.lm2#L46304):**

  ```lm2
  image.gpu\sdl\GetNumRenderDrivers()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A render driver is a set of code that handles rendering and texture
  management on a particular display. Normally there is only one, but some
  drivers may have several available with different capabilities.

  There may be none if SDL was compiled without render support.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateRenderer
  sa: SDL_GetRenderDriver

  </details>

  **C implementation:** [SDL_render.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-892)

  Source: [SDL_render.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-174) · [LMX adapter: image.lm2:46290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46290) · [SDL_render.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-192) · [LMX adapter: image.lm2:46290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91a2ffae1ecc01b5).

  <a id="reading-method-capi_91a2ffae1ecc01b5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderDriver`](../../docs/core_catalog/bindings/image.lm2#L10163)

  Use this function to get the name of a built in 2D rendering driver.

  **Result:** the name of the rendering driver at the requested index, or NULL
  if an invalid index was specified.

  **Call shape [`SDL_GetRenderDriver`](../../docs/core_catalog/bindings/image.lm2#L10163):**

  ```lm2
  image.gpu\sdl\GetRenderDriver(input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The list of rendering drivers is given in the order that they are normally
  initialized by default; the drivers that seem more reasonable to choose
  first (as far as the SDL developers believe) are earlier in the list.

  The names of drivers are all simple, low-ASCII identifiers, like "opengl",
  "direct3d12" or "metal". These never have Unicode characters, and are not
  meant to be proper names.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumRenderDrivers

  </details>

  **C implementation:** [SDL_render.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-901)

  Source: [SDL_render.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-194) · [LMX adapter: image.lm2:10149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10149) · [SDL_render.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-216) · [LMX adapter: image.lm2:10149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10149)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7aca7f490b0227d).

  <a id="reading-method-capi_c7aca7f490b0227d"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\glDisableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L8822)

  **Call shape [`glDisableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L8822):**

  ```lm2
  image.gpu\sdl\glDisableDriverControlQCOM(input_driverControl)
  ```

  Source: [SDL_opengles2_gl2ext.h:3832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3832) · [LMX adapter: image.lm2:8817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8817) · [gl.xml:11092](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8a8034f3eb4d2ef).

  <a id="reading-method-capi_a8a8034f3eb4d2ef"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEnableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L8827)

  **Call shape [`glEnableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L8827):**

  ```lm2
  image.gpu\sdl\glEnableDriverControlQCOM(input_driverControl)
  ```

  Source: [SDL_opengles2_gl2ext.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3831) · [LMX adapter: image.lm2:8817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8817) · [gl.xml:11789](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11789)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fea27627aa57b98).

  <a id="reading-method-capi_5fea27627aa57b98"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetDriverControlStringQCOM`](../../docs/core_catalog/bindings/image.lm2#L39188)

  **Call shape [`glGetDriverControlStringQCOM`](../../docs/core_catalog/bindings/image.lm2#L39188):**

  ```lm2
  image.gpu\sdl\glGetDriverControlStringQCOM(input_driverControl input_bufSize input_length input_driverControlString)
  ```

  Source: [SDL_opengles2_gl2ext.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3830) · [LMX adapter: image.lm2:39177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39177) · [gl.xml:13603](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13603)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_596aa07deae38a24).

  <a id="reading-method-capi_596aa07deae38a24"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetDriverControlsQCOM`](../../docs/core_catalog/bindings/image.lm2#L43347)

  **Call shape [`glGetDriverControlsQCOM`](../../docs/core_catalog/bindings/image.lm2#L43347):**

  ```lm2
  image.gpu\sdl\glGetDriverControlsQCOM(input_num input_size input_driverControls)
  ```

  Source: [SDL_opengles2_gl2ext.h:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3829) · [LMX adapter: image.lm2:43338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43338) · [gl.xml:13610](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13610)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8bb992ef73f403d).

  <a id="reading-method-capi_e8bb992ef73f403d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetString`](../../docs/core_catalog/bindings/image.lm2#L5862)

  **Call shape [`glGetString`](../../docs/core_catalog/bindings/image.lm2#L5862):**

  ```lm2
  image.gpu\sdl\glGetString(input_name)
  ```

  Source: [SDL_opengl.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-870) · [LMX adapter: image.lm2:5856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5856) · [glGetString.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetString.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5005b01d03aca8f1).

  <a id="reading-method-capi_5005b01d03aca8f1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetStringi`](../../docs/core_catalog/bindings/image.lm2#L22255)

  **Call shape [`glGetStringi`](../../docs/core_catalog/bindings/image.lm2#L22255):**

  ```lm2
  image.gpu\sdl\glGetStringi(input_name input_index)
  ```

  Source: [SDL_opengl_glext.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1559) · [LMX adapter: image.lm2:22247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22247) · [glGetString.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetString.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fab46294236d331).

  <a id="reading-method-capi_9fab46294236d331"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-diagnostics-names"></a>
### Graphics-resource names

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `buffer`, `text` | SDL device, its buffer and debug name assigned to the buffer. |

- [`image.gpu\SetGPUBufferName`](../../docs/core_catalog/bindings/image.lm2#L43857)

  Sets an arbitrary string constant to label a buffer.

  **Call shape [`SDL_SetGPUBufferName`](../../docs/core_catalog/bindings/image.lm2#L43857):**

  ```lm2
  image.gpu\sdl\SetGPUBufferName(input_device input_buffer input_text)
  ```

  <a id="worked-capi_d875618aea54ec70"></a>
  **LMX example · `SDL_SetGPUBufferName`**

  Call `SetGPUBufferName` only after a settings change.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\SetGPUBufferName(device buffer text)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  You should use SDL_PROP_GPU_BUFFER_CREATE_NAME_STRING with
  SDL_CreateGPUBuffer instead of this function to avoid thread safety issues.

  Debug Naming

  threadsafety: This function is not thread safe, you must make sure the
  buffer is not simultaneously used by any other thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUBuffer

  </details>

  **C implementation:** [SDL_gpu.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1433)

  Source: [SDL_gpu.c:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1431) · [SDL_gpu.h:2939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2939) · [LMX adapter: image.lm2:43848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43848)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d875618aea54ec70).

  <a id="reading-method-capi_d875618aea54ec70"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-diagnostics-valid"></a>
### Subsystem validity

**Arguments**

No arguments: sg_isvalid reports whether the current Sokol graphics subsystem is initialized.

- [`image.gpu\sg_isvalid`](../../docs/core_catalog/bindings/image.lm2#L55888)

  **Call shape [`sg_isvalid`](../../docs/core_catalog/bindings/image.lm2#L55888):**

  ```lm2
  image.gpu\sokol\sg_isvalid()
  ```

  <a id="worked-capi_5ba9f62d7d2ec7ef"></a>
  **LMX example · `sg_isvalid`**

  Record the answer from `sg_isvalid` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sokol\sg_isvalid()
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [sokol_gfx.h:28818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28818) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55829)

  Source: [sokol_gfx.h:6288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6288) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55829)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5ba9f62d7d2ec7ef).

  <a id="reading-method-capi_5ba9f62d7d2ec7ef"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
