# Buffers and data transfer

Buffers and data transfer — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56224) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2633) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-buffers"></a>
## Buffers and data transfer

Buffers store vertices, indices and other GPU data. Allocating storage, filling it and binding it to commands are separate steps. SDL transfer buffers stage transfers between application memory and the GPU.

Triangle data: three coordinate pairs and three indices. The vertex buffer contains six floats; the index buffer contains three u16 values.

```lmx
Triangle:
    [3][2]float: position [[-1.0 -1.0] [1.0 -1.0] [0.0 1.0]]
    [3]u16: index [0 1 2]
```

<a id="family-buffers-lifetime"></a>
### Storage lifetime

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `buffer`, `buffers`, `buf`, `transfer_buffer`, `memoryObjects`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `createinfo`, `desc` | Description of buffer size, usage and initial contents. |
| `offset`, `length`, `size` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `access`, `address`, `index`, `pname`, `n`, `user_data` | Access mode, address/binding index, selected property or object count. user_data is forwarded to the allocator. |

- [`image\gpu\CreateGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L46227)

  Creates a buffer object to be used in graphics or compute workflows.

  **Result:** a buffer object on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L46227):**

  ```lm2
  image\gpu\sdl\CreateGPUBuffer(input_device input_createinfo)
  ```

  <a id="worked-capi_77f84acf5b8ac998"></a>
  **LMX example · `SDL_CreateGPUBuffer`**

  Save the address returned by `CreateGPUBuffer` and check it before accessing the data.

  ```lm2
  @image\gpu\sdl\SDL_GPUBuffer: address := image\gpu\sdl\CreateGPUBuffer(device createinfo)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The contents of this buffer are undefined until data is written to the
  buffer.

  Note that certain combinations of usage flags are invalid. For example, a
  buffer cannot have both the VERTEX and INDEX flags.

  If you use a STORAGE flag, the data in the buffer must respect std140
  layout conventions. In practical terms this means you must ensure that vec3
  and vec4 fields are 16-byte aligned.

  For better understanding of underlying concepts and memory management with
  SDL GPU API, you may refer
  [this blog post](https://moonside.games/posts/sdl-gpu-concepts-cycling/)
  .

  There are optional properties that can be provided through `props`. These
  are the supported properties:

  - `SDL_PROP_GPU_BUFFER_CREATE_NAME_STRING`: a name that can be displayed in
  debugging tools.

  since: This function is available since SDL 3.2.0.

  sa: SDL_UploadToGPUBuffer
  sa: SDL_DownloadFromGPUBuffer
  sa: SDL_CopyGPUBufferToBuffer
  sa: SDL_BindGPUVertexBuffers
  sa: SDL_BindGPUIndexBuffer
  sa: SDL_BindGPUVertexStorageBuffers
  sa: SDL_BindGPUFragmentStorageBuffers
  sa: SDL_DrawGPUPrimitivesIndirect
  sa: SDL_DrawGPUIndexedPrimitivesIndirect
  sa: SDL_BindGPUComputeStorageBuffers
  sa: SDL_DispatchGPUComputeIndirect
  sa: SDL_ReleaseGPUBuffer

  </details>

  **C implementation:** [SDL_gpu.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1378)

  Source: [SDL_gpu.h:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2854) · [LMX adapter: image.lm2:46218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46218) · [SDL_gpu.h:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2898) · [LMX adapter: image.lm2:46218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46218)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77f84acf5b8ac998).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CreateGPUBuffer](https://wiki.libsdl.org/SDL3/SDL_CreateGPUBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L46314)

  Creates a transfer buffer to be used when uploading to or downloading from graphics resources.

  **Result:** a transfer buffer on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L46314):**

  ```lm2
  image\gpu\sdl\CreateGPUTransferBuffer(input_device input_createinfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Download buffers can be particularly expensive to create, so it is good
  practice to reuse them if data will be downloaded regularly.

  There are optional properties that can be provided through `props`. These
  are the supported properties:

  - `SDL_PROP_GPU_TRANSFERBUFFER_CREATE_NAME_STRING`: a name that can be
  displayed in debugging tools.

  since: This function is available since SDL 3.2.0.

  sa: SDL_UploadToGPUBuffer
  sa: SDL_DownloadFromGPUBuffer
  sa: SDL_UploadToGPUTexture
  sa: SDL_DownloadFromGPUTexture
  sa: SDL_ReleaseGPUTransferBuffer

  </details>

  **C implementation:** [SDL_gpu.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1404)

  Source: [SDL_gpu.h:2904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2904) · [LMX adapter: image.lm2:46304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46304) · [SDL_gpu.h:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2931) · [LMX adapter: image.lm2:46304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46304)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7524ffa2678a9fe6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CreateGPUTransferBuffer](https://wiki.libsdl.org/SDL3/SDL_CreateGPUTransferBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L45955)

  Frees the given buffer as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L45955):**

  ```lm2
  image\gpu\sdl\ReleaseGPUBuffer(input_device input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the buffer after calling this function.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1567)

  Source: [SDL_gpu.h:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3081) · [LMX adapter: image.lm2:45948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45948) · [SDL_gpu.h:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3091) · [LMX adapter: image.lm2:45948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45948)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_441c7d3d762a7fae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_ReleaseGPUBuffer](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L46080)

  Frees the given transfer buffer as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L46080):**

  ```lm2
  image\gpu\sdl\ReleaseGPUTransferBuffer(input_device input_transfer_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the transfer buffer after calling this function.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1582)

  Source: [SDL_gpu.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3095) · [LMX adapter: image.lm2:46073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46073) · [SDL_gpu.h:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3105) · [LMX adapter: image.lm2:46073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46073)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e55c8bd157e88948).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_ReleaseGPUTransferBuffer](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUTransferBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBufferRangeNV`](../../docs/core_catalog/bindings/image.lm2#L24724)

  **Call shape [`glBindBufferRangeNV`](../../docs/core_catalog/bindings/image.lm2#L24724):**

  ```lm2
  image\gpu\sdl\glBindBufferRangeNV(input_target input_index input_buffer input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:11731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11731) · [LMX adapter: image.lm2:24687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24687) · [glBindBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b853f83725136947).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferAddressRangeNV`](../../docs/core_catalog/bindings/image.lm2#L24640)

  **Call shape [`glBufferAddressRangeNV`](../../docs/core_catalog/bindings/image.lm2#L24640):**

  ```lm2
  image\gpu\sdl\glBufferAddressRangeNV(input_pname input_index input_address input_length)
  ```

  Source: [SDL_opengl_glext.h:11917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11917) · [LMX adapter: image.lm2:24629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24629) · [gl.xml:8292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e0951551e1db50a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateBuffers`](../../docs/core_catalog/bindings/image.lm2#L30302)

  **Call shape [`glCreateBuffers`](../../docs/core_catalog/bindings/image.lm2#L30302):**

  ```lm2
  image\gpu\sdl\glCreateBuffers(input_n input_buffers)
  ```

  Source: [SDL_opengl_glext.h:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3024) · [LMX adapter: image.lm2:30295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30295) · [glCreateBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36ab071606b6ef69).

  **Further reading:** [DevDocs: glCreateBuffers](https://devdocs.io/opengl~4/glcreatebuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L30428)

  **Call shape [`glCreateMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L30428):**

  ```lm2
  image\gpu\sdl\glCreateMemoryObjectsEXT(input_n input_memoryObjects)
  ```

  Source: [SDL_opengl_glext.h:8078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8078) · [LMX adapter: image.lm2:30421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30421) · [gl.xml:10450](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_952bb512db8b7c97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteBuffers`](../../docs/core_catalog/bindings/image.lm2#L30770)

  **Call shape [`glDeleteBuffers`](../../docs/core_catalog/bindings/image.lm2#L30770):**

  ```lm2
  image\gpu\sdl\glDeleteBuffers(input_n input_buffers)
  ```

  Source: [SDL_opengl_glext.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-846) · [LMX adapter: image.lm2:30763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30763) · [glDeleteBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cfd063f17ffe8780).

  **Further reading:** [DevDocs: glDeleteBuffers](https://devdocs.io/opengl~4/gldeletebuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L30776)

  **Call shape [`glDeleteBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L30776):**

  ```lm2
  image\gpu\sdl\glDeleteBuffersARB(input_n input_buffers)
  ```

  Source: [SDL_opengl_glext.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5041) · [LMX adapter: image.lm2:30763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30763) · [glDeleteBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d5d87dc15c1abff).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L30878)

  **Call shape [`glDeleteMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L30878):**

  ```lm2
  image\gpu\sdl\glDeleteMemoryObjectsEXT(input_n input_memoryObjects)
  ```

  Source: [SDL_opengl_glext.h:8076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8076) · [LMX adapter: image.lm2:30871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30871) · [gl.xml:10770](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10770)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f870c951cb9b3fa5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenBuffers`](../../docs/core_catalog/bindings/image.lm2#L30308)

  **Call shape [`glGenBuffers`](../../docs/core_catalog/bindings/image.lm2#L30308):**

  ```lm2
  image\gpu\sdl\glGenBuffers(input_n input_buffers)
  ```

  Source: [SDL_opengl_glext.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-847) · [LMX adapter: image.lm2:30295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30295) · [glGenBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f83c21b55219e16).

  **Further reading:** [DevDocs: glGenBuffers](https://devdocs.io/opengl~4/glgenbuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L30314)

  **Call shape [`glGenBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L30314):**

  ```lm2
  image\gpu\sdl\glGenBuffersARB(input_n input_buffers)
  ```

  Source: [SDL_opengl_glext.h:5042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5042) · [LMX adapter: image.lm2:30295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30295) · [glGenBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dac2d27ef04b511).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L5404)

  **Call shape [`glMakeBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L5404):**

  ```lm2
  image\gpu\sdl\glMakeBufferNonResidentNV(input_target)
  ```

  Source: [SDL_opengl_glext.h:11393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11393) · [LMX adapter: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17827773d5770bbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L5244)

  **Call shape [`glMakeBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L5244):**

  ```lm2
  image\gpu\sdl\glMakeBufferResidentNV(input_target input_access)
  ```

  Source: [SDL_opengl_glext.h:11392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11392) · [LMX adapter: image.lm2:5237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5237) · [gl.xml:17419](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17419)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8922f18610d19ab0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeNamedBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8398)

  **Call shape [`glMakeNamedBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8398):**

  ```lm2
  image\gpu\sdl\glMakeNamedBufferNonResidentNV(input_buffer)
  ```

  Source: [SDL_opengl_glext.h:11396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11396) · [LMX adapter: image.lm2:8383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8383) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe47f3f47089a124).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31950)

  **Call shape [`glMakeNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31950):**

  ```lm2
  image\gpu\sdl\glMakeNamedBufferResidentNV(input_buffer input_access)
  ```

  Source: [SDL_opengl_glext.h:11395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11395) · [LMX adapter: image.lm2:31943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31943) · [gl.xml:17446](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17446)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a18e5c6a159a947).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_alloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L58414)

  separate resource allocation and initialization (for async setup)

  **Call shape [`sg_alloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L58414):**

  ```lm2
  image\gpu\sokol\sg_alloc_buffer()
  ```

  **Implementation in header:** [sokol_gfx.h:28915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28915) · [LMX adapter: image.lm2:58408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58408)

  Source: [sokol_gfx.h:6390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6390) · [LMX adapter: image.lm2:58408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58408) · [sokol_gfx.h:6391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6391) · [LMX adapter: image.lm2:58408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58408)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_09738acafa7e4d1a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6391 (sokol: sg_alloc_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6391) · [LMX adapter: image.lm2:58408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58408)

- [`image\gpu\sg_dealloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L59860)

  **Call shape [`sg_dealloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L59860):**

  ```lm2
  image\gpu\sokol\sg_dealloc_buffer(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:28957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28957) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

  Source: [sokol_gfx.h:6397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6397) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6b449d0d4ab9a9de).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6397 (sokol: sg_dealloc_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6397) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

- [`image\gpu\sg_destroy_buffer`](../../docs/core_catalog/bindings/image.lm2#L59865)

  **Call shape [`sg_destroy_buffer`](../../docs/core_catalog/bindings/image.lm2#L59865):**

  ```lm2
  image\gpu\sokol\sg_destroy_buffer(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:29425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29425) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

  Source: [sokol_gfx.h:6303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6303) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9bd7737b5156b35f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6303 (sokol: sg_destroy_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6303) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

- [`image\gpu\sg_fail_buffer`](../../docs/core_catalog/bindings/image.lm2#L59870)

  **Call shape [`sg_fail_buffer`](../../docs/core_catalog/bindings/image.lm2#L59870):**

  ```lm2
  image\gpu\sokol\sg_fail_buffer(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:29215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29215) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

  Source: [sokol_gfx.h:6415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6415) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d956ef303da6b892).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6415 (sokol: sg_fail_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6415) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

- [`image\gpu\sg_init_buffer`](../../docs/core_catalog/bindings/image.lm2#L57737)

  **Call shape [`sg_init_buffer`](../../docs/core_catalog/bindings/image.lm2#L57737):**

  ```lm2
  image\gpu\sokol\sg_init_buffer(input_buf input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29035) · [LMX adapter: image.lm2:57731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57731)

  Source: [sokol_gfx.h:6403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6403) · [LMX adapter: image.lm2:57731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57731)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7d6d9d0b4b33f8b5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6403 (sokol: sg_init_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6403) · [LMX adapter: image.lm2:57731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57731)

- [`image\gpu\sg_make_buffer`](../../docs/core_catalog/bindings/image.lm2#L58947)

  resource creation and destruction

  **Call shape [`sg_make_buffer`](../../docs/core_catalog/bindings/image.lm2#L58947):**

  ```lm2
  image\gpu\sokol\sg_make_buffer(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29335) · [LMX adapter: image.lm2:58941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58941)

  Source: [sokol_gfx.h:6296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6296) · [LMX adapter: image.lm2:58941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58941) · [sokol_gfx.h:6297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6297) · [LMX adapter: image.lm2:58941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58941)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0c6947c205901ea5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6297 (sokol: sg_make_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6297) · [LMX adapter: image.lm2:58941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58941)

- [`image\gpu\sg_uninit_buffer`](../../docs/core_catalog/bindings/image.lm2#L59880)

  **Call shape [`sg_uninit_buffer`](../../docs/core_catalog/bindings/image.lm2#L59880):**

  ```lm2
  image\gpu\sokol\sg_uninit_buffer(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:29131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29131) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

  Source: [sokol_gfx.h:6409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6409) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3242ef4eec8c6ece).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6409 (sokol: sg_uninit_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6409) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

- [`image\gpu\smemtrack_alloc`](../../docs/core_catalog/bindings/image.lm2#L57868)

  **Call shape [`smemtrack_alloc`](../../docs/core_catalog/bindings/image.lm2#L57868):**

  ```lm2
  image\gpu\sokol\smemtrack_alloc(input_size input_user_data)
  ```

  **Implementation in header:** [sokol_memtrack.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-136) · [LMX adapter: image.lm2:57861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57861)

  Source: [sokol_memtrack.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-99) · [LMX adapter: image.lm2:57861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57861) · [sokol_memtrack.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-99) · [LMX adapter: image.lm2:57861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57861)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f062eb4c8d5d54b8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="family-buffers-mapping"></a>
### Memory mapping and write visibility

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `buffer`, `transfer_buffer`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `offset`, `length` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `access` | Read/write and mapping-behavior flags. |
| `cycle` | Permission for SDL to use fresh backing storage if the current storage is still in use by the GPU. |

- [`image\gpu\MapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L46104)

  Maps a transfer buffer into application address space.

  **Result:** the address of the mapped transfer buffer memory, or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_MapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L46104):**

  ```lm2
  image\gpu\sdl\MapGPUTransferBuffer(input_device input_transfer_buffer input_cycle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must unmap the transfer buffer before encoding upload commands. The
  memory is owned by the graphics driver - do NOT call SDL_free() on the
  returned pointer.

  TransferBuffer Data

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2764)

  Source: [SDL_gpu.c:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2762) · [SDL_gpu.h:3865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3865) · [LMX adapter: image.lm2:46092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46092)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80ed6ac73fcca6ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_MapGPUTransferBuffer](https://wiki.libsdl.org/SDL3/SDL_MapGPUTransferBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UnmapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L46087)

  Unmaps a previously mapped transfer buffer.

  **Call shape [`SDL_UnmapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L46087):**

  ```lm2
  image\gpu\sdl\UnmapGPUTransferBuffer(input_device input_transfer_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2782)

  Source: [SDL_gpu.h:3885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3885) · [LMX adapter: image.lm2:46073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46073) · [SDL_gpu.h:3893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3893) · [LMX adapter: image.lm2:46073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46073)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa2d55653ef2a3d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_UnmapGPUTransferBuffer](https://wiki.libsdl.org/SDL3/SDL_UnmapGPUTransferBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapBuffer`](../../docs/core_catalog/bindings/image.lm2#L5258)

  **Call shape [`glMapBuffer`](../../docs/core_catalog/bindings/image.lm2#L5258):**

  ```lm2
  image\gpu\sdl\glMapBuffer(input_target input_access)
  ```

  Source: [SDL_opengl_glext.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-852) · [LMX adapter: image.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5248) · [glMapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bd732a8d901f618).

  **Further reading:** [DevDocs: glMapBuffer](https://devdocs.io/opengl~4/glmapbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L5267)

  **Call shape [`glMapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L5267):**

  ```lm2
  image\gpu\sdl\glMapBufferARB(input_target input_access)
  ```

  Source: [SDL_opengl_glext.h:5047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5047) · [LMX adapter: image.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5248) · [glMapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_051b25fea48ed328).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L5281)

  **Call shape [`glMapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L5281):**

  ```lm2
  image\gpu\sdl\glMapBufferOES(input_target input_access)
  ```

  Source: [SDL_opengles2_gl2ext.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-427) · [LMX adapter: image.lm2:5271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5271) · [glMapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fedefc6d5a340c9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapBufferRange`](../../docs/core_catalog/bindings/image.lm2#L21582)

  **Call shape [`glMapBufferRange`](../../docs/core_catalog/bindings/image.lm2#L21582):**

  ```lm2
  image\gpu\sdl\glMapBufferRange(input_target input_offset input_length input_access)
  ```

  Source: [SDL_opengl_glext.h:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1580) · [LMX adapter: image.lm2:21569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21569) · [glMapBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79923a5ab2f8fd8d).

  **Further reading:** [DevDocs: glMapBufferRange](https://devdocs.io/opengl~4/glmapbufferrange.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L21599)

  **Call shape [`glMapBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L21599):**

  ```lm2
  image\gpu\sdl\glMapBufferRangeEXT(input_target input_offset input_length input_access)
  ```

  Source: [SDL_opengles2_gl2ext.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1531) · [LMX adapter: image.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21586) · [glMapBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c81b22cf7879f218).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L31963)

  **Call shape [`glMapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L31963):**

  ```lm2
  image\gpu\sdl\glMapNamedBuffer(input_buffer input_access)
  ```

  Source: [SDL_opengl_glext.h:3031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3031) · [LMX adapter: image.lm2:31954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31954) · [glMapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_866cdbb133286881).

  **Further reading:** [DevDocs: glMapNamedBuffer](https://devdocs.io/opengl~4/glmapbuffer.xhtml#glMapNamedBuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31969)

  **Call shape [`glMapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31969):**

  ```lm2
  image\gpu\sdl\glMapNamedBufferEXT(input_buffer input_access)
  ```

  Source: [SDL_opengl_glext.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7459) · [LMX adapter: image.lm2:31954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31954) · [gl.xml:17635](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17635)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84c8ac1de33ff440).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L40331)

  **Call shape [`glMapNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L40331):**

  ```lm2
  image\gpu\sdl\glMapNamedBufferRange(input_buffer input_offset input_length input_access)
  ```

  Source: [SDL_opengl_glext.h:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3032) · [LMX adapter: image.lm2:40319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40319) · [glMapBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e340f5e3d925bd3f).

  **Further reading:** [DevDocs: glMapNamedBufferRange](https://devdocs.io/opengl~4/glmapbufferrange.xhtml#glMapNamedBufferRange) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L40339)

  **Call shape [`glMapNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L40339):**

  ```lm2
  image\gpu\sdl\glMapNamedBufferRangeEXT(input_buffer input_offset input_length input_access)
  ```

  Source: [SDL_opengl_glext.h:7571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7571) · [LMX adapter: image.lm2:40319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40319) · [gl.xml:17647](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17647)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8560dd68f8abb96e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8412)

  **Call shape [`glMapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8412):**

  ```lm2
  image\gpu\sdl\glMapObjectBufferATI(input_buffer)
  ```

  Source: [SDL_opengl_glext.h:6526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6526) · [LMX adapter: image.lm2:8407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8407) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5afcda43dc99678).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUnmapBuffer`](../../docs/core_catalog/bindings/image.lm2#L5337)

  **Call shape [`glUnmapBuffer`](../../docs/core_catalog/bindings/image.lm2#L5337):**

  ```lm2
  image\gpu\sdl\glUnmapBuffer(input_target)
  ```

  <a id="worked-capi_81367d1708aa3aee"></a>
  **LMX example · `glUnmapBuffer`**

  Collect the inputs of `glUnmapBuffer` in one method description.

  ```lm2
  ReadGlUnmapBuffer:
      image\gpu\sdl\GLenum: target
      return: image\gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image\gpu\sdl\glUnmapBuffer(target)
  ```

  Calling `run` yields a `GLAPI_GLboolean_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-853) · [LMX adapter: image.lm2:5326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5326) · [glUnmapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUnmapBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81367d1708aa3aee).

  **Further reading:** [DevDocs: glUnmapBuffer](https://devdocs.io/opengl~4/glunmapbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUnmapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L5343)

  **Call shape [`glUnmapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L5343):**

  ```lm2
  image\gpu\sdl\glUnmapBufferARB(input_target)
  ```

  Source: [SDL_opengl_glext.h:5048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5048) · [LMX adapter: image.lm2:5326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5326) · [glUnmapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUnmapBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51a21921a34b5501).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUnmapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L5438)

  **Call shape [`glUnmapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L5438):**

  ```lm2
  image\gpu\sdl\glUnmapBufferOES(input_target)
  ```

  Source: [SDL_opengles2_gl2ext.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-428) · [LMX adapter: image.lm2:5432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5432) · [glUnmapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUnmapBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b54b683b01700182).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUnmapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L8374)

  **Call shape [`glUnmapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L8374):**

  ```lm2
  image\gpu\sdl\glUnmapNamedBuffer(input_buffer)
  ```

  Source: [SDL_opengl_glext.h:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3033) · [LMX adapter: image.lm2:8349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8349) · [glUnmapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUnmapBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d481ea84a5375a08).

  **Further reading:** [DevDocs: glUnmapNamedBuffer](https://devdocs.io/opengl~4/glunmapbuffer.xhtml#glUnmapNamedBuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUnmapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8379)

  **Call shape [`glUnmapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8379):**

  ```lm2
  image\gpu\sdl\glUnmapNamedBufferEXT(input_buffer)
  ```

  Source: [SDL_opengl_glext.h:7460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7460) · [LMX adapter: image.lm2:8349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8349) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37ae7820f4a8b2a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUnmapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8403)

  **Call shape [`glUnmapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8403):**

  ```lm2
  image\gpu\sdl\glUnmapObjectBufferATI(input_buffer)
  ```

  Source: [SDL_opengl_glext.h:6527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6527) · [LMX adapter: image.lm2:8383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8383) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d564c4528c65dc86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-buffers-transfer"></a>
### Uploading, copying and reading data

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `offset`, `length`, `size`, `readOffset`, `writeOffset` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `data`, `pointer`, `value` | Input upload bytes, output readback storage or fill value. |
| `copy_pass`, `source`, `destination`, `readBuffer`, `writeBuffer`, `readTarget`, `writeTarget` | Copy pass and source/destination region descriptions, or two OpenGL buffers. |
| `desc`, `usage`, `format`, `internalformat`, `type` | Update description, expected memory usage and element format for buffer clearing. |
| `drawbuffer`, `depth`, `stencil`, `mask`, `preserve` | Clear destination, depth/stencil values and masks of cleared/preserved components. |
| `cycle`, `gpuMask`, `readGpu`, `writeGpuMask` | Permission to cycle busy SDL storage, or source GPU and destination GPU mask. |

- [`image\gpu\CopyGPUBufferToBuffer`](../../docs/core_catalog/bindings/image.lm2#L45793)

  Performs a buffer-to-buffer copy.

  **Call shape [`SDL_CopyGPUBufferToBuffer`](../../docs/core_catalog/bindings/image.lm2#L45793):**

  ```lm2
  image\gpu\sdl\CopyGPUBufferToBuffer(input_copy_pass input_source input_destination input_size input_cycle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This copy occurs on the GPU timeline. You may assume the copy has finished
  in subsequent commands.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2954)

  Source: [SDL_gpu.h:3989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3989) · [LMX adapter: image.lm2:45780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45780) · [SDL_gpu.h:4004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4004) · [LMX adapter: image.lm2:45780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_692e1bf4183d0aef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CopyGPUBufferToBuffer](https://wiki.libsdl.org/SDL3/SDL_CopyGPUBufferToBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DownloadFromGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L45807)

  Copies data from a buffer to a transfer buffer on the GPU timeline.

  **Call shape [`SDL_DownloadFromGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L45807):**

  ```lm2
  image\gpu\sdl\DownloadFromGPUBuffer(input_copy_pass input_source input_destination)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This data is not guaranteed to be copied until the command buffer fence is
  signaled.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3030)

  Source: [SDL_gpu.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4029) · [LMX adapter: image.lm2:45798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45798) · [SDL_gpu.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4041) · [LMX adapter: image.lm2:45798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45798)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82568af5b8b5044e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_DownloadFromGPUBuffer](https://wiki.libsdl.org/SDL3/SDL_DownloadFromGPUBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UploadToGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L45877)

  Uploads data from a transfer buffer to a buffer.

  **Call shape [`SDL_UploadToGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L45877):**

  ```lm2
  image\gpu\sdl\UploadToGPUBuffer(input_copy_pass input_source input_destination input_cycle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The upload occurs on the GPU timeline. You may assume that the upload has
  finished in subsequent commands.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2865)

  Source: [SDL_gpu.h:3939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3939) · [LMX adapter: image.lm2:45866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45866) · [SDL_gpu.h:3953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3953) · [LMX adapter: image.lm2:45866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45866)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0caa4e3b8fbb68cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_UploadToGPUBuffer](https://wiki.libsdl.org/SDL3/SDL_UploadToGPUBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferData`](../../docs/core_catalog/bindings/image.lm2#L23394)

  **Call shape [`glBufferData`](../../docs/core_catalog/bindings/image.lm2#L23394):**

  ```lm2
  image\gpu\sdl\glBufferData(input_target input_size input_data input_usage)
  ```

  Source: [SDL_opengl_glext.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-849) · [LMX adapter: image.lm2:23379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23379) · [glBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f74f8594e7c0757).

  **Further reading:** [DevDocs: glBufferData](https://devdocs.io/opengl~4/glbufferdata.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferDataARB`](../../docs/core_catalog/bindings/image.lm2#L23319)

  **Call shape [`glBufferDataARB`](../../docs/core_catalog/bindings/image.lm2#L23319):**

  ```lm2
  image\gpu\sdl\glBufferDataARB(input_target input_size input_data input_usage)
  ```

  Source: [SDL_opengl_glext.h:5044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5044) · [LMX adapter: image.lm2:23305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23305) · [glBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2317734e7ab310e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L21671)

  **Call shape [`glBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L21671):**

  ```lm2
  image\gpu\sdl\glBufferSubData(input_target input_offset input_size input_data)
  ```

  Source: [SDL_opengl_glext.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-850) · [LMX adapter: image.lm2:21658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21658) · [glBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e15c070c16c72699).

  **Further reading:** [DevDocs: glBufferSubData](https://devdocs.io/opengl~4/glbuffersubdata.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L21490)

  **Call shape [`glBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L21490):**

  ```lm2
  image\gpu\sdl\glBufferSubDataARB(input_target input_offset input_size input_data)
  ```

  Source: [SDL_opengl_glext.h:5045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5045) · [LMX adapter: image.lm2:21478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21478) · [glBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db53cb9411dfd9a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearBufferData`](../../docs/core_catalog/bindings/image.lm2#L13501)

  **Call shape [`glClearBufferData`](../../docs/core_catalog/bindings/image.lm2#L13501):**

  ```lm2
  image\gpu\sdl\glClearBufferData(input_target input_internalformat input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2769) · [LMX adapter: image.lm2:13486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13486) · [glClearBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBufferData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91f284104b4d8c25).

  **Further reading:** [DevDocs: glClearBufferData](https://devdocs.io/opengl~4/glclearbufferdata.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L15686)

  **Call shape [`glClearBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L15686):**

  ```lm2
  image\gpu\sdl\glClearBufferSubData(input_target input_internalformat input_offset input_size input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:2770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2770) · [LMX adapter: image.lm2:15666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15666) · [glClearBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cfe358bbd6e206b).

  **Further reading:** [DevDocs: glClearBufferSubData](https://devdocs.io/opengl~4/glclearbuffersubdata.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearBufferfi`](../../docs/core_catalog/bindings/image.lm2#L19951)

  **Call shape [`glClearBufferfi`](../../docs/core_catalog/bindings/image.lm2#L19951):**

  ```lm2
  image\gpu\sdl\glClearBufferfi(input_buffer input_drawbuffer input_depth input_stencil)
  ```

  Source: [SDL_opengl_glext.h:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1558) · [LMX adapter: image.lm2:19940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19940) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90decbff6b338cc3).

  **Further reading:** [DevDocs: glClearBufferfi](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearBufferfi) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearBufferfv`](../../docs/core_catalog/bindings/image.lm2#L21445)

  **Call shape [`glClearBufferfv`](../../docs/core_catalog/bindings/image.lm2#L21445):**

  ```lm2
  image\gpu\sdl\glClearBufferfv(input_buffer input_drawbuffer input_value)
  ```

  Source: [SDL_opengl_glext.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1557) · [LMX adapter: image.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21436) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_253d9869fd77013d).

  **Further reading:** [DevDocs: glClearBufferfv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearBufferfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearBufferiv`](../../docs/core_catalog/bindings/image.lm2#L21459)

  **Call shape [`glClearBufferiv`](../../docs/core_catalog/bindings/image.lm2#L21459):**

  ```lm2
  image\gpu\sdl\glClearBufferiv(input_buffer input_drawbuffer input_value)
  ```

  Source: [SDL_opengl_glext.h:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1555) · [LMX adapter: image.lm2:21450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21450) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea194af113bfaa7f).

  **Further reading:** [DevDocs: glClearBufferiv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearBufferiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearBufferuiv`](../../docs/core_catalog/bindings/image.lm2#L21473)

  **Call shape [`glClearBufferuiv`](../../docs/core_catalog/bindings/image.lm2#L21473):**

  ```lm2
  image\gpu\sdl\glClearBufferuiv(input_buffer input_drawbuffer input_value)
  ```

  Source: [SDL_opengl_glext.h:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1556) · [LMX adapter: image.lm2:21464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21464) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f648def852e0a5d1).

  **Further reading:** [DevDocs: glClearBufferuiv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearBufferuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L32557)

  **Call shape [`glClearNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L32557):**

  ```lm2
  image\gpu\sdl\glClearNamedBufferData(input_buffer input_internalformat input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:3029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3029) · [LMX adapter: image.lm2:32543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32543) · [glClearBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBufferData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c9a4513bf588ab0).

  **Further reading:** [DevDocs: glClearNamedBufferData](https://devdocs.io/opengl~4/glclearbufferdata.xhtml#glClearNamedBufferData) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L32566)

  **Call shape [`glClearNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L32566):**

  ```lm2
  image\gpu\sdl\glClearNamedBufferDataEXT(input_buffer input_internalformat input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:7574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7574) · [LMX adapter: image.lm2:32543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32543) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5676be4bfaa478c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L33925)

  **Call shape [`glClearNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L33925):**

  ```lm2
  image\gpu\sdl\glClearNamedBufferSubData(input_buffer input_internalformat input_offset input_size input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3030) · [LMX adapter: image.lm2:33906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33906) · [glClearBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76d93ee571d7d437).

  **Further reading:** [DevDocs: glClearNamedBufferSubData](https://devdocs.io/opengl~4/glclearbuffersubdata.xhtml#glClearNamedBufferSubData) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L34231)

  **Call shape [`glClearNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L34231):**

  ```lm2
  image\gpu\sdl\glClearNamedBufferSubDataEXT(input_buffer input_internalformat input_offset input_size input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:7575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7575) · [LMX adapter: image.lm2:34214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34214) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2165ad84eaea964d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L15640)

  **Call shape [`glCopyBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L15640):**

  ```lm2
  image\gpu\sdl\glCopyBufferSubData(input_readTarget input_writeTarget input_readOffset input_writeOffset input_size)
  ```

  Source: [SDL_opengl_glext.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1669) · [LMX adapter: image.lm2:15623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15623) · [glCopyBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3907b19e8179781).

  **Further reading:** [DevDocs: glCopyBufferSubData](https://devdocs.io/opengl~4/glcopybuffersubdata.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L15661)

  **Call shape [`glCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L15661):**

  ```lm2
  image\gpu\sdl\glCopyBufferSubDataNV(input_readTarget input_writeTarget input_readOffset input_writeOffset input_size)
  ```

  Source: [SDL_opengles2_gl2ext.h:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2729) · [LMX adapter: image.lm2:15644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15644) · [glCopyBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a3d97bc458d491e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L43202)

  **Call shape [`glCopyNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L43202):**

  ```lm2
  image\gpu\sdl\glCopyNamedBufferSubData(input_readBuffer input_writeBuffer input_readOffset input_writeOffset input_size)
  ```

  Source: [SDL_opengl_glext.h:3028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3028) · [LMX adapter: image.lm2:43186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43186) · [glCopyBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f66dcbac21cf5af).

  **Further reading:** [DevDocs: glCopyNamedBufferSubData](https://devdocs.io/opengl~4/glcopybuffersubdata.xhtml#glCopyNamedBufferSubData) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L21689)

  **Call shape [`glGetBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L21689):**

  ```lm2
  image\gpu\sdl\glGetBufferSubData(input_target input_offset input_size input_data)
  ```

  Source: [SDL_opengl_glext.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-851) · [LMX adapter: image.lm2:21676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21676) · [glGetBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5085c5e49c6a3cae).

  **Further reading:** [DevDocs: glGetBufferSubData](https://devdocs.io/opengl~4/glgetbuffersubdata.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L21507)

  **Call shape [`glGetBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L21507):**

  ```lm2
  image\gpu\sdl\glGetBufferSubDataARB(input_target input_offset input_size input_data)
  ```

  Source: [SDL_opengl_glext.h:5046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5046) · [LMX adapter: image.lm2:21495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21495) · [glGetBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d210299b166ccc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L40444)

  **Call shape [`glGetNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L40444):**

  ```lm2
  image\gpu\sdl\glGetNamedBufferSubData(input_buffer input_offset input_size input_data)
  ```

  Source: [SDL_opengl_glext.h:3038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3038) · [LMX adapter: image.lm2:40432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40432) · [glGetBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7fc22438e668962c).

  **Further reading:** [DevDocs: glGetNamedBufferSubData](https://devdocs.io/opengl~4/glgetbuffersubdata.xhtml#glGetNamedBufferSubData) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L40452)

  **Call shape [`glGetNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L40452):**

  ```lm2
  image\gpu\sdl\glGetNamedBufferSubDataEXT(input_buffer input_offset input_size input_data)
  ```

  Source: [SDL_opengl_glext.h:7463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7463) · [LMX adapter: image.lm2:40432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40432) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd69fbba12534719).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateBufferData`](../../docs/core_catalog/bindings/image.lm2#L8393)

  **Call shape [`glInvalidateBufferData`](../../docs/core_catalog/bindings/image.lm2#L8393):**

  ```lm2
  image\gpu\sdl\glInvalidateBufferData(input_buffer)
  ```

  <a id="worked-capi_10695ceda5970bbf"></a>
  **LMX example · `glInvalidateBufferData`**

  Count calls to `glInvalidateBufferData` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glInvalidateBufferData(buffer)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2780) · [LMX adapter: image.lm2:8383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8383) · [glInvalidateBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateBufferData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10695ceda5970bbf).

  **Further reading:** [DevDocs: glInvalidateBufferData](https://devdocs.io/opengl~4/glinvalidatebufferdata.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L40314)

  **Call shape [`glInvalidateBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L40314):**

  ```lm2
  image\gpu\sdl\glInvalidateBufferSubData(input_buffer input_offset input_length)
  ```

  Source: [SDL_opengl_glext.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2779) · [LMX adapter: image.lm2:40291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40291) · [glInvalidateBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_591c453eae93e322).

  **Further reading:** [DevDocs: glInvalidateBufferSubData](https://devdocs.io/opengl~4/glinvalidatebuffersubdata.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLGPUNamedBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L12650)

  **Call shape [`glLGPUNamedBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L12650):**

  ```lm2
  image\gpu\sdl\glLGPUNamedBufferSubDataNVX(input_gpuMask input_buffer input_offset input_size input_data)
  ```

  Source: [SDL_opengl_glext.h:9830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9830) · [LMX adapter: image.lm2:12637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12637) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afe623c07eb405b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L12659)

  **Call shape [`glMulticastBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L12659):**

  ```lm2
  image\gpu\sdl\glMulticastBufferSubDataNV(input_gpuMask input_buffer input_offset input_size input_data)
  ```

  Source: [SDL_opengl_glext.h:10448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10448) · [LMX adapter: image.lm2:12637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12637) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_390f5eea369c2daf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L31575)

  **Call shape [`glMulticastCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L31575):**

  ```lm2
  image\gpu\sdl\glMulticastCopyBufferSubDataNV(input_readGpu input_writeGpuMask input_readBuffer input_writeBuffer input_readOffset input_writeOffset input_size)
  ```

  Source: [SDL_opengl_glext.h:10449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10449) · [LMX adapter: image.lm2:31558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31558) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad89aab5f967cc66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L42000)

  **Call shape [`glNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L42000):**

  ```lm2
  image\gpu\sdl\glNamedBufferData(input_buffer input_size input_data input_usage)
  ```

  Source: [SDL_opengl_glext.h:3026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3026) · [LMX adapter: image.lm2:41986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41986) · [glBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b7a18e929145aa9).

  **Further reading:** [DevDocs: glNamedBufferData](https://devdocs.io/opengl~4/glbufferdata.xhtml#glNamedBufferData) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L42008)

  **Call shape [`glNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L42008):**

  ```lm2
  image\gpu\sdl\glNamedBufferDataEXT(input_buffer input_size input_data input_usage)
  ```

  Source: [SDL_opengl_glext.h:7457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7457) · [LMX adapter: image.lm2:41986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41986) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4601663eb41a3839).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L40418)

  **Call shape [`glNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L40418):**

  ```lm2
  image\gpu\sdl\glNamedBufferSubData(input_buffer input_offset input_size input_data)
  ```

  Source: [SDL_opengl_glext.h:3027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3027) · [LMX adapter: image.lm2:40406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40406) · [glBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1fd1d16fc0016fc1).

  **Further reading:** [DevDocs: glNamedBufferSubData](https://devdocs.io/opengl~4/glbuffersubdata.xhtml#glNamedBufferSubData) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L40427)

  **Call shape [`glNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L40427):**

  ```lm2
  image\gpu\sdl\glNamedBufferSubDataEXT(input_buffer input_offset input_size input_data)
  ```

  Source: [SDL_opengl_glext.h:7458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7458) · [LMX adapter: image.lm2:40406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40406) · [glBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferSubData.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b2e141feff18d01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedCopyBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L43211)

  **Call shape [`glNamedCopyBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L43211):**

  ```lm2
  image\gpu\sdl\glNamedCopyBufferSubDataEXT(input_readBuffer input_writeBuffer input_readOffset input_writeOffset input_size)
  ```

  Source: [SDL_opengl_glext.h:7546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7546) · [LMX adapter: image.lm2:43186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43186) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a19c1b060315806).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUpdateObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L43261)

  **Call shape [`glUpdateObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L43261):**

  ```lm2
  image\gpu\sdl\glUpdateObjectBufferATI(input_buffer input_offset input_size input_pointer input_preserve)
  ```

  Source: [SDL_opengl_glext.h:6636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6636) · [LMX adapter: image.lm2:43248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43248) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7390f686c32ecfdc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUploadGpuMaskNVX`](../../docs/core_catalog/bindings/image.lm2#L3690)

  **Call shape [`glUploadGpuMaskNVX`](../../docs/core_catalog/bindings/image.lm2#L3690):**

  ```lm2
  image\gpu\sdl\glUploadGpuMaskNVX(input_mask)
  ```

  Source: [SDL_opengl_glext.h:9813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9813) · [LMX adapter: image.lm2:3660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3660) · [gl.xml:26657](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26657)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_233ec741161c253f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_copy_buffer_to_buffer`](../../docs/core_catalog/bindings/image.lm2#L58967)

  **Call shape [`sg_copy_buffer_to_buffer`](../../docs/core_catalog/bindings/image.lm2#L58967):**

  ```lm2
  image\gpu\sokol\sg_copy_buffer_to_buffer(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:30002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30002) · [LMX adapter: image.lm2:58962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58962)

  Source: [sokol_gfx.h:6334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6334) · [LMX adapter: image.lm2:58962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58962)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d8914ac9086374e8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6334 (sokol: sg_copy_buffer_to_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6334) · [LMX adapter: image.lm2:58962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58962)

<a id="family-buffers-binding"></a>
### Buffer bindings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `buffers`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `offset`, `offsets`, `size`, `sizes` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `compute_pass`, `render_pass`, `vaobj` | Compute/render pass or vertex array whose bindings are changed. |
| `binding`, `bindingindex`, `bindings`, `index`, `first`, `first_slot`, `count`, `num_bindings` | Binding index, first slot and consecutive binding count. bindings contains the binding descriptions. |
| `storage_buffers` | Storage-buffer array to bind. |
| `stride`, `strides`, `index_element_size` | Vertex-record stride in bytes; index_element_size selects index width for indexed drawing. |

- [`image\gpu\BindGPUComputeStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L45717)

  Binds storage buffers as readonly for use on the compute pipeline.

  **Call shape [`SDL_BindGPUComputeStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L45717):**

  ```lm2
  image\gpu\sdl\BindGPUComputeStorageBuffers(input_compute_pass input_first_slot input_storage_buffers input_num_bindings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These buffers must have been created with
  SDL_GPU_BUFFERUSAGE_COMPUTE_STORAGE_READ.

  Be sure your shader is set up according to the requirements documented in
  SDL_CreateGPUComputePipeline().

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUComputePipeline

  </details>

  **C implementation:** [SDL_gpu.c:2653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2653)

  Source: [SDL_gpu.h:3777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3777) · [LMX adapter: image.lm2:45706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45706) · [SDL_gpu.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3795) · [LMX adapter: image.lm2:45706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45706)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a415fb31dbba7f01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BindGPUComputeStorageBuffers](https://wiki.libsdl.org/SDL3/SDL_BindGPUComputeStorageBuffers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUFragmentStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L46380)

  Binds storage buffers for use on the fragment shader.

  **Call shape [`SDL_BindGPUFragmentStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L46380):**

  ```lm2
  image\gpu\sdl\BindGPUFragmentStorageBuffers(input_render_pass input_first_slot input_storage_buffers input_num_bindings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These buffers must have been created with
  SDL_GPU_BUFFERUSAGE_GRAPHICS_STORAGE_READ.

  Be sure your shader is set up according to the requirements documented in
  SDL_CreateGPUShader().

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **C implementation:** [SDL_gpu.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2289)

  Source: [SDL_gpu.h:3523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3523) · [LMX adapter: image.lm2:46369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46369) · [SDL_gpu.h:3541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3541) · [LMX adapter: image.lm2:46369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e9009618ccdc9b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BindGPUFragmentStorageBuffers](https://wiki.libsdl.org/SDL3/SDL_BindGPUFragmentStorageBuffers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUIndexBuffer`](../../docs/core_catalog/bindings/image.lm2#L46519)

  Binds an index buffer on a command buffer for use with subsequent draw calls.

  **Call shape [`SDL_BindGPUIndexBuffer`](../../docs/core_catalog/bindings/image.lm2#L46519):**

  ```lm2
  image\gpu\sdl\BindGPUIndexBuffer(input_render_pass input_binding input_index_element_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2060)

  Source: [SDL_gpu.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3373) · [LMX adapter: image.lm2:46510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46510) · [SDL_gpu.h:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3384) · [LMX adapter: image.lm2:46510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69a60db64f81fcd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BindGPUIndexBuffer](https://wiki.libsdl.org/SDL3/SDL_BindGPUIndexBuffer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L46431)

  Binds vertex buffers on a command buffer for use with subsequent draw calls.

  **Call shape [`SDL_BindGPUVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L46431):**

  ```lm2
  image\gpu\sdl\BindGPUVertexBuffers(input_render_pass input_first_slot input_bindings input_num_bindings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2030)

  Source: [SDL_gpu.h:3355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3355) · [LMX adapter: image.lm2:46419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46419) · [SDL_gpu.h:3367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3367) · [LMX adapter: image.lm2:46419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46419)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad303fe6e29a667d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BindGPUVertexBuffers](https://wiki.libsdl.org/SDL3/SDL_BindGPUVertexBuffers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUVertexStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L46389)

  Binds storage buffers for use on the vertex shader.

  **Call shape [`SDL_BindGPUVertexStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L46389):**

  ```lm2
  image\gpu\sdl\BindGPUVertexStorageBuffers(input_render_pass input_first_slot input_storage_buffers input_num_bindings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These buffers must have been created with
  SDL_GPU_BUFFERUSAGE_GRAPHICS_STORAGE_READ.

  Be sure your shader is set up according to the requirements documented in
  SDL_CreateGPUShader().

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **C implementation:** [SDL_gpu.c:2170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2170)

  Source: [SDL_gpu.h:3444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3444) · [LMX adapter: image.lm2:46369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46369) · [SDL_gpu.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3462) · [LMX adapter: image.lm2:46369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c17fbe15241a012).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BindGPUVertexStorageBuffers](https://wiki.libsdl.org/SDL3/SDL_BindGPUVertexStorageBuffers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBuffer`](../../docs/core_catalog/bindings/image.lm2#L23528)

  **Call shape [`glBindBuffer`](../../docs/core_catalog/bindings/image.lm2#L23528):**

  ```lm2
  image\gpu\sdl\glBindBuffer(input_target input_buffer)
  ```

  <a id="worked-capi_ddaf448ccc0c107a"></a>
  **LMX example · `glBindBuffer`**

  Call `glBindBuffer` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glBindBuffer(target buffer)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl_glext.h:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-845) · [LMX adapter: image.lm2:23520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23520) · [glBindBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddaf448ccc0c107a).

  **Further reading:** [DevDocs: glBindBuffer](https://devdocs.io/opengl~4/glbindbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBufferARB`](../../docs/core_catalog/bindings/image.lm2#L23535)

  **Call shape [`glBindBufferARB`](../../docs/core_catalog/bindings/image.lm2#L23535):**

  ```lm2
  image\gpu\sdl\glBindBufferARB(input_target input_buffer)
  ```

  Source: [SDL_opengl_glext.h:5040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5040) · [LMX adapter: image.lm2:23520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23520) · [glBindBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3cc5f8141b2277f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBufferBase`](../../docs/core_catalog/bindings/image.lm2#L24574)

  **Call shape [`glBindBufferBase`](../../docs/core_catalog/bindings/image.lm2#L24574):**

  ```lm2
  image\gpu\sdl\glBindBufferBase(input_target input_index input_buffer)
  ```

  Source: [SDL_opengl_glext.h:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1511) · [LMX adapter: image.lm2:24564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24564) · [glBindBufferBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferBase.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c67f01f31b05aaca).

  **Further reading:** [DevDocs: glBindBufferBase](https://devdocs.io/opengl~4/glbindbufferbase.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBufferBaseEXT`](../../docs/core_catalog/bindings/image.lm2#L24582)

  **Call shape [`glBindBufferBaseEXT`](../../docs/core_catalog/bindings/image.lm2#L24582):**

  ```lm2
  image\gpu\sdl\glBindBufferBaseEXT(input_target input_index input_buffer)
  ```

  Source: [SDL_opengl_glext.h:9026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9026) · [LMX adapter: image.lm2:24564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24564) · [glBindBufferBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferBase.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49e01d0591f93cb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBufferBaseNV`](../../docs/core_catalog/bindings/image.lm2#L24590)

  **Call shape [`glBindBufferBaseNV`](../../docs/core_catalog/bindings/image.lm2#L24590):**

  ```lm2
  image\gpu\sdl\glBindBufferBaseNV(input_target input_index input_buffer)
  ```

  Source: [SDL_opengl_glext.h:11733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11733) · [LMX adapter: image.lm2:24564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24564) · [glBindBufferBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferBase.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bcf05fc75ffe1877).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBufferOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L24674)

  **Call shape [`glBindBufferOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L24674):**

  ```lm2
  image\gpu\sdl\glBindBufferOffsetEXT(input_target input_index input_buffer input_offset)
  ```

  Source: [SDL_opengl_glext.h:9025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9025) · [LMX adapter: image.lm2:24663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24663) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a1060788f0972c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBufferOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L24682)

  **Call shape [`glBindBufferOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L24682):**

  ```lm2
  image\gpu\sdl\glBindBufferOffsetNV(input_target input_index input_buffer input_offset)
  ```

  Source: [SDL_opengl_glext.h:11732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11732) · [LMX adapter: image.lm2:24663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24663) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fbfccaae41c008d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBufferRange`](../../docs/core_catalog/bindings/image.lm2#L24702)

  **Call shape [`glBindBufferRange`](../../docs/core_catalog/bindings/image.lm2#L24702):**

  ```lm2
  image\gpu\sdl\glBindBufferRange(input_target input_index input_buffer input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1510) · [LMX adapter: image.lm2:24687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24687) · [glBindBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a154775c17e71c5d).

  **Further reading:** [DevDocs: glBindBufferRange](https://devdocs.io/opengl~4/glbindbufferrange.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L24713)

  **Call shape [`glBindBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L24713):**

  ```lm2
  image\gpu\sdl\glBindBufferRangeEXT(input_target input_index input_buffer input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:9024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9024) · [LMX adapter: image.lm2:24687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24687) · [glBindBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8d15d68077a92bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBuffersBase`](../../docs/core_catalog/bindings/image.lm2#L24487)

  **Call shape [`glBindBuffersBase`](../../docs/core_catalog/bindings/image.lm2#L24487):**

  ```lm2
  image\gpu\sdl\glBindBuffersBase(input_target input_first input_count input_buffers)
  ```

  Source: [SDL_opengl_glext.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2849) · [LMX adapter: image.lm2:24474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24474) · [glBindBuffersBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBuffersBase.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ffe7af7d94b56abf).

  **Further reading:** [DevDocs: glBindBuffersBase](https://devdocs.io/opengl~4/glbindbuffersbase.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindBuffersRange`](../../docs/core_catalog/bindings/image.lm2#L24530)

  **Call shape [`glBindBuffersRange`](../../docs/core_catalog/bindings/image.lm2#L24530):**

  ```lm2
  image\gpu\sdl\glBindBuffersRange(input_target input_first input_count input_buffers input_offsets input_sizes)
  ```

  Source: [SDL_opengl_glext.h:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2850) · [LMX adapter: image.lm2:24515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24515) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f7ecb04a885c489).

  **Further reading:** [DevDocs: glBindBuffersRange](https://devdocs.io/opengl~4/glbindbuffersrange.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L43227)

  **Call shape [`glBindVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L43227):**

  ```lm2
  image\gpu\sdl\glBindVertexBuffer(input_bindingindex input_buffer input_offset input_stride)
  ```

  Source: [SDL_opengl_glext.h:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2796) · [LMX adapter: image.lm2:43216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43216) · [glBindVertexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_540ebc6faecd7b93).

  **Further reading:** [DevDocs: glBindVertexBuffer](https://devdocs.io/opengl~4/glbindvertexbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L41904)

  **Call shape [`glBindVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L41904):**

  ```lm2
  image\gpu\sdl\glBindVertexBuffers(input_first input_count input_buffers input_offsets input_strides)
  ```

  Source: [SDL_opengl_glext.h:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2854) · [LMX adapter: image.lm2:41891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41891) · [glBindVertexBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cfcb1aebec44a4b1).

  **Further reading:** [DevDocs: glBindVertexBuffers](https://devdocs.io/opengl~4/glbindvertexbuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayBindVertexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L43688)

  **Call shape [`glVertexArrayBindVertexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L43688):**

  ```lm2
  image\gpu\sdl\glVertexArrayBindVertexBufferEXT(input_vaobj input_bindingindex input_buffer input_offset input_stride)
  ```

  Source: [SDL_opengl_glext.h:7601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7601) · [LMX adapter: image.lm2:43675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43675) · [gl.xml:27088](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dad9ba31cc4c1a3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-buffers-query"></a>
### Buffer parameters and state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `buffers`, `memoryObject`, `memory`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `pname`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `program`, `bufferIndex`, `first`, `count`, `maxBuffers`, `numBuffers` | Program/binding index or query range. maxBuffers bounds the output array; numBuffers receives the buffer count. |

- [`image\gpu\glExtGetBufferPointervQCOM`](../../docs/core_catalog/bindings/image.lm2#L27389)

  **Call shape [`glExtGetBufferPointervQCOM`](../../docs/core_catalog/bindings/image.lm2#L27389):**

  ```lm2
  image\gpu\sdl\glExtGetBufferPointervQCOM(input_target input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:3865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3865) · [LMX adapter: image.lm2:27382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27382)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c79a8b75c0bdd1d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetBuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45466)

  **Call shape [`glExtGetBuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45466):**

  ```lm2
  image\gpu\sdl\glExtGetBuffersQCOM(input_buffers input_maxBuffers input_numBuffers)
  ```

  Source: [SDL_opengles2_gl2ext.h:3859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3859) · [LMX adapter: image.lm2:45457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45457) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83f842c2a21bf5da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveAtomicCounterBufferiv`](../../docs/core_catalog/bindings/image.lm2#L42600)

  **Call shape [`glGetActiveAtomicCounterBufferiv`](../../docs/core_catalog/bindings/image.lm2#L42600):**

  ```lm2
  image\gpu\sdl\glGetActiveAtomicCounterBufferiv(input_program input_bufferIndex input_pname input_params)
  ```

  <a id="worked-capi_69ab219cf0b05cf3"></a>
  **LMX example · `glGetActiveAtomicCounterBufferiv`**

  Count calls to `glGetActiveAtomicCounterBufferiv` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glGetActiveAtomicCounterBufferiv(program bufferIndex pname params)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2452) · [LMX adapter: image.lm2:42589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42589) · [glGetActiveAtomicCounterBufferiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveAtomicCounterBufferiv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69ab219cf0b05cf3).

  **Further reading:** [DevDocs: glGetActiveAtomicCounterBufferiv](https://devdocs.io/opengl~4/glgetactiveatomiccounterbufferiv.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L17669)

  **Call shape [`glGetBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L17669):**

  ```lm2
  image\gpu\sdl\glGetBufferParameteri64v(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1782) · [LMX adapter: image.lm2:17659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17659) · [glGetBufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d2ee86d85fb7847).

  **Further reading:** [DevDocs: glGetBufferParameteri64v](https://devdocs.io/opengl~4/glgetbufferparameter.xhtml#glGetBufferParameteri64v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17342)

  **Call shape [`glGetBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17342):**

  ```lm2
  image\gpu\sdl\glGetBufferParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-854) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332) · [glGetBufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca110b8f409163a2).

  **Further reading:** [DevDocs: glGetBufferParameteriv](https://devdocs.io/opengl~4/glgetbufferparameter.xhtml#glGetBufferParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBufferParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L17350)

  **Call shape [`glGetBufferParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L17350):**

  ```lm2
  image\gpu\sdl\glGetBufferParameterivARB(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5049) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332) · [glGetBufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b51374221903472).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L17769)

  **Call shape [`glGetBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L17769):**

  ```lm2
  image\gpu\sdl\glGetBufferParameterui64vNV(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11398) · [LMX adapter: image.lm2:17760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17760) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32aac3ed4f6a59d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L18381)

  **Call shape [`glGetBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L18381):**

  ```lm2
  image\gpu\sdl\glGetBufferPointerv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-855) · [LMX adapter: image.lm2:18371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18371) · [glGetBufferPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_504daf0a730fb2b6).

  **Further reading:** [DevDocs: glGetBufferPointerv](https://devdocs.io/opengl~4/glgetbufferpointerv.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBufferPointervARB`](../../docs/core_catalog/bindings/image.lm2#L18389)

  **Call shape [`glGetBufferPointervARB`](../../docs/core_catalog/bindings/image.lm2#L18389):**

  ```lm2
  image\gpu\sdl\glGetBufferPointervARB(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5050) · [LMX adapter: image.lm2:18371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18371) · [glGetBufferPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98f03bc1417cf333).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBufferPointervOES`](../../docs/core_catalog/bindings/image.lm2#L18410)

  **Call shape [`glGetBufferPointervOES`](../../docs/core_catalog/bindings/image.lm2#L18410):**

  ```lm2
  image\gpu\sdl\glGetBufferPointervOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-429) · [LMX adapter: image.lm2:18400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18400) · [glGetBufferPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbd25fcc5aef139d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMemoryObjectDetachedResourcesuivNV`](../../docs/core_catalog/bindings/image.lm2#L33837)

  **Call shape [`glGetMemoryObjectDetachedResourcesuivNV`](../../docs/core_catalog/bindings/image.lm2#L33837):**

  ```lm2
  image\gpu\sdl\glGetMemoryObjectDetachedResourcesuivNV(input_memory input_pname input_first input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10671) · [LMX adapter: image.lm2:33824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33824) · [gl.xml:14171](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14171)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7289a171b3ff6af6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35616)

  **Call shape [`glGetMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35616):**

  ```lm2
  image\gpu\sdl\glGetMemoryObjectParameterivEXT(input_memoryObject input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8080) · [LMX adapter: image.lm2:35607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35607) · [gl.xml:14179](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14179)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b3fb5ca1b0f524d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L35887)

  **Call shape [`glGetNamedBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L35887):**

  ```lm2
  image\gpu\sdl\glGetNamedBufferParameteri64v(input_buffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3036) · [LMX adapter: image.lm2:35877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35877) · [glGetBufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d965dee6b740a5ba).

  **Further reading:** [DevDocs: glGetNamedBufferParameteri64v](https://devdocs.io/opengl~4/glgetbufferparameter.xhtml#glGetNamedBufferParameteri64v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35369)

  **Call shape [`glGetNamedBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35369):**

  ```lm2
  image\gpu\sdl\glGetNamedBufferParameteriv(input_buffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3035) · [LMX adapter: image.lm2:35359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35359) · [glGetBufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68a040ce8bcb154d).

  **Further reading:** [DevDocs: glGetNamedBufferParameteriv](https://devdocs.io/opengl~4/glgetbufferparameter.xhtml#glGetNamedBufferParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedBufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35376)

  **Call shape [`glGetNamedBufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35376):**

  ```lm2
  image\gpu\sdl\glGetNamedBufferParameterivEXT(input_buffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7461) · [LMX adapter: image.lm2:35359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35359) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b54591344193989c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L36165)

  **Call shape [`glGetNamedBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L36165):**

  ```lm2
  image\gpu\sdl\glGetNamedBufferParameterui64vNV(input_buffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11399) · [LMX adapter: image.lm2:36156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36156) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15554ab9d4e1ff26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L36574)

  **Call shape [`glGetNamedBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L36574):**

  ```lm2
  image\gpu\sdl\glGetNamedBufferPointerv(input_buffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3037) · [LMX adapter: image.lm2:36565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36565) · [glGetBufferPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be751e8050dca264).

  **Further reading:** [DevDocs: glGetNamedBufferPointerv](https://devdocs.io/opengl~4/glgetbufferpointerv.xhtml#glGetNamedBufferPointerv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedBufferPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L36581)

  **Call shape [`glGetNamedBufferPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L36581):**

  ```lm2
  image\gpu\sdl\glGetNamedBufferPointervEXT(input_buffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7462) · [LMX adapter: image.lm2:36565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36565) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_18555ed12f4fe944).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectBufferfvATI`](../../docs/core_catalog/bindings/image.lm2#L35205)

  **Call shape [`glGetObjectBufferfvATI`](../../docs/core_catalog/bindings/image.lm2#L35205):**

  ```lm2
  image\gpu\sdl\glGetObjectBufferfvATI(input_buffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6637) · [LMX adapter: image.lm2:35196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35196) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78811d5012497540).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectBufferivATI`](../../docs/core_catalog/bindings/image.lm2#L35383)

  **Call shape [`glGetObjectBufferivATI`](../../docs/core_catalog/bindings/image.lm2#L35383):**

  ```lm2
  image\gpu\sdl\glGetObjectBufferivATI(input_buffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6638) · [LMX adapter: image.lm2:35359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35359) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5bc4bcc134490c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsBuffer`](../../docs/core_catalog/bindings/image.lm2#L8354)

  **Call shape [`glIsBuffer`](../../docs/core_catalog/bindings/image.lm2#L8354):**

  ```lm2
  image\gpu\sdl\glIsBuffer(input_buffer)
  ```

  Source: [SDL_opengl_glext.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-848) · [LMX adapter: image.lm2:8349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8349) · [glIsBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17ab04e3a648eaf0).

  **Further reading:** [DevDocs: glIsBuffer](https://devdocs.io/opengl~4/glisbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsBufferARB`](../../docs/core_catalog/bindings/image.lm2#L8359)

  **Call shape [`glIsBufferARB`](../../docs/core_catalog/bindings/image.lm2#L8359):**

  ```lm2
  image\gpu\sdl\glIsBufferARB(input_buffer)
  ```

  Source: [SDL_opengl_glext.h:5043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5043) · [LMX adapter: image.lm2:8349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8349) · [glIsBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a805e1db69d5a48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L5331)

  **Call shape [`glIsBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L5331):**

  ```lm2
  image\gpu\sdl\glIsBufferResidentNV(input_target)
  ```

  Source: [SDL_opengl_glext.h:11394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11394) · [LMX adapter: image.lm2:5326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5326)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dec92744940f86a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsMemoryObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L8892)

  **Call shape [`glIsMemoryObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L8892):**

  ```lm2
  image\gpu\sdl\glIsMemoryObjectEXT(input_memoryObject)
  ```

  Source: [SDL_opengl_glext.h:8077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8077) · [LMX adapter: image.lm2:8887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8887) · [gl.xml:16956](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16956)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7abde394804cbb78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8364)

  **Call shape [`glIsNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8364):**

  ```lm2
  image\gpu\sdl\glIsNamedBufferResidentNV(input_buffer)
  ```

  Source: [SDL_opengl_glext.h:11397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11397) · [LMX adapter: image.lm2:8349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8349) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b58f6c9935b13a34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8369)

  **Call shape [`glIsObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8369):**

  ```lm2
  image\gpu\sdl\glIsObjectBufferATI(input_buffer)
  ```

  Source: [SDL_opengl_glext.h:6635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6635) · [LMX adapter: image.lm2:8349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8349) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4078162d5d09a0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-buffers-storage"></a>
### Buffer storage, placement and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `memoryObject`, `memory`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `offset`, `size`, `memOffset` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `data`, `pointer`, `clientBuffer` | Initial data, output mapped address or external client memory. |
| `flags`, `usage`, `commit` | Storage flags, expected usage and commitment/decommitment of sparse-buffer pages. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L24617)

  **Call shape [`glBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L24617):**

  ```lm2
  image\gpu\sdl\glBufferAttachMemoryNV(input_target input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:10674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10674) · [LMX adapter: image.lm2:24608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24608) · [gl.xml:8299](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8299)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f71d3739c203645).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L21615)

  **Call shape [`glBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L21615):**

  ```lm2
  image\gpu\sdl\glBufferPageCommitmentARB(input_target input_offset input_size input_commit)
  ```

  Source: [SDL_opengl_glext.h:4574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4574) · [LMX adapter: image.lm2:21604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21604) · [gl.xml:8320](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8320)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e5da2ec5d47c09d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L21653)

  **Call shape [`glBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L21653):**

  ```lm2
  image\gpu\sdl\glBufferPageCommitmentMemNV(input_target input_offset input_size input_memory input_memOffset input_commit)
  ```

  Source: [SDL_opengl_glext.h:10687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10687) · [LMX adapter: image.lm2:21638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21638) · [gl.xml:8327](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8327)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca70ec0fa4ea4b07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L14793)

  **Call shape [`glBufferParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L14793):**

  ```lm2
  image\gpu\sdl\glBufferParameteriAPPLE(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6191) · [LMX adapter: image.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2d8878ccbb086f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L23355)

  **Call shape [`glBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L23355):**

  ```lm2
  image\gpu\sdl\glBufferStorage(input_target input_size input_data input_flags)
  ```

  Source: [SDL_opengl_glext.h:2846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2846) · [LMX adapter: image.lm2:23340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23340) · [glBufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferStorage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7204accda1fe547).

  **Further reading:** [DevDocs: glBufferStorage](https://devdocs.io/opengl~4/glbufferstorage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L23374)

  **Call shape [`glBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L23374):**

  ```lm2
  image\gpu\sdl\glBufferStorageEXT(input_target input_size input_data input_flags)
  ```

  Source: [SDL_opengles2_gl2ext.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1160) · [LMX adapter: image.lm2:23359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23359) · [glBufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferStorage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31b74bcb2d29d6ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L21633)

  **Call shape [`glBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L21633):**

  ```lm2
  image\gpu\sdl\glBufferStorageExternalEXT(input_target input_offset input_size input_clientBuffer input_flags)
  ```

  Source: [SDL_opengl_glext.h:7647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7647) · [LMX adapter: image.lm2:21620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21620) · [gl.xml:8357](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8357)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0c6003e489426c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L23335)

  **Call shape [`glBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L23335):**

  ```lm2
  image\gpu\sdl\glBufferStorageMemEXT(input_target input_size input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8085) · [LMX adapter: image.lm2:23324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23324) · [gl.xml:8365](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8365)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3b74cdebc8b330f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFreeObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8388)

  **Call shape [`glFreeObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8388):**

  ```lm2
  image\gpu\sdl\glFreeObjectBufferATI(input_buffer)
  ```

  Source: [SDL_opengl_glext.h:6639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6639) · [LMX adapter: image.lm2:8383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8383) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_185ba8078af2a550).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L36364)

  **Call shape [`glMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L36364):**

  ```lm2
  image\gpu\sdl\glMemoryObjectParameterivEXT(input_memoryObject input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8079) · [LMX adapter: image.lm2:36355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36355) · [gl.xml:17987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a17804be308b9ffd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L43522)

  **Call shape [`glNamedBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L43522):**

  ```lm2
  image\gpu\sdl\glNamedBufferAttachMemoryNV(input_buffer input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:10676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10676) · [LMX adapter: image.lm2:43513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43513) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81d9c475902aecdf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L40355)

  **Call shape [`glNamedBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L40355):**

  ```lm2
  image\gpu\sdl\glNamedBufferPageCommitmentARB(input_buffer input_offset input_size input_commit)
  ```

  Source: [SDL_opengl_glext.h:4576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4576) · [LMX adapter: image.lm2:40344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40344) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_927ebdb477124ee9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L40363)

  **Call shape [`glNamedBufferPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L40363):**

  ```lm2
  image\gpu\sdl\glNamedBufferPageCommitmentEXT(input_buffer input_offset input_size input_commit)
  ```

  Source: [SDL_opengl_glext.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4575) · [LMX adapter: image.lm2:40344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40344) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f534f6b9f58c04a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L40401)

  **Call shape [`glNamedBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L40401):**

  ```lm2
  image\gpu\sdl\glNamedBufferPageCommitmentMemNV(input_buffer input_offset input_size input_memory input_memOffset input_commit)
  ```

  Source: [SDL_opengl_glext.h:10689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10689) · [LMX adapter: image.lm2:40386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40386) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0596264ec7ae28a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L41970)

  **Call shape [`glNamedBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L41970):**

  ```lm2
  image\gpu\sdl\glNamedBufferStorage(input_buffer input_size input_data input_flags)
  ```

  Source: [SDL_opengl_glext.h:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3025) · [LMX adapter: image.lm2:41956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41956) · [glBufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferStorage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e300570f0f532c5).

  **Further reading:** [DevDocs: glNamedBufferStorage](https://devdocs.io/opengl~4/glbufferstorage.xhtml#glNamedBufferStorage) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L41981)

  **Call shape [`glNamedBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L41981):**

  ```lm2
  image\gpu\sdl\glNamedBufferStorageEXT(input_buffer input_size input_data input_flags)
  ```

  Source: [SDL_opengl_glext.h:7573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7573) · [LMX adapter: image.lm2:41956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41956) · [glBufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferStorage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_208fa1791920ae2c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L40381)

  **Call shape [`glNamedBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L40381):**

  ```lm2
  image\gpu\sdl\glNamedBufferStorageExternalEXT(input_buffer input_offset input_size input_clientBuffer input_flags)
  ```

  Source: [SDL_opengl_glext.h:7648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7648) · [LMX adapter: image.lm2:40368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40368) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76741f08b7d70fef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L41951)

  **Call shape [`glNamedBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L41951):**

  ```lm2
  image\gpu\sdl\glNamedBufferStorageMemEXT(input_buffer input_size input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8090) · [LMX adapter: image.lm2:41940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41940) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40c8da846a6d59a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNewObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L30174)

  **Call shape [`glNewObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L30174):**

  ```lm2
  image\gpu\sdl\glNewObjectBufferATI(input_size input_pointer input_usage)
  ```

  Source: [SDL_opengl_glext.h:6634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6634) · [LMX adapter: image.lm2:30165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30165) · [gl.xml:19692](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19692)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19c4295462a78604).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResetMemoryObjectParameterNV`](../../docs/core_catalog/bindings/image.lm2#L32143)

  **Call shape [`glResetMemoryObjectParameterNV`](../../docs/core_catalog/bindings/image.lm2#L32143):**

  ```lm2
  image\gpu\sdl\glResetMemoryObjectParameterNV(input_memory input_pname)
  ```

  Source: [SDL_opengl_glext.h:10672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10672) · [LMX adapter: image.lm2:32136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32136)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73729ad5734748f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResizeBuffersMESA`](../../docs/core_catalog/bindings/image.lm2#L48323)

  **Call shape [`glResizeBuffersMESA`](../../docs/core_catalog/bindings/image.lm2#L48323):**

  ```lm2
  image\gpu\sdl\glResizeBuffersMESA()
  ```

  <a id="worked-capi_313f0733519e88fd"></a>
  **LMX example · `glResizeBuffersMESA`**

  Count calls to `glResizeBuffersMESA` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glResizeBuffersMESA()
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:9704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9704) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_313f0733519e88fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-buffers-external"></a>
### Importing external memory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `memory` | GPU memory object receiving external storage. |
| `size` | Imported memory size in bytes. |
| `fd`, `handle`, `name`, `handleType` | External-memory descriptor, handle or name and its handle type. |

- [`image\gpu\glImportMemoryFdEXT`](../../docs/core_catalog/bindings/image.lm2#L42226)

  **Call shape [`glImportMemoryFdEXT`](../../docs/core_catalog/bindings/image.lm2#L42226):**

  ```lm2
  image\gpu\sdl\glImportMemoryFdEXT(input_memory input_size input_handleType input_fd)
  ```

  <a id="worked-capi_e6bbc38e2bdf5f70"></a>
  **LMX example · `glImportMemoryFdEXT`**

  Count calls to `glImportMemoryFdEXT` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glImportMemoryFdEXT(memory size handleType fd)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:8101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8101) · [LMX adapter: image.lm2:42215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42215) · [gl.xml:16628](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16628)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6bbc38e2bdf5f70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImportMemoryWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L42258)

  **Call shape [`glImportMemoryWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L42258):**

  ```lm2
  image\gpu\sdl\glImportMemoryWin32HandleEXT(input_memory input_size input_handleType input_handle)
  ```

  Source: [SDL_opengl_glext.h:8119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8119) · [LMX adapter: image.lm2:42247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42247) · [gl.xml:16635](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16635)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef8646942b7ed78f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImportMemoryWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L42242)

  **Call shape [`glImportMemoryWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L42242):**

  ```lm2
  image\gpu\sdl\glImportMemoryWin32NameEXT(input_memory input_size input_handleType input_name)
  ```

  Source: [SDL_opengl_glext.h:8120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8120) · [LMX adapter: image.lm2:42231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42231) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5000af7d7dc42b0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-buffers-layout"></a>
### Vertex-array buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `vaobj`, `bindingindex`, `first`, `count` | Vertex array, first binding and number of bindings to change. |
| `buffer`, `buffers` | Vertex buffer or buffer array. |
| `offset`, `offsets`, `stride`, `strides` | Starting offsets and record strides in bytes, one per buffer. |

- [`image\gpu\glVertexArrayElementBuffer`](../../docs/core_catalog/bindings/image.lm2#L9517)

  **Call shape [`glVertexArrayElementBuffer`](../../docs/core_catalog/bindings/image.lm2#L9517):**

  ```lm2
  image\gpu\sdl\glVertexArrayElementBuffer(input_vaobj input_buffer)
  ```

  <a id="worked-capi_ad1edb9a7f4e1b83"></a>
  **LMX example · `glVertexArrayElementBuffer`**

  Count calls to `glVertexArrayElementBuffer` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glVertexArrayElementBuffer(vaobj buffer)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:3097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3097) · [LMX adapter: image.lm2:9510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9510) · [glVertexArrayElementBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexArrayElementBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad1edb9a7f4e1b83).

  **Further reading:** [DevDocs: glVertexArrayElementBuffer](https://devdocs.io/opengl~4/glvertexarrayelementbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L43698)

  **Call shape [`glVertexArrayVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L43698):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexBuffer(input_vaobj input_bindingindex input_buffer input_offset input_stride)
  ```

  Source: [SDL_opengl_glext.h:3098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3098) · [LMX adapter: image.lm2:43675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43675) · [glBindVertexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49b9beb17ef6f1c1).

  **Further reading:** [DevDocs: glVertexArrayVertexBuffer](https://devdocs.io/opengl~4/glbindvertexbuffer.xhtml#glVertexArrayVertexBuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L43508)

  **Call shape [`glVertexArrayVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L43508):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexBuffers(input_vaobj input_first input_count input_buffers input_offsets input_strides)
  ```

  Source: [SDL_opengl_glext.h:3099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3099) · [LMX adapter: image.lm2:43493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43493) · [glBindVertexBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19176e838e8c2e8c).

  **Further reading:** [DevDocs: glVertexArrayVertexBuffers](https://devdocs.io/opengl~4/glbindvertexbuffers.xhtml#glVertexArrayVertexBuffers) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-buffers-samples"></a>
### Sample-buffer settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mask` | Allowed multisample mask applied to each fragment’s sample mask. glTagSampleBufferSGIX tags the current sample buffer without arguments. |

- [`image\gpu\glTagSampleBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L48348)

  **Call shape [`glTagSampleBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L48348):**

  ```lm2
  image\gpu\sdl\glTagSampleBufferSGIX()
  ```

  Source: [SDL_opengl_glext.h:12906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12906) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f55e6b09d90295d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTbufferMask3DFX`](../../docs/core_catalog/bindings/image.lm2#L8867)

  **Call shape [`glTbufferMask3DFX`](../../docs/core_catalog/bindings/image.lm2#L8867):**

  ```lm2
  image\gpu\sdl\glTbufferMask3DFX(input_mask)
  ```

  <a id="worked-capi_7a8626ee44122aa6"></a>
  **LMX example · `glTbufferMask3DFX`**

  Count calls to `glTbufferMask3DFX` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTbufferMask3DFX(mask)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:5675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5675) · [LMX adapter: image.lm2:8862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8862) · [gl.xml:23833](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23833)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a8626ee44122aa6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-buffers-paths"></a>
### Glyph data in memory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `fontData`, `fontSize` | Font bytes and length. |
| `fontTarget`, `faceIndex` | Font-source kind and face index within the file. |
| `firstGlyphIndex`, `numGlyphs`, `firstPathName` | First glyph, glyph count and first generated path ID. |
| `pathParameterTemplate`, `emScale` | Template path providing parameters and em-unit scale. |

- [`image\gpu\glPathMemoryGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L34257)

  **Call shape [`glPathMemoryGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L34257):**

  ```lm2
  image\gpu\sdl\glPathMemoryGlyphIndexArrayNV(input_firstPathName input_fontTarget input_fontSize input_fontData input_faceIndex input_firstGlyphIndex input_numGlyphs input_pathParameterTemplate input_emScale)
  ```

  <a id="worked-capi_fadece8f771edd10"></a>
  **LMX example · `glPathMemoryGlyphIndexArrayNV`**

  Collect the inputs of `glPathMemoryGlyphIndexArrayNV` in one method description.

  ```lm2
  ReadGlPathMemoryGlyphIndexArrayNV:
      image\gpu\sdl\GLuint: firstPathName
      image\gpu\sdl\GLenum: fontTarget
      image\gpu\sdl\GLsizeiptr: fontSize
      const: @: fontData
      image\gpu\sdl\GLsizei: faceIndex
      image\gpu\sdl\GLuint: firstGlyphIndex
      image\gpu\sdl\GLsizei: numGlyphs
      image\gpu\sdl\GLuint: pathParameterTemplate
      image\gpu\sdl\GLfloat: emScale
      return: image\gpu\sdl\GLAPI_GLenum_APIENTRY
      run:
          return: image\gpu\sdl\glPathMemoryGlyphIndexArrayNV(firstPathName fontTarget fontSize fontData faceIndex firstGlyphIndex numGlyphs pathParameterTemplate emScale)
  ```

  Calling `run` yields a `GLAPI_GLenum_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:11100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11100) · [LMX adapter: image.lm2:34236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34236) · [gl.xml:20116](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fadece8f771edd10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-buffers-transient"></a>
### Transient-buffer writes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `desc` | Buffer and description of the data/range to record. |

- [`image\gpu\sg_seal_buffer`](../../docs/core_catalog/bindings/image.lm2#L59875)

  **Call shape [`sg_seal_buffer`](../../docs/core_catalog/bindings/image.lm2#L59875):**

  ```lm2
  image\gpu\sokol\sg_seal_buffer(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:29972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29972) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

  Source: [sokol_gfx.h:6332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6332) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3e52d683cafc4b20).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6332 (sokol: sg_seal_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6332) · [LMX adapter: image.lm2:59856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59856)

- [`image\gpu\sg_write_buffer_transient`](../../docs/core_catalog/bindings/image.lm2#L59134)

  resource update functions (wip new resource update api)

  **Call shape [`sg_write_buffer_transient`](../../docs/core_catalog/bindings/image.lm2#L59134):**

  ```lm2
  image\gpu\sokol\sg_write_buffer_transient(input_desc)
  ```

  <a id="worked-capi_e4308525245de0b6"></a>
  **LMX example · `sg_write_buffer_transient`**

  Count calls to `sg_write_buffer_transient` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sokol\sg_write_buffer_transient(desc)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gfx.h:29874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29874) · [LMX adapter: image.lm2:59128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59128)

  Source: [sokol_gfx.h:6327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6327) · [LMX adapter: image.lm2:59128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59128) · [sokol_gfx.h:6328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6328) · [LMX adapter: image.lm2:59128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59128)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e4308525245de0b6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6328 (sokol: sg_write_buffer_transient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6328) · [LMX adapter: image.lm2:59128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59128)

- [`image\gpu\sg_write_buffer_unsealed`](../../docs/core_catalog/bindings/image.lm2#L59140)

  **Call shape [`sg_write_buffer_unsealed`](../../docs/core_catalog/bindings/image.lm2#L59140):**

  ```lm2
  image\gpu\sokol\sg_write_buffer_unsealed(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29932) · [LMX adapter: image.lm2:59128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59128)

  Source: [sokol_gfx.h:6330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6330) · [LMX adapter: image.lm2:59128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59128)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_912dd8f212ea1ae3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6330 (sokol: sg_write_buffer_unsealed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6330) · [LMX adapter: image.lm2:59128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59128)

<a id="family-buffers-tracking"></a>
### Memory-allocation tracking

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ptr`, `user_data` | Address to release and configured allocator user data. |

- [`image\gpu\smemtrack_free`](../../docs/core_catalog/bindings/image.lm2#L58800)

  **Call shape [`smemtrack_free`](../../docs/core_catalog/bindings/image.lm2#L58800):**

  ```lm2
  image\gpu\sokol\smemtrack_free(input_ptr input_user_data)
  ```

  **Implementation in header:** [sokol_memtrack.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-152) · [LMX adapter: image.lm2:58794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58794)

  Source: [sokol_memtrack.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-100) · [LMX adapter: image.lm2:58794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58794) · [sokol_memtrack.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-100) · [LMX adapter: image.lm2:58794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58794)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bd3f3e121ed5bef6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\smemtrack_info`](../../docs/core_catalog/bindings/image.lm2#L58540)

  **Call shape [`smemtrack_info`](../../docs/core_catalog/bindings/image.lm2#L58540):**

  ```lm2
  image\gpu\sokol\smemtrack_info()
  ```

  <a id="worked-capi_10e912279224607b"></a>
  **LMX example · `smemtrack_info`**

  Collect the inputs of `smemtrack_info` in one method description.

  ```lm2
  ReadSmemtrackInfo:
      return: image\gpu\sokol\smemtrack_info_t
      run:
          return: image\gpu\sokol\smemtrack_info()
  ```

  Calling `run` yields a `smemtrack_info_t` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_memtrack.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-163) · [LMX adapter: image.lm2:58535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58535)

  Source: [sokol_memtrack.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-98) · [LMX adapter: image.lm2:58535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58535)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_10e912279224607b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
