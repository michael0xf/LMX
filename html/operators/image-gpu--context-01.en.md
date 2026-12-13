# Devices, contexts and surfaces — 1

Devices, contexts and surfaces — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56224) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2633) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-context"></a>
## Devices, contexts and surfaces

The device selects the graphics backend; contexts and surfaces connect commands to a window or image. Create them, configure frame presentation, then create their dependent graphics resources.

For example, window rendering creates a graphics device, associates the window with it and acquires a swapchain image for the current frame. The recorded frame is then submitted for presentation.

<a id="family-context-lifetime"></a>
### Device and context lifetime

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer`, `window`, `dpy`, `instance` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `ctx`, `share_context`, `config`, `attrib_list`, `props` | Context, resource-sharing context, configuration and creation attributes/properties. |
| `surface`, `pixmap`, `native_pixmap`, `native_window`, `win`, `image`, `view`, `stream`, `sync`, `target` | Output, image or synchronization object to create/release. native_* connects it to a window-system object. |
| `width`, `height`, `title`, `name`, `window_flags`, `format_flags`, `debug_mode`, `major`, `minor` | Window dimensions, title/name, capability flags and requested API version. |
| `allocator`, `buffer`, `buftype`, `file_descriptor`, `condition`, `type` | Allocator, native buffer and its type/descriptor, or condition for a synchronization object. |

- [`image\gpu\CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L45229)

  Creates a GPU context.

  **Result:** a GPU context on success or NULL on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L45229):**

  ```lm2
  image\gpu\sdl\CreateGPUDevice(input_format_flags input_debug_mode input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The GPU driver name can be one of the following:

  - "vulkan": [Vulkan](CategoryGPU#vulkan)
  - "direct3d12": [D3D12](CategoryGPU#d3d12)
  - "metal": [Metal](CategoryGPU#metal)
  - NULL: let SDL pick the optimal driver

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUDeviceWithProperties
  sa: SDL_GetGPUShaderFormats
  sa: SDL_GetGPUDeviceDriver
  sa: SDL_DestroyGPUDevice
  sa: SDL_GPUSupportsShaderFormats

  </details>

  **C implementation:** [SDL_gpu.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-695)

  Source: [SDL_gpu.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2230) · [LMX adapter: image.lm2:45218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45218) · [SDL_gpu.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2256) · [LMX adapter: image.lm2:45218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45218)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26204e4daf4a2afc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CreateGPUDevice](https://wiki.libsdl.org/SDL3/SDL_CreateGPUDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10406)

  Creates a GPU context.

  **Result:** a GPU context on success or NULL on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10406):**

  ```lm2
  image\gpu\sdl\CreateGPUDeviceWithProperties(input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These are the supported properties:

  - `SDL_PROP_GPU_DEVICE_CREATE_DEBUGMODE_BOOLEAN`: enable debug mode
  properties and validations, defaults to true.
  - `SDL_PROP_GPU_DEVICE_CREATE_PREFERLOWPOWER_BOOLEAN`: enable to prefer
  energy efficiency over maximum GPU performance, defaults to false.
  - `SDL_PROP_GPU_DEVICE_CREATE_VERBOSE_BOOLEAN`: enable to automatically log
  useful debug information on device creation, defaults to true.
  - `SDL_PROP_GPU_DEVICE_CREATE_NAME_STRING`: the name of the GPU driver to
  use, if a specific one is desired.
  - `SDL_PROP_GPU_DEVICE_CREATE_FEATURE_CLIP_DISTANCE_BOOLEAN`: Enable Vulkan
  device feature shaderClipDistance. If disabled, clip distances are not
  supported in shader code: gl_ClipDistance[] built-ins of GLSL,
  SV_ClipDistance0/1 semantics of HLSL and [[clip_distance]] attribute of
  Metal. Disabling optional features allows the application to run on some
  older Android devices. Defaults to true.
  - `SDL_PROP_GPU_DEVICE_CREATE_FEATURE_DEPTH_CLAMPING_BOOLEAN`: Enable
  Vulkan device feature depthClamp. If disabled, there is no depth clamp
  support and enable_depth_clip in SDL_GPURasterizerState must always be
  set to true. Disabling optional features allows the application to run on
  some older Android devices. Defaults to true.
  - `SDL_PROP_GPU_DEVICE_CREATE_FEATURE_INDIRECT_DRAW_FIRST_INSTANCE_BOOLEAN`:
  Enable Vulkan device feature drawIndirectFirstInstance. If disabled, the
  argument first_instance of SDL_GPUIndirectDrawCommand must be set to
  zero. Disabling optional features allows the application to run on some
  older Android devices. Defaults to true.
  - `SDL_PROP_GPU_DEVICE_CREATE_FEATURE_ANISOTROPY_BOOLEAN`: Enable Vulkan
  device feature samplerAnisotropy. If disabled, enable_anisotropy of
  SDL_GPUSamplerCreateInfo must be set to false. Disabling optional
  features allows the application to run on some older Android devices.
  Defaults to true.

  These are the current shader format properties:

  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_PRIVATE_BOOLEAN`: The app is able to
  provide shaders for an NDA platform.
  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_SPIRV_BOOLEAN`: The app is able to
  provide SPIR-V shaders if applicable.
  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_DXBC_BOOLEAN`: The app is able to
  provide DXBC shaders if applicable
  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_DXIL_BOOLEAN`: The app is able to
  provide DXIL shaders if applicable.
  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_MSL_BOOLEAN`: The app is able to
  provide MSL shaders if applicable.
  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_METALLIB_BOOLEAN`: The app is able to
  provide Metal shader libraries if applicable.

  With the D3D12 backend:

  - `SDL_PROP_GPU_DEVICE_CREATE_D3D12_SEMANTIC_NAME_STRING`: the prefix to
  use for all vertex semantics, default is "TEXCOORD".
  - `SDL_PROP_GPU_DEVICE_CREATE_D3D12_ALLOW_FEWER_RESOURCE_SLOTS_BOOLEAN`: By
  default, Resourcing Binding Tier 2 is required for D3D12 support.
  However, an application can set this property to true to enable Tier 1
  support, if (and only if) the application uses 8 or fewer storage
  resources across all shader stages. As of writing, this property is
  useful for targeting Intel Haswell and Broadwell GPUs; other hardware
  either supports Tier 2 Resource Binding or does not support D3D12 in any
  capacity. Defaults to false.
  - `SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_VERSION_NUMBER`: Certain
  feature checks are only possible on Windows 11 by default. By setting
  this alongside `SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_PATH_STRING`
  and vendoring D3D12Core.dll from the D3D12 Agility SDK, you can make
  those feature checks possible on older platforms. The version you provide
  must match the one given in the DLL.
  - `SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_PATH_STRING`: Certain
  feature checks are only possible on Windows 11 by default. By setting
  this alongside
  `SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_VERSION_NUMBER` and
  vendoring D3D12Core.dll from the D3D12 Agility SDK, you can make those
  feature checks possible on older platforms. The path you provide must be
  relative to the executable path of your app. Be sure not to put the DLL
  in the same directory as the exe; Microsoft strongly advises against
  this!

  With the Vulkan backend:

  - `SDL_PROP_GPU_DEVICE_CREATE_VULKAN_REQUIRE_HARDWARE_ACCELERATION_BOOLEAN`:
  By default, Vulkan device enumeration includes drivers of all types,
  including software renderers (for example, the Lavapipe Mesa driver).
  This can be useful if your application _requires_ SDL_GPU, but if you can
  provide your own fallback renderer (for example, an OpenGL renderer) this
  property can be set to true. Defaults to false.
  - `SDL_PROP_GPU_DEVICE_CREATE_VULKAN_OPTIONS_POINTER`: a pointer to an
  SDL_GPUVulkanOptions structure to be processed during device creation.
  This allows configuring a variety of Vulkan-specific options such as
  increasing the API version and opting into extensions aside from the
  minimal set SDL requires.

  With the Metal backend: -
  `SDL_PROP_GPU_DEVICE_CREATE_METAL_ALLOW_MACFAMILY1_BOOLEAN`: By default,
  macOS support requires what Apple calls "MTLGPUFamilyMac2" hardware or
  newer. However, an application can set this property to true to enable
  support for "MTLGPUFamilyMac1" hardware, if (and only if) the application
  does not write to sRGB textures. (For history's sake: MacFamily1 also does
  not support indirect command buffers, MSAA depth resolve, and stencil
  resolve/feedback, but these are not exposed features in SDL_GPU.)

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGPUShaderFormats
  sa: SDL_GetGPUDeviceDriver
  sa: SDL_DestroyGPUDevice
  sa: SDL_GPUSupportsProperties

  </details>

  **C implementation:** [SDL_gpu.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-713)

  Source: [SDL_gpu.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2261) · [LMX adapter: image.lm2:10399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10399) · [SDL_gpu.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2373) · [LMX adapter: image.lm2:10399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5faf67029ae8d9a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CreateGPUDeviceWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateGPUDeviceWithProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L47831)

  Create a 2D rendering context for a window.

  **Result:** a valid rendering context or NULL if there was an error; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L47831):**

  ```lm2
  image\gpu\sdl\CreateRenderer(input_window input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you want a specific renderer, you can specify its name here. A list of
  available renderers can be obtained by calling SDL_GetRenderDriver()
  multiple times, with indices from 0 to SDL_GetNumRenderDrivers()-1. If you
  don't need a specific renderer, specify NULL and SDL will attempt to choose
  the best option for you, based on what is available on the user's system.

  If `name` is a comma-separated list, SDL will try each name, in the order
  listed, until one succeeds or all of them fail.

  By default the rendering size matches the window size in pixels, but you
  can call SDL_SetRenderLogicalPresentation() to change the content size and
  scaling options.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateRendererWithProperties
  sa: SDL_CreateSoftwareRenderer
  sa: SDL_DestroyRenderer
  sa: SDL_GetNumRenderDrivers
  sa: SDL_GetRenderDriver
  sa: SDL_GetRendererName

  </details>

  **C implementation:** [SDL_render.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1281)

  Source: [SDL_render.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-240) · [LMX adapter: image.lm2:47822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47822) · [SDL_render.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-273) · [LMX adapter: image.lm2:47822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47822)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f59d28df6c71de3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateRenderer](https://wiki.libsdl.org/SDL3/SDL_CreateRenderer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10417)

  Create a 2D rendering context for a window, with the specified properties.

  **Result:** a valid rendering context or NULL if there was an error; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10417):**

  ```lm2
  image\gpu\sdl\CreateRendererWithProperties(input_props)
  ```

  <a id="worked-capi_a20834f9274d360e"></a>
  **LMX example · `SDL_CreateRendererWithProperties`**

  Save the address returned by `CreateRendererWithProperties` and check it before accessing the data.

  ```lm2
  @image\gpu\sdl\SDL_Renderer: address := image\gpu\sdl\CreateRendererWithProperties(props)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  These are the supported properties:

  - `SDL_PROP_RENDERER_CREATE_NAME_STRING`: the name of the rendering driver
  to use, if a specific one is desired
  - `SDL_PROP_RENDERER_CREATE_WINDOW_POINTER`: the window where rendering is
  displayed, required if this isn't a software renderer using a surface
  - `SDL_PROP_RENDERER_CREATE_SURFACE_POINTER`: the surface where rendering
  is displayed, if you want a software renderer without a window
  - `SDL_PROP_RENDERER_CREATE_OUTPUT_COLORSPACE_NUMBER`: an SDL_Colorspace
  value describing the colorspace for output to the display, defaults to
  SDL_COLORSPACE_SRGB. The direct3d11, direct3d12, and metal renderers
  support SDL_COLORSPACE_SRGB_LINEAR, which is a linear color space and
  supports HDR output. If you select SDL_COLORSPACE_SRGB_LINEAR, drawing
  still uses the sRGB colorspace, but values can go beyond 1.0 and float
  (linear) format textures can be used for HDR content.
  - `SDL_PROP_RENDERER_CREATE_PRESENT_VSYNC_NUMBER`: non-zero if you want
  present synchronized with the refresh rate. This property can take any
  value that is supported by SDL_SetRenderVSync() for the renderer.

  With the SDL GPU renderer (since SDL 3.4.0):

  - `SDL_PROP_RENDERER_CREATE_GPU_DEVICE_POINTER`: the device to use with the
  renderer, optional.
  - `SDL_PROP_RENDERER_CREATE_GPU_SHADERS_SPIRV_BOOLEAN`: the app is able to
  provide SPIR-V shaders to SDL_GPURenderState, optional.
  - `SDL_PROP_RENDERER_CREATE_GPU_SHADERS_DXIL_BOOLEAN`: the app is able to
  provide DXIL shaders to SDL_GPURenderState, optional.
  - `SDL_PROP_RENDERER_CREATE_GPU_SHADERS_MSL_BOOLEAN`: the app is able to
  provide MSL shaders to SDL_GPURenderState, optional.

  With the vulkan renderer:

  - `SDL_PROP_RENDERER_CREATE_VULKAN_INSTANCE_POINTER`: the VkInstance to use
  with the renderer, optional.
  - `SDL_PROP_RENDERER_CREATE_VULKAN_SURFACE_NUMBER`: the VkSurfaceKHR to use
  with the renderer, optional.
  - `SDL_PROP_RENDERER_CREATE_VULKAN_PHYSICAL_DEVICE_POINTER`: the
  VkPhysicalDevice to use with the renderer, optional.
  - `SDL_PROP_RENDERER_CREATE_VULKAN_DEVICE_POINTER`: the VkDevice to use
  with the renderer, optional.
  - `SDL_PROP_RENDERER_CREATE_VULKAN_GRAPHICS_QUEUE_FAMILY_INDEX_NUMBER`: the
  queue family index used for rendering.
  - `SDL_PROP_RENDERER_CREATE_VULKAN_PRESENT_QUEUE_FAMILY_INDEX_NUMBER`: the
  queue family index used for presentation.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProperties
  sa: SDL_CreateRenderer
  sa: SDL_CreateSoftwareRenderer
  sa: SDL_DestroyRenderer
  sa: SDL_GetRendererName

  </details>

  **C implementation:** [SDL_render.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1047)

  Source: [SDL_render.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-275) · [LMX adapter: image.lm2:10410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10410) · [SDL_render.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-337) · [LMX adapter: image.lm2:10410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10410)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a20834f9274d360e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateRendererWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateRendererWithProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L45300)

  Create a window and default renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L45300):**

  ```lm2
  image\gpu\sdl\CreateWindowAndRenderer(input_title input_width input_height input_window_flags input_window input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateRenderer
  sa: SDL_CreateWindow

  </details>

  **C implementation:** [SDL_render.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-955)

  Source: [SDL_render.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-218) · [LMX adapter: image.lm2:45283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45283) · [SDL_render.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-238) · [LMX adapter: image.lm2:45283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a18861130f24a825).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateWindowAndRenderer](https://wiki.libsdl.org/SDL3/SDL_CreateWindowAndRenderer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L48685)

  Destroys a GPU context previously returned by SDL_CreateGPUDevice.

  **Call shape [`SDL_DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L48685):**

  ```lm2
  image\gpu\sdl\DestroyGPUDevice(input_device)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUDevice

  </details>

  **C implementation:** [SDL_gpu.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-753)

  Source: [SDL_gpu.h:2426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2426) · [LMX adapter: image.lm2:48680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48680) · [SDL_gpu.h:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2435) · [LMX adapter: image.lm2:48680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48680)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e655f4dfc3367e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_DestroyGPUDevice](https://wiki.libsdl.org/SDL3/SDL_DestroyGPUDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L48842)

  Destroy the rendering context for a window and free all associated textures.

  **Call shape [`SDL_DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L48842):**

  ```lm2
  image\gpu\sdl\DestroyRenderer(input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called before destroying the associated window.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateRenderer

  </details>

  **C implementation:** [SDL_render.c:5704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5704)

  Source: [SDL_render.h:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2640) · [LMX adapter: image.lm2:48837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48837) · [SDL_render.h:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2654) · [LMX adapter: image.lm2:48837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48837)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c282c5e4470067c5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyRenderer](https://wiki.libsdl.org/SDL3/SDL_DestroyRenderer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L48916)

  Create a CAMetalLayer-backed NSView/UIView and attach it to the specified window.

  **Result:** handle NSView or UIView.

  **Call shape [`SDL_Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L48916):**

  ```lm2
  image\gpu\sdl\Metal_CreateView(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On macOS, this does *not* associate a MTLDevice with the CAMetalLayer on
  its own. It is up to user code to do that.

  The returned handle can be casted directly to a NSView or UIView. To access
  the backing CAMetalLayer, call SDL_Metal_GetLayer().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Metal_DestroyView
  sa: SDL_Metal_GetLayer

  </details>

  **C implementation:** [SDL_video.c:6411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6411)

  Source: [SDL_metal.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=en#line-55) · [LMX adapter: image.lm2:48909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48909) · [SDL_metal.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=en#line-75) · [LMX adapter: image.lm2:48909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48909)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1989e42c9a3e9c9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Metal_CreateView](https://wiki.libsdl.org/SDL3/SDL_Metal_CreateView) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L10330)

  Destroy an existing SDL_MetalView object.

  **Call shape [`SDL_Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L10330):**

  ```lm2
  image\gpu\sdl\Metal_DestroyView(input_view)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called before SDL_DestroyWindow, if SDL_Metal_CreateView was
  called after SDL_CreateWindow.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Metal_CreateView

  </details>

  **C implementation:** [SDL_video.c:6436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6436)

  Source: [SDL_metal.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=en#line-77) · [LMX adapter: image.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10325) · [SDL_metal.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=en#line-91) · [LMX adapter: image.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10325)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dff96527f562768d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Metal_DestroyView](https://wiki.libsdl.org/SDL3/SDL_Metal_DestroyView) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46163)

  Unclaims a window, destroying its swapchain structure.

  **Call shape [`SDL_ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46163):**

  ```lm2
  image\gpu\sdl\ReleaseWindowFromGPUDevice(input_device input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice

  </details>

  **C implementation:** [SDL_gpu.c:3254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3254)

  Source: [SDL_gpu.h:4155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4155) · [LMX adapter: image.lm2:46156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46156) · [SDL_gpu.h:4165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4165) · [LMX adapter: image.lm2:46156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46156)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf6f75dfeeb34f46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_ReleaseWindowFromGPUDevice](https://wiki.libsdl.org/SDL3/SDL_ReleaseWindowFromGPUDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L47817)

  Create a Vulkan rendering surface for a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L47817):**

  ```lm2
  image\gpu\sdl\Vulkan_CreateSurface(input_window input_instance input_allocator input_surface)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `window` must have been created with the `SDL_WINDOW_VULKAN` flag and
  `instance` must have been created with extensions returned by
  SDL_Vulkan_GetInstanceExtensions() enabled.

  If `allocator` is NULL, Vulkan will use the system default allocator. This
  argument is passed directly to Vulkan and isn't used by SDL itself.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Vulkan_GetInstanceExtensions
  sa: SDL_Vulkan_DestroySurface

  </details>

  **C implementation:** [SDL_video.c:6332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6332)

  Source: [SDL_vulkan.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-202) · [LMX adapter: image.lm2:47803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47803) · [SDL_vulkan.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-226) · [LMX adapter: image.lm2:47803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47803)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b96da2ef43159a23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vulkan](https://en.wikipedia.org/wiki/Vulkan) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Vulkan_CreateSurface](https://wiki.libsdl.org/SDL3/SDL_Vulkan_CreateSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L45278)

  Destroy the Vulkan rendering surface of a window.

  **Call shape [`SDL_Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L45278):**

  ```lm2
  image\gpu\sdl\Vulkan_DestroySurface(input_instance input_surface input_allocator)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called before SDL_DestroyWindow, if SDL_Vulkan_CreateSurface
  was called after SDL_CreateWindow.

  The `instance` must have been created with extensions returned by
  SDL_Vulkan_GetInstanceExtensions() enabled and `surface` must have been
  created successfully by an SDL_Vulkan_CreateSurface() call.

  If `allocator` is NULL, Vulkan will use the system default allocator. This
  argument is passed directly to Vulkan and isn't used by SDL itself.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Vulkan_GetInstanceExtensions
  sa: SDL_Vulkan_CreateSurface

  </details>

  **C implementation:** [SDL_video.c:6372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6372)

  Source: [SDL_vulkan.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-231) · [LMX adapter: image.lm2:45268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45268) · [SDL_vulkan.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-254) · [LMX adapter: image.lm2:45268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45268)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16b282c6567d0369).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Vulkan](https://en.wikipedia.org/wiki/Vulkan) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Vulkan_DestroySurface](https://wiki.libsdl.org/SDL3/SDL_Vulkan_DestroySurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L10768)

  **Call shape [`eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L10768):**

  ```lm2
  image\gpu\sdl\eglCreateContext(input_dpy input_config input_share_context input_attrib_list)
  ```

  Source: [SDL_egl.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-659) · [LMX adapter: image.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10754) · [eglCreateContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreateContext.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38f1afe03ba3ee35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L12360)

  **Call shape [`eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L12360):**

  ```lm2
  image\gpu\sdl\eglCreateDRMImageMESA(input_dpy input_attrib_list)
  ```

  Source: [SDL_egl.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1945) · [LMX adapter: image.lm2:12353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12353)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edd6adb4012d2b5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12150)

  **Call shape [`eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12150):**

  ```lm2
  image\gpu\sdl\eglCreateFenceSyncNV(input_dpy input_condition input_attrib_list)
  ```

  Source: [SDL_egl.h:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2277) · [LMX adapter: image.lm2:12141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12141) · [egl.xml:1206](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1206)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bb02722c026a8d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L10976)

  **Call shape [`eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L10976):**

  ```lm2
  image\gpu\sdl\eglCreateImage(input_dpy input_ctx input_target input_buffer input_attrib_list)
  ```

  Source: [SDL_egl.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-855) · [LMX adapter: image.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10963) · [egl.xml:1212](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1212)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c22d1c1827bd2c98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10994)

  **Call shape [`eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10994):**

  ```lm2
  image\gpu\sdl\eglCreateImageKHR(input_dpy input_ctx input_target input_buffer input_attrib_list)
  ```

  Source: [SDL_egl.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1062) · [LMX adapter: image.lm2:10981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10981) · [egl.xml:1220](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1220)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8bdced82d567450).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L48950)

  **Call shape [`eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L48950):**

  ```lm2
  image\gpu\sdl\eglCreateNativeClientBufferANDROID(input_attrib_list)
  ```

  Source: [SDL_egl.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1339) · [LMX adapter: image.lm2:48945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48945)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55db9b9fe25014fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L12092)

  **Call shape [`eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L12092):**

  ```lm2
  image\gpu\sdl\eglCreatePbufferFromClientBuffer(input_dpy input_buftype input_buffer input_config input_attrib_list)
  ```

  Source: [SDL_egl.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-753) · [LMX adapter: image.lm2:12076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12076) · [eglCreatePbufferFromClientBuffer.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePbufferFromClientBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9171566abef70749).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L10932)

  **Call shape [`eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L10932):**

  ```lm2
  image\gpu\sdl\eglCreatePbufferSurface(input_dpy input_config input_attrib_list)
  ```

  Source: [SDL_egl.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-660) · [LMX adapter: image.lm2:10921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10921) · [eglCreatePbufferSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePbufferSurface.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_982c62c8700db0d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10784)

  **Call shape [`eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10784):**

  ```lm2
  image\gpu\sdl\eglCreatePixmapSurface(input_dpy input_config input_pixmap input_attrib_list)
  ```

  Source: [SDL_egl.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-661) · [LMX adapter: image.lm2:10773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10773) · [egl.xml:1246](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1246)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b5e8d23736f7b828).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L10946)

  **Call shape [`eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L10946):**

  ```lm2
  image\gpu\sdl\eglCreatePixmapSurfaceHI(input_dpy input_config input_pixmap)
  ```

  Source: [SDL_egl.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1906) · [LMX adapter: image.lm2:10937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10937) · [egl.xml:1253](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1253)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_565790107e0894d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10848)

  **Call shape [`eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10848):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformPixmapSurface(input_dpy input_config input_native_pixmap input_attrib_list)
  ```

  Source: [SDL_egl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-859) · [LMX adapter: image.lm2:10837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10837) · [egl.xml:1259](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1259)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2bfd70533e5b6f87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10881)

  **Call shape [`eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10881):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformPixmapSurfaceEXT(input_dpy input_config input_native_pixmap input_attrib_list)
  ```

  Source: [SDL_egl.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1756) · [LMX adapter: image.lm2:10870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10870) · [egl.xml:1266](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1266)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d8843da2e358674).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10865)

  **Call shape [`eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10865):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformWindowSurface(input_dpy input_config input_native_window input_attrib_list)
  ```

  Source: [SDL_egl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-858) · [LMX adapter: image.lm2:10852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10852) · [eglCreatePlatformWindowSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePlatformWindowSurface.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_371fb568ecc4b1a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10896)

  **Call shape [`eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10896):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformWindowSurfaceEXT(input_dpy input_config input_native_window input_attrib_list)
  ```

  Source: [SDL_egl.h:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1755) · [LMX adapter: image.lm2:10885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10885) · [egl.xml:1280](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1280)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1936c364cfdda89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12312)

  **Call shape [`eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12312):**

  ```lm2
  image\gpu\sdl\eglCreateStreamAttribKHR(input_dpy input_attrib_list)
  ```

  Source: [SDL_egl.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1222) · [LMX adapter: image.lm2:12305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12305)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09ae6b1d0cd8b210).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11111)

  **Call shape [`eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11111):**

  ```lm2
  image\gpu\sdl\eglCreateStreamFromFileDescriptorKHR(input_dpy input_file_descriptor)
  ```

  Source: [SDL_egl.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1255) · [LMX adapter: image.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11104) · [egl.xml:1287](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1287)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c511b3722d6a48f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L12371)

  **Call shape [`eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L12371):**

  ```lm2
  image\gpu\sdl\eglCreateStreamKHR(input_dpy input_attrib_list)
  ```

  Source: [SDL_egl.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1204) · [LMX adapter: image.lm2:12364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa4d0fab086dd3fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L10816)

  **Call shape [`eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L10816):**

  ```lm2
  image\gpu\sdl\eglCreateStreamProducerSurfaceKHR(input_dpy input_config input_stream input_attrib_list)
  ```

  Source: [SDL_egl.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1286) · [LMX adapter: image.lm2:10805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54b527e282a85df0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11452)

  **Call shape [`eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11452):**

  ```lm2
  image\gpu\sdl\eglCreateStreamSyncNV(input_dpy input_stream input_type input_attrib_list)
  ```

  Source: [SDL_egl.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2248) · [LMX adapter: image.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11441) · [egl.xml:1309](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1309)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a24634ec9f080f46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L12122)

  **Call shape [`eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L12122):**

  ```lm2
  image\gpu\sdl\eglCreateSync(input_dpy input_type input_attrib_list)
  ```

  Source: [SDL_egl.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-851) · [LMX adapter: image.lm2:12113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12113) · [egl.xml:1316](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1316)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5175e6615f3c64d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L12136)

  **Call shape [`eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L12136):**

  ```lm2
  image\gpu\sdl\eglCreateSync64KHR(input_dpy input_type input_attrib_list)
  ```

  Source: [SDL_egl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-916) · [LMX adapter: image.lm2:12127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12127) · [egl.xml:1328](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1328)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f8f2ce21d31bf72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12163)

  **Call shape [`eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12163):**

  ```lm2
  image\gpu\sdl\eglCreateSyncKHR(input_dpy input_type input_attrib_list)
  ```

  Source: [SDL_egl.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1008) · [LMX adapter: image.lm2:12154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12154) · [egl.xml:1322](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1322)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad9b89ee930bd333).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L11045)

  **Call shape [`eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L11045):**

  ```lm2
  image\gpu\sdl\eglCreateWaylandBufferFromImageWL(input_dpy input_image)
  ```

  Source: [SDL_egl.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2345) · [LMX adapter: image.lm2:11038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11038)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c62e5603addd6902).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10800)

  **Call shape [`eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10800):**

  ```lm2
  image\gpu\sdl\eglCreateWindowSurface(input_dpy input_config input_win input_attrib_list)
  ```

  Source: [SDL_egl.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-662) · [LMX adapter: image.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10789) · [egl.xml:1335](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e79ffc8635e69698).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L10958)

  **Call shape [`eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L10958):**

  ```lm2
  image\gpu\sdl\eglDestroyContext(input_dpy input_ctx)
  ```

  Source: [SDL_egl.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-663) · [LMX adapter: image.lm2:10951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10951) · [eglDestroyContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglDestroyContext.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30e318bf6ae61d77).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L11022)

  **Call shape [`eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L11022):**

  ```lm2
  image\gpu\sdl\eglDestroyImage(input_dpy input_image)
  ```

  Source: [SDL_egl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-856) · [LMX adapter: image.lm2:11015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11015)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d759ff97f806896).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L11034)

  **Call shape [`eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L11034):**

  ```lm2
  image\gpu\sdl\eglDestroyImageKHR(input_dpy input_image)
  ```

  Source: [SDL_egl.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1063) · [LMX adapter: image.lm2:11027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11027)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0fdb3d25d35cd8d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11229)

  **Call shape [`eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11229):**

  ```lm2
  image\gpu\sdl\eglDestroyStreamKHR(input_dpy input_stream)
  ```

  Source: [SDL_egl.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1205) · [LMX adapter: image.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_936de90d0a0a858f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L11546)

  **Call shape [`eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L11546):**

  ```lm2
  image\gpu\sdl\eglDestroySurface(input_dpy input_surface)
  ```

  Source: [SDL_egl.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-664) · [LMX adapter: image.lm2:11539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11539) · [eglDestroySurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglDestroySurface.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ef122713e1d8dd7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L11921)

  **Call shape [`eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L11921):**

  ```lm2
  image\gpu\sdl\eglDestroySync(input_dpy input_sync)
  ```

  Source: [SDL_egl.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-852) · [LMX adapter: image.lm2:11914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11914)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d3e04820bde60d5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11933)

  **Call shape [`eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11933):**

  ```lm2
  image\gpu\sdl\eglDestroySyncKHR(input_dpy input_sync)
  ```

  Source: [SDL_egl.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1009) · [LMX adapter: image.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1001a3a41255367).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L3139)

  **Call shape [`eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L3139):**

  ```lm2
  image\gpu\sdl\eglDestroySyncNV(input_sync)
  ```

  Source: [SDL_egl.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2278) · [LMX adapter: image.lm2:3134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b56682725dfa050).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L12300)

  **Call shape [`eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L12300):**

  ```lm2
  image\gpu\sdl\eglInitialize(input_dpy input_major input_minor)
  ```

  Source: [SDL_egl.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-672) · [LMX adapter: image.lm2:12291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12291) · [eglInitialize.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglInitialize.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7181ea6ed18121a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L11609)

  **Call shape [`eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L11609):**

  ```lm2
  image\gpu\sdl\eglReleaseTexImage(input_dpy input_surface input_buffer)
  ```

  Source: [SDL_egl.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-706) · [LMX adapter: image.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11593) · [eglReleaseTexImage.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglReleaseTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f8f35d4abaf1e1b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L48070)

  **Call shape [`eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L48070):**

  ```lm2
  image\gpu\sdl\eglReleaseThread()
  ```

  Source: [SDL_egl.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-754) · [LMX adapter: image.lm2:48065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f120cba710f7b22).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11534)

  **Call shape [`eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11534):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerReleaseAttribKHR(input_dpy input_stream input_attrib_list)
  ```

  Source: [SDL_egl.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1226) · [LMX adapter: image.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11511)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c019dadbd54661eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L11253)

  **Call shape [`eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L11253):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerReleaseKHR(input_dpy input_stream)
  ```

  Source: [SDL_egl.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1241) · [LMX adapter: image.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5cffa9378635bbc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L11286)

  **Call shape [`eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L11286):**

  ```lm2
  image\gpu\sdl\eglStreamReleaseImageNV(input_dpy input_stream input_image input_sync)
  ```

  Source: [SDL_egl.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2092) · [LMX adapter: image.lm2:11275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11275)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53230f7e38c893b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-context-present"></a>
### Surfaces and presentation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer`, `window`, `dpy`, `instance`, `physicalDevice` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `surface`, `surf`, `external_win_id`, `external_win_ids`, `external_ref_id` | Presentation surface/window and external IDs connecting them to the window system. |
| `command_buffer`, `queueFamilyIndex`, `present_mode`, `swapchain_composition`, `swapchain_texture` | Command buffer, presentation queue, swapchain mode and acquired frame texture. |
| `swapchain_texture_width`, `swapchain_texture_height` | Output dimensions of the acquired swapchain texture. |
| `interval`, `policy`, `mode`, `time` | Presentation sync interval, update policy/mode or requested presentation time. |
| `rects`, `n_rects`, `numRects`, `box`, `x`, `y`, `z`, `w`, `v`, `window_x`, `window_y` | Update regions and count, or surface-placement coordinates in the window system. |
| `attrib_list`, `window_attributes`, `attribute`, `value`, `readdraw`, `count`, `num_entries` | Surface attributes and values; readdraw selects reading/drawing, while count/num_entries bounds a list. |

- [`image\gpu\AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L45620)

  Acquire a texture to use in presentation.

  **Result:** true on success, false on error; call SDL_GetError() for more
  information.

  **Call shape [`SDL_AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L45620):**

  ```lm2
  image\gpu\sdl\AcquireGPUSwapchainTexture(input_command_buffer input_window input_swapchain_texture input_swapchain_texture_width input_swapchain_texture_height)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When a swapchain texture is acquired on a command buffer, it will
  automatically be submitted for presentation when the command buffer is
  submitted. The swapchain texture should only be referenced by the command
  buffer used to acquire it.

  This function will fill the swapchain texture handle with NULL if too many
  frames are in flight. This is not an error. This NULL pointer should not be
  passed back into SDL. Instead, it should be considered as an indication to
  wait until the swapchain is available.

  If you use this function, it is possible to create a situation where many
  command buffers are allocated while the rendering context waits for the GPU
  to catch up, which will cause memory usage to grow. You should use
  SDL_WaitAndAcquireGPUSwapchainTexture() unless you know what you are doing
  with timing.

  The swapchain texture is managed by the implementation and must not be
  freed by the user. You MUST NOT call this function from any thread other
  than the one that created the window.

  threadsafety: This function should only be called from the thread that
  created the window.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice
  sa: SDL_SubmitGPUCommandBuffer
  sa: SDL_SubmitGPUCommandBufferAndAcquireFence
  sa: SDL_CancelGPUCommandBuffer
  sa: SDL_GetWindowSizeInPixels
  sa: SDL_WaitForGPUSwapchain
  sa: SDL_WaitAndAcquireGPUSwapchainTexture
  sa: SDL_SetGPUAllowedFramesInFlight

  </details>

  **C implementation:** [SDL_gpu.c:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3331)

  Source: [SDL_gpu.h:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4242) · [LMX adapter: image.lm2:45605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45605) · [SDL_gpu.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4290) · [LMX adapter: image.lm2:45605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45605)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_167c46efdcead039).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_AcquireGPUSwapchainTexture](https://wiki.libsdl.org/SDL3/SDL_AcquireGPUSwapchainTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46131)

  Claims a window, creating a swapchain structure for it.

  **Result:** true on success, or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46131):**

  ```lm2
  image\gpu\sdl\ClaimWindowForGPUDevice(input_device input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This must be called before SDL_AcquireGPUSwapchainTexture is called using
  the window. You should only call this function from the thread that created
  the window.

  The swapchain will be created with SDL_GPU_SWAPCHAINCOMPOSITION_SDR and
  SDL_GPU_PRESENTMODE_VSYNC. If you want to have different swapchain
  parameters, you must call SDL_SetGPUSwapchainParameters after claiming the
  window.

  threadsafety: This function should only be called from the thread that
  created the window.

  since: This function is available since SDL 3.2.0.

  sa: SDL_WaitAndAcquireGPUSwapchainTexture
  sa: SDL_ReleaseWindowFromGPUDevice
  sa: SDL_WindowSupportsGPUPresentMode
  sa: SDL_WindowSupportsGPUSwapchainComposition

  </details>

  **C implementation:** [SDL_gpu.c:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3235)

  Source: [SDL_gpu.h:4124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4124) · [LMX adapter: image.lm2:46122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46122) · [SDL_gpu.h:4151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4151) · [LMX adapter: image.lm2:46122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46122)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1aaca0286ed11e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_ClaimWindowForGPUDevice](https://wiki.libsdl.org/SDL3/SDL_ClaimWindowForGPUDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L46118)

  Obtains the texture format of the swapchain for the given window.

  **Result:** the texture format of the swapchain.

  **Call shape [`SDL_GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L46118):**

  ```lm2
  image\gpu\sdl\GetGPUSwapchainTextureFormat(input_device input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that this format can change if the swapchain parameters change.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3315)

  Source: [SDL_gpu.h:4227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4227) · [LMX adapter: image.lm2:46109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46109) · [SDL_gpu.h:4238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4238) · [LMX adapter: image.lm2:46109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9de218b180dcd6f5).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GetGPUSwapchainTextureFormat](https://wiki.libsdl.org/SDL3/SDL_GetGPUSwapchainTextureFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L48833)

  Get the window associated with a renderer.

  **Result:** the window on success or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L48833):**

  ```lm2
  image\gpu\sdl\GetRenderWindow(input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_render.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1344)

  Source: [SDL_render.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-436) · [LMX adapter: image.lm2:48826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48826) · [SDL_render.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-447) · [LMX adapter: image.lm2:48826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48826)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52c331739395bf1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRenderWindow](https://wiki.libsdl.org/SDL3/SDL_GetRenderWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L46804)

  Get a point in render coordinates when given a point in window coordinates.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L46804):**

  ```lm2
  image\gpu\sdl\RenderCoordinatesFromWindow(input_renderer input_window_x input_window_y input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This takes into account several states:

  - The window dimensions.
  - The logical presentation settings (SDL_SetRenderLogicalPresentation)
  - The scale (SDL_SetRenderScale)
  - The viewport (SDL_SetRenderViewport)

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderLogicalPresentation
  sa: SDL_SetRenderScale

  </details>

  **C implementation:** [SDL_render.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3043)

  Source: [SDL_render.h:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1628) · [LMX adapter: image.lm2:46789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46789) · [SDL_render.h:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1653) · [LMX adapter: image.lm2:46789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46789)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f64398f70dac1b18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenderCoordinatesFromWindow](https://wiki.libsdl.org/SDL3/SDL_RenderCoordinatesFromWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L46823)

  Get a point in window coordinates when given a point in render coordinates.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L46823):**

  ```lm2
  image\gpu\sdl\RenderCoordinatesToWindow(input_renderer input_x input_y input_window_x input_window_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This takes into account several states:

  - The window dimensions.
  - The logical presentation settings (SDL_SetRenderLogicalPresentation)
  - The scale (SDL_SetRenderScale)
  - The viewport (SDL_SetRenderViewport)

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderLogicalPresentation
  sa: SDL_SetRenderScale
  sa: SDL_SetRenderViewport

  </details>

  **C implementation:** [SDL_render.c:3074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3074)

  Source: [SDL_render.h:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1655) · [LMX adapter: image.lm2:46808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46808) · [SDL_render.h:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1683) · [LMX adapter: image.lm2:46808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46808)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1772e3b4e4657f6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenderCoordinatesToWindow](https://wiki.libsdl.org/SDL3/SDL_RenderCoordinatesToWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L46213)

  Changes the swapchain parameters for the given claimed window.

  **Result:** true if successful, false on error; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L46213):**

  ```lm2
  image\gpu\sdl\SetGPUSwapchainParameters(input_device input_window input_swapchain_composition input_present_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will fail if the requested present mode or swapchain
  composition are unsupported by the device. Check if the parameters are
  supported via SDL_WindowSupportsGPUPresentMode /
  SDL_WindowSupportsGPUSwapchainComposition prior to calling this function.

  SDL_GPU_PRESENTMODE_VSYNC with SDL_GPU_SWAPCHAINCOMPOSITION_SDR is always
  supported.

  since: This function is available since SDL 3.2.0.

  sa: SDL_WindowSupportsGPUPresentMode
  sa: SDL_WindowSupportsGPUSwapchainComposition

  </details>

  **C implementation:** [SDL_gpu.c:3270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3270)

  Source: [SDL_gpu.h:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4169) · [LMX adapter: image.lm2:46200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46200) · [SDL_gpu.h:4192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4192) · [LMX adapter: image.lm2:46200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46200)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16a4262fd84e55ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_SetGPUSwapchainParameters](https://wiki.libsdl.org/SDL3/SDL_SetGPUSwapchainParameters) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L45263)

  Query support for presentation via a given physical device and queue family.

  **Result:** true if supported, false if unsupported or an error occurred.

  **Call shape [`SDL_Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L45263):**

  ```lm2
  image\gpu\sdl\Vulkan_GetPresentationSupport(input_instance input_physicalDevice input_queueFamilyIndex)
  ```

  <a id="worked-capi_c63d4c01fba76858"></a>
  **LMX example · `SDL_Vulkan_GetPresentationSupport`**

  Record the answer from `Vulkan_GetPresentationSupport` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\Vulkan_GetPresentationSupport(instance physicalDevice queueFamilyIndex)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  The `instance` must have been created with extensions returned by
  SDL_Vulkan_GetInstanceExtensions() enabled.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Vulkan_GetInstanceExtensions

  </details>

  **C implementation:** [SDL_video.c:6381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6381)

  Source: [SDL_vulkan.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-258) · [LMX adapter: image.lm2:45252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45252) · [SDL_vulkan.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-275) · [LMX adapter: image.lm2:45252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45252)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c63d4c01fba76858).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vulkan](https://en.wikipedia.org/wiki/Vulkan) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Vulkan_GetPresentationSupport](https://wiki.libsdl.org/SDL3/SDL_Vulkan_GetPresentationSupport) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L45631)

  Blocks the thread until a swapchain texture is available to be acquired, and then acquires it.

  **Result:** true on success, false on error; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L45631):**

  ```lm2
  image\gpu\sdl\WaitAndAcquireGPUSwapchainTexture(input_command_buffer input_window input_swapchain_texture input_swapchain_texture_width input_swapchain_texture_height)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When a swapchain texture is acquired on a command buffer, it will
  automatically be submitted for presentation when the command buffer is
  submitted. The swapchain texture should only be referenced by the command
  buffer used to acquire it. It is an error to call
  SDL_CancelGPUCommandBuffer() after a swapchain texture is acquired.

  This function can fill the swapchain texture handle with NULL in certain
  cases, for example if the window is minimized. This is not an error. You
  should always make sure to check whether the pointer is NULL before
  actually using it.

  The swapchain texture is managed by the implementation and must not be
  freed by the user. You MUST NOT call this function from any thread other
  than the one that created the window.

  The swapchain texture is write-only and cannot be used as a sampler or for
  another reading operation.

  threadsafety: This function should only be called from the thread that
  created the window.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBuffer
  sa: SDL_SubmitGPUCommandBufferAndAcquireFence
  sa: SDL_AcquireGPUSwapchainTexture

  </details>

  **C implementation:** [SDL_gpu.c:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3384)

  Source: [SDL_gpu.h:4318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4318) · [LMX adapter: image.lm2:45605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45605) · [SDL_gpu.h:4360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4360) · [LMX adapter: image.lm2:45605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45605)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_119c32a498577973).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_WaitAndAcquireGPUSwapchainTexture](https://wiki.libsdl.org/SDL3/SDL_WaitAndAcquireGPUSwapchainTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L46139)

  Blocks the thread until a swapchain texture is available to be acquired.

  **Result:** true on success, false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L46139):**

  ```lm2
  image\gpu\sdl\WaitForGPUSwapchain(input_device input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called from the thread that
  created the window.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AcquireGPUSwapchainTexture
  sa: SDL_WaitAndAcquireGPUSwapchainTexture
  sa: SDL_SetGPUAllowedFramesInFlight

  </details>

  **C implementation:** [SDL_gpu.c:3369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3369)

  Source: [SDL_gpu.h:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4297) · [LMX adapter: image.lm2:46122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46122) · [SDL_gpu.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4314) · [LMX adapter: image.lm2:46122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46122)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9338b756b647821b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_WaitForGPUSwapchain](https://wiki.libsdl.org/SDL3/SDL_WaitForGPUSwapchain) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L46179)

  Determines whether a presentation mode is supported by the window.

  **Result:** true if supported, false if unsupported.

  **Call shape [`SDL_WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L46179):**

  ```lm2
  image\gpu\sdl\WindowSupportsGPUPresentMode(input_device input_window input_present_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The window must be claimed before calling this function.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice

  </details>

  **C implementation:** [SDL_gpu.c:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3213)

  Source: [SDL_gpu.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4105) · [LMX adapter: image.lm2:46168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46168) · [SDL_gpu.h:4119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4119) · [LMX adapter: image.lm2:46168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46168)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f632a4203167f714).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_WindowSupportsGPUPresentMode](https://wiki.libsdl.org/SDL3/SDL_WindowSupportsGPUPresentMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L46195)

  Determines whether a swapchain composition is supported by the window.

  **Result:** true if supported, false if unsupported.

  **Call shape [`SDL_WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L46195):**

  ```lm2
  image\gpu\sdl\WindowSupportsGPUSwapchainComposition(input_device input_window input_swapchain_composition)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The window must be claimed before calling this function.

  Submission/Presentation

  since: This function is available since SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice

  </details>

  **C implementation:** [SDL_gpu.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3191)

  Source: [SDL_gpu.c:3189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3189) · [SDL_gpu.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4086) · [LMX adapter: image.lm2:46184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a57a05983b2c1cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_WindowSupportsGPUSwapchainComposition](https://wiki.libsdl.org/SDL3/SDL_WindowSupportsGPUSwapchainComposition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L3234)

  **Call shape [`eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L3234):**

  ```lm2
  image\gpu\sdl\eglCompositorBindTexWindowEXT(input_external_win_id)
  ```

  Source: [SDL_egl.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1518) · [LMX adapter: image.lm2:3229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3229) · [egl.xml:2018](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2018)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d666df53f68b1961).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12562)

  **Call shape [`eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12562):**

  ```lm2
  image\gpu\sdl\eglCompositorSetWindowAttributesEXT(input_external_win_id input_window_attributes input_num_entries)
  ```

  Source: [SDL_egl.h:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1517) · [LMX adapter: image.lm2:12553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12553) · [egl.xml:2012](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2012)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ad8503a390908cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L12549)

  **Call shape [`eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L12549):**

  ```lm2
  image\gpu\sdl\eglCompositorSetWindowListEXT(input_external_ref_id input_external_win_ids input_num_entries)
  ```

  Source: [SDL_egl.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1516) · [LMX adapter: image.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12540) · [egl.xml:2006](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2006)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb4de40e338b1a7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L3225)

  **Call shape [`eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L3225):**

  ```lm2
  image\gpu\sdl\eglCompositorSwapPolicyEXT(input_external_win_id input_policy)
  ```

  Source: [SDL_egl.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1520) · [LMX adapter: image.lm2:3218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3218) · [egl.xml:2028](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2028)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92ee11db2f261533).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L3256)

  **Call shape [`eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L3256):**

  ```lm2
  image\gpu\sdl\eglGetCurrentSurface(input_readdraw)
  ```

  Source: [SDL_egl.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-668) · [LMX adapter: image.lm2:3251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3251) · [eglGetCurrentSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetCurrentSurface.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c893627e12d17f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11885)

  **Call shape [`eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11885):**

  ```lm2
  image\gpu\sdl\eglLockSurfaceKHR(input_dpy input_surface input_attrib_list)
  ```

  Source: [SDL_egl.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1102) · [LMX adapter: image.lm2:11876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11876)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdd85a00799aad41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L11776)

  **Call shape [`eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L11776):**

  ```lm2
  image\gpu\sdl\eglPresentationTimeANDROID(input_dpy input_surface input_time)
  ```

  Source: [SDL_egl.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1415) · [LMX adapter: image.lm2:11767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11767) · [egl.xml:1583](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1583)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ffb58995c2a714f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L11825)

  **Call shape [`eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L11825):**

  ```lm2
  image\gpu\sdl\eglQueryNativeWindowNV(input_dpy input_surf input_window)
  ```

  Source: [SDL_egl.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2050) · [LMX adapter: image.lm2:11816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11816) · [egl.xml:1703](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1703)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3462df56baf1c063).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L11703)

  **Call shape [`eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L11703):**

  ```lm2
  image\gpu\sdl\eglQuerySurface(input_dpy input_surface input_attribute input_value)
  ```

  Source: [SDL_egl.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-676) · [LMX adapter: image.lm2:11692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11692) · [eglQuerySurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQuerySurface.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba4094ab34627753).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L11687)

  **Call shape [`eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L11687):**

  ```lm2
  image\gpu\sdl\eglQuerySurface64KHR(input_dpy input_surface input_attribute input_value)
  ```

  Source: [SDL_egl.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1116) · [LMX adapter: image.lm2:11676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11676) · [egl.xml:1794](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1794)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b78cd51c515e0b62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L11762)

  **Call shape [`eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L11762):**

  ```lm2
  image\gpu\sdl\eglQuerySurfacePointerANGLE(input_dpy input_surface input_attribute input_value)
  ```

  Source: [SDL_egl.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1439) · [LMX adapter: image.lm2:11751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11751) · [egl.xml:1801](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1801)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70d63d0b9b7ae362).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L11651)

  **Call shape [`eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L11651):**

  ```lm2
  image\gpu\sdl\eglSurfaceAttrib(input_dpy input_surface input_attribute input_value)
  ```

  Source: [SDL_egl.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-707) · [LMX adapter: image.lm2:11640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11640) · [eglSurfaceAttrib.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSurfaceAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_160c83c84fac4f5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L11552)

  **Call shape [`eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L11552):**

  ```lm2
  image\gpu\sdl\eglSwapBuffers(input_dpy input_surface)
  ```

  Source: [SDL_egl.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-677) · [LMX adapter: image.lm2:11539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11539) · [eglSwapBuffers.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSwapBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8747871c1e17ce7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L11719)

  **Call shape [`eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L11719):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersRegion2NOK(input_dpy input_surface input_numRects input_rects)
  ```

  Source: [SDL_egl.h:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1992) · [LMX adapter: image.lm2:11708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11708) · [egl.xml:1946](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1946)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e84e9cad279f4d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L11727)

  **Call shape [`eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L11727):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersRegionNOK(input_dpy input_surface input_numRects input_rects)
  ```

  Source: [SDL_egl.h:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1984) · [LMX adapter: image.lm2:11708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11708) · [egl.xml:1939](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1939)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24692a229e4d3560).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L11901)

  **Call shape [`eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L11901):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersWithDamageEXT(input_dpy input_surface input_rects input_n_rects)
  ```

  Source: [SDL_egl.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1854) · [LMX adapter: image.lm2:11890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11890) · [egl.xml:1925](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1925)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36eec64f2f201c19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L11909)

  **Call shape [`eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L11909):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersWithDamageKHR(input_dpy input_surface input_rects input_n_rects)
  ```

  Source: [SDL_egl.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1299) · [LMX adapter: image.lm2:11890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11890) · [egl.xml:1932](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1932)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f03df279bd2324a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L12176)

  **Call shape [`eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L12176):**

  ```lm2
  image\gpu\sdl\eglSwapInterval(input_dpy input_interval)
  ```

  Source: [SDL_egl.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-708) · [LMX adapter: image.lm2:12168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12168) · [eglSwapInterval.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSwapInterval.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc74160211de13c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11558)

  **Call shape [`eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11558):**

  ```lm2
  image\gpu\sdl\eglUnlockSurfaceKHR(input_dpy input_surface)
  ```

  Source: [SDL_egl.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1103) · [LMX adapter: image.lm2:11539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11539)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b78e2afabd8ad065).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L4419)

  **Call shape [`glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L4419):**

  ```lm2
  image\gpu\sdl\glWindowPos2d(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-742) · [LMX adapter: image.lm2:4412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4412) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af9d1d86483c02dd).

  **Further reading:** [DevDocs: glWindowPos2d](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L4425)

  **Call shape [`glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L4425):**

  ```lm2
  image\gpu\sdl\glWindowPos2dARB(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5218) · [LMX adapter: image.lm2:4412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4412) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b6bd85ad9357dbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L4431)

  **Call shape [`glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L4431):**

  ```lm2
  image\gpu\sdl\glWindowPos2dMESA(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:9746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9746) · [LMX adapter: image.lm2:4412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4412) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db0bca9f7238e68b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L49183)

  **Call shape [`glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L49183):**

  ```lm2
  image\gpu\sdl\glWindowPos2dv(input_v)
  ```

  Source: [SDL_opengl_glext.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-743) · [LMX adapter: image.lm2:49157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49157) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ace40d6f646bb5bc).

  **Further reading:** [DevDocs: glWindowPos2dv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L49189)

  **Call shape [`glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L49189):**

  ```lm2
  image\gpu\sdl\glWindowPos2dvARB(input_v)
  ```

  Source: [SDL_opengl_glext.h:5219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5219) · [LMX adapter: image.lm2:49157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49157) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0b0378399ed71b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49195)

  **Call shape [`glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49195):**

  ```lm2
  image\gpu\sdl\glWindowPos2dvMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9747) · [LMX adapter: image.lm2:49157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49157) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5460cb40d831be5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L6695)

  **Call shape [`glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L6695):**

  ```lm2
  image\gpu\sdl\glWindowPos2f(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-744) · [LMX adapter: image.lm2:6688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6688) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02952d612169e92e).

  **Further reading:** [DevDocs: glWindowPos2f](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L6701)

  **Call shape [`glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L6701):**

  ```lm2
  image\gpu\sdl\glWindowPos2fARB(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5220) · [LMX adapter: image.lm2:6688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6688) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_846f27cfb95cc6fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L6707)

  **Call shape [`glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L6707):**

  ```lm2
  image\gpu\sdl\glWindowPos2fMESA(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:9748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9748) · [LMX adapter: image.lm2:6688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6688) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1b2f2faf058d058).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L49650)

  **Call shape [`glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L49650):**

  ```lm2
  image\gpu\sdl\glWindowPos2fv(input_v)
  ```

  Source: [SDL_opengl_glext.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-745) · [LMX adapter: image.lm2:49624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49624) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_450e592010a2e50b).

  **Further reading:** [DevDocs: glWindowPos2fv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L49656)

  **Call shape [`glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L49656):**

  ```lm2
  image\gpu\sdl\glWindowPos2fvARB(input_v)
  ```

  Source: [SDL_opengl_glext.h:5221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5221) · [LMX adapter: image.lm2:49624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49624) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_039af14ffa71c585).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L49662)

  **Call shape [`glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L49662):**

  ```lm2
  image\gpu\sdl\glWindowPos2fvMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9749) · [LMX adapter: image.lm2:49624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49624) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53165858bc9d64f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L7467)

  **Call shape [`glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L7467):**

  ```lm2
  image\gpu\sdl\glWindowPos2i(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-746) · [LMX adapter: image.lm2:7460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7460) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_902ee04c0b1dda2b).

  **Further reading:** [DevDocs: glWindowPos2i](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L7473)

  **Call shape [`glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L7473):**

  ```lm2
  image\gpu\sdl\glWindowPos2iARB(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5222) · [LMX adapter: image.lm2:7460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7460) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3e5b0c5852feeee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L7479)

  **Call shape [`glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L7479):**

  ```lm2
  image\gpu\sdl\glWindowPos2iMESA(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:9750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9750) · [LMX adapter: image.lm2:7460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7460) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_345a92efb0811fd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L49906)

  **Call shape [`glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L49906):**

  ```lm2
  image\gpu\sdl\glWindowPos2iv(input_v)
  ```

  Source: [SDL_opengl_glext.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-747) · [LMX adapter: image.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49880) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_558d646701edb072).

  **Further reading:** [DevDocs: glWindowPos2iv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L49912)

  **Call shape [`glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L49912):**

  ```lm2
  image\gpu\sdl\glWindowPos2ivARB(input_v)
  ```

  Source: [SDL_opengl_glext.h:5223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5223) · [LMX adapter: image.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49880) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa4a6b779ba58077).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L49918)

  **Call shape [`glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L49918):**

  ```lm2
  image\gpu\sdl\glWindowPos2ivMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9751) · [LMX adapter: image.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49880) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b4e0e46fe7f09e7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L7831)

  **Call shape [`glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L7831):**

  ```lm2
  image\gpu\sdl\glWindowPos2s(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-748) · [LMX adapter: image.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7824) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ba0e9f83c3ac70b).

  **Further reading:** [DevDocs: glWindowPos2s](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L7837)

  **Call shape [`glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L7837):**

  ```lm2
  image\gpu\sdl\glWindowPos2sARB(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5224) · [LMX adapter: image.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7824) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf6b11f49c18389e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L7843)

  **Call shape [`glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L7843):**

  ```lm2
  image\gpu\sdl\glWindowPos2sMESA(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:9752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9752) · [LMX adapter: image.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7824) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c77f9bebff0c405d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L50075)

  **Call shape [`glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L50075):**

  ```lm2
  image\gpu\sdl\glWindowPos2sv(input_v)
  ```

  Source: [SDL_opengl_glext.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-749) · [LMX adapter: image.lm2:50049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50049) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f120445fe018e017).

  **Further reading:** [DevDocs: glWindowPos2sv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L50081)

  **Call shape [`glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L50081):**

  ```lm2
  image\gpu\sdl\glWindowPos2svARB(input_v)
  ```

  Source: [SDL_opengl_glext.h:5225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5225) · [LMX adapter: image.lm2:50049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50049) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c366c909f7046907).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L50087)

  **Call shape [`glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L50087):**

  ```lm2
  image\gpu\sdl\glWindowPos2svMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9753) · [LMX adapter: image.lm2:50049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50049) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70a1ead431ea2bf4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L4463)

  **Call shape [`glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L4463):**

  ```lm2
  image\gpu\sdl\glWindowPos3d(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-750) · [LMX adapter: image.lm2:4454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4454) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96e8c778a512b3f5).

  **Further reading:** [DevDocs: glWindowPos3d](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L4470)

  **Call shape [`glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L4470):**

  ```lm2
  image\gpu\sdl\glWindowPos3dARB(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5226) · [LMX adapter: image.lm2:4454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4454) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97d5e34e34a344f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L4477)

  **Call shape [`glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L4477):**

  ```lm2
  image\gpu\sdl\glWindowPos3dMESA(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:9754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9754) · [LMX adapter: image.lm2:4454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4454) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1195c5702351856).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L49201)

  **Call shape [`glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L49201):**

  ```lm2
  image\gpu\sdl\glWindowPos3dv(input_v)
  ```

  Source: [SDL_opengl_glext.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-751) · [LMX adapter: image.lm2:49157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49157) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90160f55433b0666).

  **Further reading:** [DevDocs: glWindowPos3dv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L49207)

  **Call shape [`glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L49207):**

  ```lm2
  image\gpu\sdl\glWindowPos3dvARB(input_v)
  ```

  Source: [SDL_opengl_glext.h:5227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5227) · [LMX adapter: image.lm2:49157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49157) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c3c9c32eab0dd7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49213)

  **Call shape [`glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49213):**

  ```lm2
  image\gpu\sdl\glWindowPos3dvMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9755) · [LMX adapter: image.lm2:49157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49157) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70fe03361e5462cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L6739)

  **Call shape [`glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L6739):**

  ```lm2
  image\gpu\sdl\glWindowPos3f(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-752) · [LMX adapter: image.lm2:6730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6730) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37a324de5c924af8).

  **Further reading:** [DevDocs: glWindowPos3f](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L6746)

  **Call shape [`glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L6746):**

  ```lm2
  image\gpu\sdl\glWindowPos3fARB(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5228) · [LMX adapter: image.lm2:6730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6730) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8b9120b36b66873).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L6753)

  **Call shape [`glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L6753):**

  ```lm2
  image\gpu\sdl\glWindowPos3fMESA(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:9756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9756) · [LMX adapter: image.lm2:6730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6730) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23d5c56b1aad73df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L49668)

  **Call shape [`glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L49668):**

  ```lm2
  image\gpu\sdl\glWindowPos3fv(input_v)
  ```

  Source: [SDL_opengl_glext.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-753) · [LMX adapter: image.lm2:49624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49624) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44dab9b7eecac233).

  **Further reading:** [DevDocs: glWindowPos3fv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L49674)

  **Call shape [`glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L49674):**

  ```lm2
  image\gpu\sdl\glWindowPos3fvARB(input_v)
  ```

  Source: [SDL_opengl_glext.h:5229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5229) · [LMX adapter: image.lm2:49624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49624) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf8b3cabfa664709).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L49680)

  **Call shape [`glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L49680):**

  ```lm2
  image\gpu\sdl\glWindowPos3fvMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9757) · [LMX adapter: image.lm2:49624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49624) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f292029fbfdcbd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L7511)

  **Call shape [`glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L7511):**

  ```lm2
  image\gpu\sdl\glWindowPos3i(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-754) · [LMX adapter: image.lm2:7502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7502) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e30bdab71f4ab56).

  **Further reading:** [DevDocs: glWindowPos3i](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L7518)

  **Call shape [`glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L7518):**

  ```lm2
  image\gpu\sdl\glWindowPos3iARB(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5230) · [LMX adapter: image.lm2:7502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7502) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c18f88d098da870).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L7525)

  **Call shape [`glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L7525):**

  ```lm2
  image\gpu\sdl\glWindowPos3iMESA(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:9758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9758) · [LMX adapter: image.lm2:7502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7502) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b5a4e69552e366f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L49924)

  **Call shape [`glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L49924):**

  ```lm2
  image\gpu\sdl\glWindowPos3iv(input_v)
  ```

  Source: [SDL_opengl_glext.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-755) · [LMX adapter: image.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49880) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8654ba83bae63f08).

  **Further reading:** [DevDocs: glWindowPos3iv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L49930)

  **Call shape [`glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L49930):**

  ```lm2
  image\gpu\sdl\glWindowPos3ivARB(input_v)
  ```

  Source: [SDL_opengl_glext.h:5231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5231) · [LMX adapter: image.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49880) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efd0bdf137f84726).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L49936)

  **Call shape [`glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L49936):**

  ```lm2
  image\gpu\sdl\glWindowPos3ivMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9759) · [LMX adapter: image.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49880) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a01c5b81a7f8929a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L7875)

  **Call shape [`glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L7875):**

  ```lm2
  image\gpu\sdl\glWindowPos3s(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-756) · [LMX adapter: image.lm2:7866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7866) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c72e4ca3a47bd11).

  **Further reading:** [DevDocs: glWindowPos3s](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L7882)

  **Call shape [`glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L7882):**

  ```lm2
  image\gpu\sdl\glWindowPos3sARB(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5232) · [LMX adapter: image.lm2:7866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7866) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bf3ad50b0bb4920).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L7889)

  **Call shape [`glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L7889):**

  ```lm2
  image\gpu\sdl\glWindowPos3sMESA(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:9760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9760) · [LMX adapter: image.lm2:7866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7866) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe64270083d72eac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L50093)

  **Call shape [`glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L50093):**

  ```lm2
  image\gpu\sdl\glWindowPos3sv(input_v)
  ```

  Source: [SDL_opengl_glext.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-757) · [LMX adapter: image.lm2:50049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50049) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d153fb7dbacfa8bd).

  **Further reading:** [DevDocs: glWindowPos3sv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L50099)

  **Call shape [`glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L50099):**

  ```lm2
  image\gpu\sdl\glWindowPos3svARB(input_v)
  ```

  Source: [SDL_opengl_glext.h:5233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5233) · [LMX adapter: image.lm2:50049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50049) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64eea527d6605257).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L50105)

  **Call shape [`glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L50105):**

  ```lm2
  image\gpu\sdl\glWindowPos3svMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9761) · [LMX adapter: image.lm2:50049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50049) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d74f39cca44b5ff6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L4529)

  **Call shape [`glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L4529):**

  ```lm2
  image\gpu\sdl\glWindowPos4dMESA(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:9762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9762) · [LMX adapter: image.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4518) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9c0b7a10c4c8f89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49218)

  **Call shape [`glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49218):**

  ```lm2
  image\gpu\sdl\glWindowPos4dvMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9763) · [LMX adapter: image.lm2:49157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49157) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eeaef94130e75ac6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L6805)

  **Call shape [`glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L6805):**

  ```lm2
  image\gpu\sdl\glWindowPos4fMESA(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:9764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9764) · [LMX adapter: image.lm2:6794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38273e95e9c9e1c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L49685)

  **Call shape [`glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L49685):**

  ```lm2
  image\gpu\sdl\glWindowPos4fvMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9765) · [LMX adapter: image.lm2:49624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49624) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17b0ca8b39600851).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L7563)

  **Call shape [`glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L7563):**

  ```lm2
  image\gpu\sdl\glWindowPos4iMESA(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:9766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9766) · [LMX adapter: image.lm2:7552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7552) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e3f3e435c0e1d3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L49941)

  **Call shape [`glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L49941):**

  ```lm2
  image\gpu\sdl\glWindowPos4ivMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9767) · [LMX adapter: image.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49880) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d482c19d1246cde4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L7927)

  **Call shape [`glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L7927):**

  ```lm2
  image\gpu\sdl\glWindowPos4sMESA(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:9768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9768) · [LMX adapter: image.lm2:7916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7916) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ee7731d9b195fc8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L50110)

  **Call shape [`glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L50110):**

  ```lm2
  image\gpu\sdl\glWindowPos4svMESA(input_v)
  ```

  Source: [SDL_opengl_glext.h:9769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9769) · [LMX adapter: image.lm2:50049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50049) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2fce9def3eb6e48e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L23183)

  **Call shape [`glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L23183):**

  ```lm2
  image\gpu\sdl\glWindowRectanglesEXT(input_mode input_count input_box)
  ```

  Source: [SDL_opengl_glext.h:9375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9375) · [LMX adapter: image.lm2:23174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23174) · [gl.xml:29681](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29681)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_374453245da453b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L58325)

  acquire swapchain info for the next swapchain render pass, call exactly once per frame

  **Call shape [`sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L58325):**

  ```lm2
  image\gpu\sokol\sapp_acquire_swapchain()
  ```

  **Implementation in header:** [sokol_app.h:15066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15066) · [LMX adapter: image.lm2:58319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58319)

  Source: [sokol_app.h:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2200) · [LMX adapter: image.lm2:58319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58319) · [sokol_app.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2201) · [LMX adapter: image.lm2:58319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58319)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ea5fcb05c0ab645d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2201 (sokol: sapp_acquire_swapchain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2201) · [LMX adapter: image.lm2:58319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58319)

- [`image\gpu\sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L57980)

  Android: get native window handle

  **Call shape [`sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L57980):**

  ```lm2
  image\gpu\sokol\sapp_android_get_native_window()
  ```

  **Implementation in header:** [sokol_app.h:15231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15231) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_app.h:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2318) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_app.h:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2319) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1caa34253c77e7de).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2319 (sokol: sapp_android_get_native_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2319) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

- [`image\gpu\sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L57986)

  D3D11: get pointer to IDXGISwapChain object

  **Call shape [`sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L57986):**

  ```lm2
  image\gpu\sokol\sapp_d3d11_get_swap_chain()
  ```

  **Implementation in header:** [sokol_app.h:15161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15161) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_app.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2298) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_app.h:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2299) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_56db0f47188acfa0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2299 (sokol: sapp_d3d11_get_swap_chain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2299) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

- [`image\gpu\sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L58004)

  iOS: get bridged pointer to iOS UIWindow

  **Call shape [`sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L58004):**

  ```lm2
  image\gpu\sokol\sapp_ios_get_window()
  ```

  **Implementation in header:** [sokol_app.h:15151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15151) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_app.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2295) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_app.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2296) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c6812a963cca1085).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2296 (sokol: sapp_ios_get_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2296) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

- [`image\gpu\sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L58219)

  query fullscreen mode

  **Call shape [`sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L58219):**

  ```lm2
  image\gpu\sokol\sapp_is_fullscreen()
  ```

  **Implementation in header:** [sokol_app.h:14753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14753) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  Source: [sokol_app.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2227) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201) · [sokol_app.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2228) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a8952dcd462fe061).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2228 (sokol: sapp_is_fullscreen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2228) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

- [`image\gpu\sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L58010)

  macOS: get bridged pointer to macOS NSWindow

  **Call shape [`sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L58010):**

  ```lm2
  image\gpu\sokol\sapp_macos_get_window()
  ```

  **Implementation in header:** [sokol_app.h:15141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15141) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_app.h:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2293) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_app.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2294) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_cb8db6d5b7fc4ce9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2294 (sokol: sapp_macos_get_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2294) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

<a id="family-context-binding"></a>
### Current contexts and native handles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer`, `dpy`, `display` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `ctx`, `draw`, `read`, `surface`, `surf`, `pixmap`, `native_display`, `config`, `configs`, `config_size`, `num_config` | Context and read/draw surfaces; config/configs is one configuration or an output array with capacity and returned count. |
| `api`, `platform`, `attrib_list`, `context_attributes`, `attribute`, `desc` | Selected API/platform and context or native-query attributes. |
| `image`, `pImage`, `view`, `buffer`, `handle`, `object`, `objectType`, `name`, `names`, `target` | Native resource, type and name; pImage receives an image. |
| `devices`, `max_devices`, `num_devices`, `layers`, `max_layers`, `num_layers`, `ports`, `max_ports`, `num_ports` | Output arrays of devices, layers or ports, their capacities and returned counts. |
| `formats`, `max_formats`, `num_formats`, `modifiers`, `max_modifiers`, `num_modifiers`, `fourcc`, `external_only` | Supported formats and storage modifiers. Arrays have capacities/counts; external_only reports restriction to external images. |
| `fds`, `num_planes`, `strides`, `offsets`, `stride`, `offset`, `width`, `height` | Image-plane descriptors, count, row strides/offsets in bytes and image dimensions. |
| `rates`, `rate_size`, `num_rates`, `numerator`, `denominator` | Refresh rates: an array with capacity/count, or numerator/denominator fraction. |
| `frameId`, `timestamp`, `timestamps`, `numTimestamps`, `timeout` | Frame ID, requested timestamps and wait limit. The selected EGL method defines timeout units. |
| `sync`, `stream`, `wait_semaphore`, `signal_semaphore`, `wait_stage_mask` | Sync object/stream and wait/signal semaphores; the mask selects GPU stages waiting on the semaphore. |
| `external_ref_id`, `external_ref_ids`, `external_win_id`, `display_id` | External window-system resource IDs. |
| `get`, `set`, `callback`, `data`, `event`, `flags`, `mode`, `engine`, `aux` | Integration callbacks, application data/event and selected interchange flags/mode. |
| `cursor`, `procname`, `path`, `label`, `layer`, `port`, `format`, `value`, `values`, `size`, `max_size`, `count`, `n`, `num_entries`, `n_rects`, `rects`, `x`, `y` | Cursor, native function/object name or path; property queries take a selector and output storage, and lists include capacity/count. |

- [`image\gpu\AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L46660)

  Add a set of synchronization semaphores for the current frame.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L46660):**

  ```lm2
  image\gpu\sdl\AddVulkanRenderSemaphores(input_renderer input_wait_stage_mask input_wait_semaphore input_signal_semaphore)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The Vulkan renderer will wait for `wait_semaphore` before submitting
  rendering commands and signal `signal_semaphore` after rendering commands
  are complete for this frame.

  This should be called each frame that you want semaphore synchronization.
  The Vulkan renderer may have multiple frames in flight on the GPU, so you
  should have multiple semaphores that are used for synchronization. Querying
  SDL_PROP_RENDERER_VULKAN_SWAPCHAIN_IMAGE_COUNT_NUMBER will give you the
  maximum number of semaphores you'll need.

  threadsafety: It is **NOT** safe to call this function from two threads at
  once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_render.c:5757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5757)

  Source: [SDL_render.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2731) · [LMX adapter: image.lm2:46646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46646) · [SDL_render.h:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2759) · [LMX adapter: image.lm2:46646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46646)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff85759048bc7c25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AddVulkanRenderSemaphores](https://wiki.libsdl.org/SDL3/SDL_AddVulkanRenderSemaphores) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L48792)

  Get the Metal command encoder for the current frame.

  **Result:** an `id<MTLRenderCommandEncoder>` on success, or NULL if the
  renderer isn't a Metal renderer or there was an error.

  **Call shape [`SDL_GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L48792):**

  ```lm2
  image\gpu\sdl\GetRenderMetalCommandEncoder(input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns `void *`, so SDL doesn't have to include Metal's
  headers, but it can be safely cast to an `id<MTLRenderCommandEncoder>`.

  This will return NULL if Metal refuses to give SDL a drawable to render to,
  which might happen if the window is hidden/minimized/offscreen. This
  doesn't apply to command encoders for render targets, just the window's
  backbuffer. Check your return values!

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderMetalLayer

  </details>

  **C implementation:** [SDL_render.c:5746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5746)

  Source: [SDL_render.h:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2707) · [LMX adapter: image.lm2:48784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48784) · [SDL_render.h:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2728) · [LMX adapter: image.lm2:48784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e31d5e05cd17a2fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRenderMetalCommandEncoder](https://wiki.libsdl.org/SDL3/SDL_GetRenderMetalCommandEncoder) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L48799)

  Get the CAMetalLayer associated with the given Metal renderer.

  **Result:** a `CAMetalLayer *` on success, or NULL if the renderer isn't a
  Metal renderer.

  **Call shape [`SDL_GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L48799):**

  ```lm2
  image\gpu\sdl\GetRenderMetalLayer(input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns `void *`, so SDL doesn't have to include Metal's
  headers, but it can be safely cast to a `CAMetalLayer *`.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderMetalCommandEncoder

  </details>

  **C implementation:** [SDL_render.c:5735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5735)

  Source: [SDL_render.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2689) · [LMX adapter: image.lm2:48784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48784) · [SDL_render.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2705) · [LMX adapter: image.lm2:48784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69a13b30f640408d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRenderMetalLayer](https://wiki.libsdl.org/SDL3/SDL_GetRenderMetalLayer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L10321)

  Get a pointer to the backing CAMetalLayer for the given view.

  **Result:** a pointer.

  **Call shape [`SDL_Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L10321):**

  ```lm2
  image\gpu\sdl\Metal_GetLayer(input_view)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:6443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6443)

  Source: [SDL_metal.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=en#line-93) · [LMX adapter: image.lm2:10314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10314) · [SDL_metal.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=en#line-103) · [LMX adapter: image.lm2:10314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ff9d1a675b80aa5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Metal_GetLayer](https://wiki.libsdl.org/SDL3/SDL_Metal_GetLayer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L48940)

  Get the Vulkan instance extensions needed for vkCreateInstance.

  **Result:** an array of extension name strings on success, NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L48940):**

  ```lm2
  image\gpu\sdl\Vulkan_GetInstanceExtensions(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called after either calling SDL_Vulkan_LoadLibrary() or
  creating an SDL_Window with the `SDL_WINDOW_VULKAN` flag.

  On return, the variable pointed to by `count` will be set to the number of
  elements returned, suitable for using with
  VkInstanceCreateInfo::enabledExtensionCount, and the returned array can be
  used with VkInstanceCreateInfo::ppEnabledExtensionNames, for calling
  Vulkan's vkCreateInstance API.

  You should not free the returned array; it is owned by SDL.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Vulkan_CreateSurface

  </details>

  **C implementation:** [SDL_video.c:6327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6327)

  Source: [SDL_vulkan.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-178) · [LMX adapter: image.lm2:48932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48932) · [SDL_vulkan.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-200) · [LMX adapter: image.lm2:48932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48932)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da331fce399f40c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vulkan](https://en.wikipedia.org/wiki/Vulkan) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Vulkan_GetInstanceExtensions](https://wiki.libsdl.org/SDL3/SDL_Vulkan_GetInstanceExtensions) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L48469)

  Get the address of the `vkGetInstanceProcAddr` function.

  **Result:** the function pointer for `vkGetInstanceProcAddr` or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L48469):**

  ```lm2
  image\gpu\sdl\Vulkan_GetVkGetInstanceProcAddr()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called after either calling SDL_Vulkan_LoadLibrary() or
  creating an SDL_Window with the `SDL_WINDOW_VULKAN` flag.

  The actual type of the returned function pointer is
  PFN_vkGetInstanceProcAddr, but that isn't available because the Vulkan
  headers are not included here. You should cast the return value of this
  function to that type, e.g.

  `vkGetInstanceProcAddr =
  (PFN_vkGetInstanceProcAddr)SDL_Vulkan_GetVkGetInstanceProcAddr();`

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:6298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6298)

  Source: [SDL_vulkan.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-135) · [LMX adapter: image.lm2:48461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48461) · [SDL_vulkan.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-154) · [LMX adapter: image.lm2:48461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5feaaa2a1cf5798).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vulkan](https://en.wikipedia.org/wiki/Vulkan) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Vulkan_GetVkGetInstanceProcAddr](https://wiki.libsdl.org/SDL3/SDL_Vulkan_GetVkGetInstanceProcAddr) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L10653)

  Dynamically load the Vulkan loader library.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L10653):**

  ```lm2
  image\gpu\sdl\Vulkan_LoadLibrary(input_path)
  ```

  <a id="worked-capi_13a030c667f565b5"></a>
  **LMX example · `SDL_Vulkan_LoadLibrary`**

  Record the answer from `Vulkan_LoadLibrary` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\Vulkan_LoadLibrary(path)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This should be called after initializing the video driver, but before
  creating any Vulkan windows. If no Vulkan loader library is loaded, the
  default library will be loaded upon creation of the first Vulkan window.

  SDL keeps a counter of how many times this function has been successfully
  called, so it is safe to call this function multiple times, so long as it
  is eventually paired with an equivalent number of calls to
  SDL_Vulkan_UnloadLibrary. The `path` argument is ignored unless there is no
  library currently loaded, and and the library isn't actually unloaded until
  there have been an equivalent number of calls to SDL_Vulkan_UnloadLibrary.

  It is fairly common for Vulkan applications to link with libvulkan instead
  of explicitly loading it at run time. This will work with SDL provided the
  application links to a dynamic library and both it and SDL use the same
  search path.

  If you specify a non-NULL `path`, an application should retrieve all of the
  Vulkan functions it uses from the dynamic library using
  SDL_Vulkan_GetVkGetInstanceProcAddr unless you can guarantee `path` points
  to the same vulkan loader library the application linked to.

  On Apple devices, if `path` is NULL, SDL will attempt to find the
  `vkGetInstanceProcAddr` address within all the Mach-O images of the current
  process. This is because it is fairly common for Vulkan applications to
  link with libvulkan (and historically MoltenVK was provided as a static
  library). If it is not found, on macOS, SDL will attempt to load
  `vulkan.framework/vulkan`, `libvulkan.1.dylib`,
  `MoltenVK.framework/MoltenVK`, and `libMoltenVK.dylib`, in that order. On
  iOS, SDL will attempt to load `libMoltenVK.dylib`. Applications using a
  dynamic framework or .dylib must ensure it is included in its application
  bundle.

  On non-Apple devices, application linking with a static libvulkan is not
  supported. Either do not link to the Vulkan loader or link to a dynamic
  library version.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Vulkan_GetVkGetInstanceProcAddr
  sa: SDL_Vulkan_UnloadLibrary

  </details>

  **C implementation:** [SDL_video.c:6274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6274)

  Source: [SDL_vulkan.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-83) · [LMX adapter: image.lm2:10646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10646) · [SDL_vulkan.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-133) · [LMX adapter: image.lm2:10646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10646)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13a030c667f565b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vulkan](https://en.wikipedia.org/wiki/Vulkan) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Vulkan_LoadLibrary](https://wiki.libsdl.org/SDL3/SDL_Vulkan_LoadLibrary) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L48494)

  Unload the Vulkan library previously loaded by SDL_Vulkan_LoadLibrary().

  **Call shape [`SDL_Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L48494):**

  ```lm2
  image\gpu\sdl\Vulkan_UnloadLibrary()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL keeps a counter of how many times this function has been called, so it
  is safe to call this function multiple times, so long as it is paired with
  an equivalent number of calls to SDL_Vulkan_LoadLibrary. The library isn't
  actually unloaded until there have been an equivalent number of calls to
  SDL_Vulkan_UnloadLibrary.

  Once the library has actually been unloaded, if any Vulkan instances
  remain, they will likely crash the program. Clean up any existing Vulkan
  resources, and destroy appropriate windows, renderers and GPU devices
  before calling this function.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Vulkan_LoadLibrary

  </details>

  **C implementation:** [SDL_video.c:6311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6311)

  Source: [SDL_vulkan.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-156) · [LMX adapter: image.lm2:48489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48489) · [SDL_vulkan.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=en#line-176) · [LMX adapter: image.lm2:48489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48489)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c06199c5d4f35b81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vulkan](https://en.wikipedia.org/wiki/Vulkan) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Vulkan_UnloadLibrary](https://wiki.libsdl.org/SDL3/SDL_Vulkan_UnloadLibrary) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L3194)

  **Call shape [`eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L3194):**

  ```lm2
  image\gpu\sdl\eglBindAPI(input_api)
  ```

  Source: [SDL_egl.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-751) · [LMX adapter: image.lm2:3189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3189) · [eglBindAPI.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglBindAPI.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02ff8a4d25b10983).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L11602)

  **Call shape [`eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L11602):**

  ```lm2
  image\gpu\sdl\eglBindTexImage(input_dpy input_surface input_buffer)
  ```

  Source: [SDL_egl.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-705) · [LMX adapter: image.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11593) · [eglBindTexImage.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglBindTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acdd6a7035213800).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12405)

  **Call shape [`eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12405):**

  ```lm2
  image\gpu\sdl\eglBindWaylandDisplayWL(input_dpy input_display)
  ```

  Source: [SDL_egl.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2333) · [LMX adapter: image.lm2:12398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12398) · [egl.xml:2033](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2033)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28e82c32f1599d79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L12393)

  **Call shape [`eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L12393):**

  ```lm2
  image\gpu\sdl\eglChooseConfig(input_dpy input_attrib_list input_configs input_config_size input_num_config)
  ```

  Source: [SDL_egl.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-657) · [LMX adapter: image.lm2:12376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12376) · [eglChooseConfig.xml:55](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglChooseConfig.xml#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8b67e40ca8786a7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12064)

  **Call shape [`eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12064):**

  ```lm2
  image\gpu\sdl\eglClientSignalSyncEXT(input_dpy input_sync input_attrib_list)
  ```

  Source: [SDL_egl.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1496) · [LMX adapter: image.lm2:12055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12055)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cf1637caff23144).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L12034)

  **Call shape [`eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L12034):**

  ```lm2
  image\gpu\sdl\eglClientWaitSync(input_dpy input_sync input_flags input_timeout)
  ```

  Source: [SDL_egl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-853) · [LMX adapter: image.lm2:12023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12023) · [egl.xml:1167](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1167)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_99d9b2d8d7cf793d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11988)

  **Call shape [`eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11988):**

  ```lm2
  image\gpu\sdl\eglClientWaitSyncKHR(input_dpy input_sync input_flags input_timeout)
  ```

  Source: [SDL_egl.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1010) · [LMX adapter: image.lm2:11977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11977) · [egl.xml:1174](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73e4648a7988e49d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12453)

  **Call shape [`eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12453):**

  ```lm2
  image\gpu\sdl\eglClientWaitSyncNV(input_sync input_flags input_timeout)
  ```

  Source: [SDL_egl.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2280) · [LMX adapter: image.lm2:12444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12444) · [egl.xml:1182](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1182)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3640ea2667cd59d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12536)

  **Call shape [`eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12536):**

  ```lm2
  image\gpu\sdl\eglCompositorSetContextAttributesEXT(input_external_ref_id input_context_attributes input_num_entries)
  ```

  Source: [SDL_egl.h:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1515) · [LMX adapter: image.lm2:12526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12526) · [egl.xml:2000](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2000)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e66565d37613f046).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L47843)

  **Call shape [`eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L47843):**

  ```lm2
  image\gpu\sdl\eglCompositorSetContextListEXT(input_external_ref_ids input_num_entries)
  ```

  Source: [SDL_egl.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1514) · [LMX adapter: image.lm2:47836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47836) · [egl.xml:1995](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1995)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2cfdd9b639b12574).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L3247)

  **Call shape [`eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L3247):**

  ```lm2
  image\gpu\sdl\eglCompositorSetSizeEXT(input_external_win_id input_width input_height)
  ```

  Source: [SDL_egl.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1519) · [LMX adapter: image.lm2:3238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3238) · [egl.xml:2022](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2022)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24b4406c7edf4399).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L11572)

  **Call shape [`eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L11572):**

  ```lm2
  image\gpu\sdl\eglCopyBuffers(input_dpy input_surface input_target)
  ```

  Source: [SDL_egl.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-658) · [LMX adapter: image.lm2:11563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11563)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c37e95e2b34b0d90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L10705)

  **Call shape [`eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L10705):**

  ```lm2
  image\gpu\sdl\eglDebugMessageControlKHR(input_callback input_attrib_list)
  ```

  Source: [SDL_egl.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-981) · [LMX adapter: image.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10698) · [egl.xml:1342](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1342)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98571b849c3c91b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L11944)

  **Call shape [`eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L11944):**

  ```lm2
  image\gpu\sdl\eglDupNativeFenceFDANDROID(input_dpy input_sync)
  ```

  Source: [SDL_egl.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1407) · [LMX adapter: image.lm2:11937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11937)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f7cd0661362d713).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11081)

  **Call shape [`eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11081):**

  ```lm2
  image\gpu\sdl\eglExportDMABUFImageMESA(input_dpy input_image input_fds input_strides input_offsets)
  ```

  Source: [SDL_egl.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1956) · [LMX adapter: image.lm2:11068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11068) · [egl.xml:1393](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1393)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_352ca68283566aa5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L11099)

  **Call shape [`eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L11099):**

  ```lm2
  image\gpu\sdl\eglExportDMABUFImageQueryMESA(input_dpy input_image input_fourcc input_num_planes input_modifiers)
  ```

  Source: [SDL_egl.h:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1955) · [LMX adapter: image.lm2:11086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11086) · [egl.xml:1401](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3de6e5d21d1d9b4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11063)

  **Call shape [`eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11063):**

  ```lm2
  image\gpu\sdl\eglExportDRMImageMESA(input_dpy input_image input_name input_handle input_stride)
  ```

  Source: [SDL_egl.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1946) · [LMX adapter: image.lm2:11050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11050) · [egl.xml:1409](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc99abc5b933bb6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L3144)

  **Call shape [`eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L3144):**

  ```lm2
  image\gpu\sdl\eglFenceNV(input_sync)
  ```

  Source: [SDL_egl.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2279) · [LMX adapter: image.lm2:3134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e8d2965dcf8c0be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L11746)

  **Call shape [`eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L11746):**

  ```lm2
  image\gpu\sdl\eglGetCompositorTimingANDROID(input_dpy input_surface input_numTimestamps input_names input_values)
  ```

  Source: [SDL_egl.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1378) · [LMX adapter: image.lm2:11732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11732) · [egl.xml:1595](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1595)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_094b715e8147cc7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11622)

  **Call shape [`eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11622):**

  ```lm2
  image\gpu\sdl\eglGetCompositorTimingSupportedANDROID(input_dpy input_surface input_name)
  ```

  Source: [SDL_egl.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1377) · [LMX adapter: image.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11613) · [egl.xml:1589](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1589)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_463b11863bb588ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L10832)

  **Call shape [`eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L10832):**

  ```lm2
  image\gpu\sdl\eglGetConfigAttrib(input_dpy input_config input_attribute input_value)
  ```

  Source: [SDL_egl.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-665) · [LMX adapter: image.lm2:10821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10821) · [eglGetConfigAttrib.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetConfigAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c8d39630269c996).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L12274)

  **Call shape [`eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L12274):**

  ```lm2
  image\gpu\sdl\eglGetConfigs(input_dpy input_configs input_config_size input_num_config)
  ```

  Source: [SDL_egl.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-666) · [LMX adapter: image.lm2:12263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12263) · [eglGetConfigs.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetConfigs.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7adc493f897365f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L48088)

  **Call shape [`eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L48088):**

  ```lm2
  image\gpu\sdl\eglGetCurrentContext()
  ```

  Source: [SDL_egl.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-787) · [LMX adapter: image.lm2:48083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48083)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab5a3a363a74aa45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L48096)

  **Call shape [`eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L48096):**

  ```lm2
  image\gpu\sdl\eglGetCurrentDisplay()
  ```

  Source: [SDL_egl.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-667) · [LMX adapter: image.lm2:48091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48091)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54ee7147a83a1121).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L3009)

  **Call shape [`eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L3009):**

  ```lm2
  image\gpu\sdl\eglGetDisplay(input_display_id)
  ```

  Source: [SDL_egl.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-669) · [LMX adapter: image.lm2:3004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3004) · [egl.xml:1445](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1445)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e3275b578cadc97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L2940)

  **Call shape [`eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L2940):**

  ```lm2
  image\gpu\sdl\eglGetDisplayDriverConfig(input_dpy)
  ```

  Source: [SDL_egl.h:1975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1975) · [LMX adapter: image.lm2:2935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2935)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42c148a00f9aca83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L2949)

  **Call shape [`eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L2949):**

  ```lm2
  image\gpu\sdl\eglGetDisplayDriverName(input_dpy)
  ```

  Source: [SDL_egl.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1976) · [LMX adapter: image.lm2:2944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2944)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91854af948eca44e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetError`](../../docs/core_catalog/bindings/image.lm2#L48112)

  **Call shape [`eglGetError`](../../docs/core_catalog/bindings/image.lm2#L48112):**

  ```lm2
  image\gpu\sdl\eglGetError()
  ```

  Source: [SDL_egl.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-670) · [LMX adapter: image.lm2:48107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e85821253b9e5969).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11635)

  **Call shape [`eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11635):**

  ```lm2
  image\gpu\sdl\eglGetFrameTimestampSupportedANDROID(input_dpy input_surface input_timestamp)
  ```

  Source: [SDL_egl.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1380) · [LMX adapter: image.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11626) · [egl.xml:1609](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1609)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5197d802c32c6150).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11797)

  **Call shape [`eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11797):**

  ```lm2
  image\gpu\sdl\eglGetFrameTimestampsANDROID(input_dpy input_surface input_frameId input_numTimestamps input_timestamps input_values)
  ```

  Source: [SDL_egl.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1381) · [LMX adapter: image.lm2:11781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11781) · [egl.xml:1615](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1615)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5aa11ab7f5dd62c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L11857)

  **Call shape [`eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L11857):**

  ```lm2
  image\gpu\sdl\eglGetMscRateANGLE(input_dpy input_surface input_numerator input_denominator)
  ```

  Source: [SDL_egl.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1451) · [LMX adapter: image.lm2:11846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11846) · [egl.xml:1460](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1460)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a59b65810a58003f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L50343)

  **Call shape [`eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L50343):**

  ```lm2
  image\gpu\sdl\eglGetNativeClientBufferANDROID(input_buffer)
  ```

  Source: [SDL_egl.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1390) · [LMX adapter: image.lm2:50338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50338) · [egl.xml:1467](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1467)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c5d4deb6204f75b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L11871)

  **Call shape [`eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L11871):**

  ```lm2
  image\gpu\sdl\eglGetNextFrameIdANDROID(input_dpy input_surface input_frameId)
  ```

  Source: [SDL_egl.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1379) · [LMX adapter: image.lm2:11862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11862) · [egl.xml:1603](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1603)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b4f8eb1a017d47a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L12330)

  **Call shape [`eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L12330):**

  ```lm2
  image\gpu\sdl\eglGetOutputLayersEXT(input_dpy input_attrib_list input_layers input_max_layers input_num_layers)
  ```

  Source: [SDL_egl.h:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1717) · [LMX adapter: image.lm2:12317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12317) · [egl.xml:1471](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dfa941e5d1410ce4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L12348)

  **Call shape [`eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L12348):**

  ```lm2
  image\gpu\sdl\eglGetOutputPortsEXT(input_dpy input_attrib_list input_ports input_max_ports input_num_ports)
  ```

  Source: [SDL_egl.h:1718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1718) · [LMX adapter: image.lm2:12335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12335) · [egl.xml:1479](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1479)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64c68904a6b7749e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L12481)

  **Call shape [`eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L12481):**

  ```lm2
  image\gpu\sdl\eglGetPlatformDisplay(input_platform input_native_display input_attrib_list)
  ```

  Source: [SDL_egl.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-857) · [LMX adapter: image.lm2:12472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12472) · [eglGetPlatformDisplay.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetPlatformDisplay.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9432aca6bfeb9bbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L12495)

  **Call shape [`eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L12495):**

  ```lm2
  image\gpu\sdl\eglGetPlatformDisplayEXT(input_platform input_native_display input_attrib_list)
  ```

  Source: [SDL_egl.h:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1754) · [LMX adapter: image.lm2:12486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12486) · [egl.xml:1493](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1493)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21909c6637748dac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L10662)

  **Call shape [`eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L10662):**

  ```lm2
  image\gpu\sdl\eglGetProcAddress(input_procname)
  ```

  Source: [SDL_egl.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-671) · [LMX adapter: image.lm2:10657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10657) · [egl.xml:1499](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1499)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52d0bdfee9a587d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11270)

  **Call shape [`eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11270):**

  ```lm2
  image\gpu\sdl\eglGetStreamFileDescriptorKHR(input_dpy input_stream)
  ```

  Source: [SDL_egl.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1254) · [LMX adapter: image.lm2:11263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11263)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d67df6de337c54e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L12050)

  **Call shape [`eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L12050):**

  ```lm2
  image\gpu\sdl\eglGetSyncAttrib(input_dpy input_sync input_attribute input_value)
  ```

  Source: [SDL_egl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-854) · [LMX adapter: image.lm2:12039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12039) · [egl.xml:1508](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1508)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6410fe2e956a774a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12004)

  **Call shape [`eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12004):**

  ```lm2
  image\gpu\sdl\eglGetSyncAttribKHR(input_dpy input_sync input_attribute input_value)
  ```

  Source: [SDL_egl.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1011) · [LMX adapter: image.lm2:11993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11993) · [egl.xml:1515](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_724b889b7a70ce6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12467)

  **Call shape [`eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12467):**

  ```lm2
  image\gpu\sdl\eglGetSyncAttribNV(input_sync input_attribute input_value)
  ```

  Source: [SDL_egl.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2282) · [LMX adapter: image.lm2:12458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12458) · [egl.xml:1522](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc6045eb88ee89cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L48120)

  **Call shape [`eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L48120):**

  ```lm2
  image\gpu\sdl\eglGetSystemTimeFrequencyNV()
  ```

  Source: [SDL_egl.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2294) · [LMX adapter: image.lm2:48115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48115)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5844014b1a6080c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L48125)

  **Call shape [`eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L48125):**

  ```lm2
  image\gpu\sdl\eglGetSystemTimeNV()
  ```

  Source: [SDL_egl.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2295) · [LMX adapter: image.lm2:48115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48115)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31568d14dd3f5e8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L12108)

  **Call shape [`eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L12108):**

  ```lm2
  image\gpu\sdl\eglLabelObjectKHR(input_display input_objectType input_object input_label)
  ```

  Source: [SDL_egl.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-983) · [LMX adapter: image.lm2:12097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12097) · [egl.xml:1540](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1540)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8b1c41703cb9110d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L11588)

  **Call shape [`eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L11588):**

  ```lm2
  image\gpu\sdl\eglMakeCurrent(input_dpy input_draw input_read input_ctx)
  ```

  Source: [SDL_egl.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-673) · [LMX adapter: image.lm2:11577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11577) · [eglMakeCurrent.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglMakeCurrent.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_774ae5dfcc26c862).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11141)

  **Call shape [`eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11141):**

  ```lm2
  image\gpu\sdl\eglOutputLayerAttribEXT(input_dpy input_layer input_attribute input_value)
  ```

  Source: [SDL_egl.h:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1719) · [LMX adapter: image.lm2:11130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11130) · [egl.xml:1560](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1560)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca433c8c33a43473).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11187)

  **Call shape [`eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11187):**

  ```lm2
  image\gpu\sdl\eglOutputPortAttribEXT(input_dpy input_port input_attribute input_value)
  ```

  Source: [SDL_egl.h:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1722) · [LMX adapter: image.lm2:11176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11176) · [egl.xml:1567](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1567)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4430342bed1c90ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L11671)

  **Call shape [`eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L11671):**

  ```lm2
  image\gpu\sdl\eglPostSubBufferNV(input_dpy input_surface input_x input_y input_width input_height)
  ```

  Source: [SDL_egl.h:2064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2064) · [LMX adapter: image.lm2:11656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11656) · [egl.xml:1574](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1574)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37d04b1e6e173cc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L48104)

  **Call shape [`eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L48104):**

  ```lm2
  image\gpu\sdl\eglQueryAPI()
  ```

  Source: [SDL_egl.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-752) · [LMX adapter: image.lm2:48099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48099)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ed0edb11bff6bbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L11010)

  **Call shape [`eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L11010):**

  ```lm2
  image\gpu\sdl\eglQueryContext(input_dpy input_ctx input_attribute input_value)
  ```

  Source: [SDL_egl.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-674) · [LMX adapter: image.lm2:10999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10999) · [eglQueryContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQueryContext.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98f121e519c96138).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L12507)

  **Call shape [`eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L12507):**

  ```lm2
  image\gpu\sdl\eglQueryDebugKHR(input_attribute input_value)
  ```

  Source: [SDL_egl.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-982) · [LMX adapter: image.lm2:12500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12500) · [egl.xml:1634](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1634)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06f5f8f3304237e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10749)

  **Call shape [`eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10749):**

  ```lm2
  image\gpu\sdl\eglQueryDeviceAttribEXT(input_device input_attribute input_value)
  ```

  Source: [SDL_egl.h:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1548) · [LMX adapter: image.lm2:10740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10740) · [egl.xml:1639](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1639)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f4e8a32203bb723).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L10735)

  **Call shape [`eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L10735):**

  ```lm2
  image\gpu\sdl\eglQueryDeviceBinaryEXT(input_device input_name input_max_size input_value input_size)
  ```

  Source: [SDL_egl.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1583) · [LMX adapter: image.lm2:10722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10722) · [egl.xml:2085](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2085)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc87f8bc8e3115f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10717)

  **Call shape [`eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10717):**

  ```lm2
  image\gpu\sdl\eglQueryDeviceStringEXT(input_device input_name)
  ```

  Source: [SDL_egl.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1549) · [LMX adapter: image.lm2:10710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10710) · [egl.xml:1645](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1645)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28d6363a7fee9a95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L12521)

  **Call shape [`eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L12521):**

  ```lm2
  image\gpu\sdl\eglQueryDevicesEXT(input_max_devices input_devices input_num_devices)
  ```

  Source: [SDL_egl.h:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1550) · [LMX adapter: image.lm2:12512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12512) · [egl.xml:1650](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1650)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_584dc2cdc15921d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L12222)

  **Call shape [`eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L12222):**

  ```lm2
  image\gpu\sdl\eglQueryDisplayAttribEXT(input_dpy input_attribute input_value)
  ```

  Source: [SDL_egl.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1551) · [LMX adapter: image.lm2:12213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12213) · [egl.xml:1656](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1656)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a9bcc98d12ec94e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12242)

  **Call shape [`eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12242):**

  ```lm2
  image\gpu\sdl\eglQueryDisplayAttribKHR(input_dpy input_name input_value)
  ```

  Source: [SDL_egl.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-992) · [LMX adapter: image.lm2:12233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12233) · [egl.xml:1663](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1663)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5752b2c7fe9ebaa0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12229)

  **Call shape [`eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12229):**

  ```lm2
  image\gpu\sdl\eglQueryDisplayAttribNV(input_dpy input_attribute input_value)
  ```

  Source: [SDL_egl.h:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2183) · [LMX adapter: image.lm2:12213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12213) · [egl.xml:1669](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1669)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd4ebbb615eafef9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L12258)

  **Call shape [`eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L12258):**

  ```lm2
  image\gpu\sdl\eglQueryDmaBufFormatsEXT(input_dpy input_max_formats input_formats input_num_formats)
  ```

  Source: [SDL_egl.h:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1677) · [LMX adapter: image.lm2:12247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12247) · [egl.xml:1676](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1676)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d79880b85aa41c4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L12208)

  **Call shape [`eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L12208):**

  ```lm2
  image\gpu\sdl\eglQueryDmaBufModifiersEXT(input_dpy input_format input_max_modifiers input_modifiers input_external_only input_num_modifiers)
  ```

  Source: [SDL_egl.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1678) · [LMX adapter: image.lm2:12193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12193) · [egl.xml:1683](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1683)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8705e521907f6d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L12286)

  **Call shape [`eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L12286):**

  ```lm2
  image\gpu\sdl\eglQueryNativeDisplayNV(input_dpy input_display_id)
  ```

  Source: [SDL_egl.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2049) · [LMX adapter: image.lm2:12279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12279) · [egl.xml:1692](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1692)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6215f27a607ce014).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L11811)

  **Call shape [`eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L11811):**

  ```lm2
  image\gpu\sdl\eglQueryNativePixmapNV(input_dpy input_surf input_pixmap)
  ```

  Source: [SDL_egl.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2051) · [LMX adapter: image.lm2:11802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11802) · [egl.xml:1697](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1697)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71c8724274c6dd3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11157)

  **Call shape [`eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11157):**

  ```lm2
  image\gpu\sdl\eglQueryOutputLayerAttribEXT(input_dpy input_layer input_attribute input_value)
  ```

  Source: [SDL_egl.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1720) · [LMX adapter: image.lm2:11146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11146) · [egl.xml:1709](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1709)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13614f7fff67564b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11125)

  **Call shape [`eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11125):**

  ```lm2
  image\gpu\sdl\eglQueryOutputLayerStringEXT(input_dpy input_layer input_name)
  ```

  Source: [SDL_egl.h:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1721) · [LMX adapter: image.lm2:11116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11116) · [egl.xml:1716](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1716)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_225c3c5823455319).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11203)

  **Call shape [`eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11203):**

  ```lm2
  image\gpu\sdl\eglQueryOutputPortAttribEXT(input_dpy input_port input_attribute input_value)
  ```

  Source: [SDL_egl.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1723) · [LMX adapter: image.lm2:11192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11192) · [egl.xml:1722](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1722)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42cd17d55b4c5b7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11171)

  **Call shape [`eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11171):**

  ```lm2
  image\gpu\sdl\eglQueryOutputPortStringEXT(input_dpy input_port input_name)
  ```

  Source: [SDL_egl.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1724) · [LMX adapter: image.lm2:11162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11162) · [egl.xml:1729](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1729)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05c074c60018df34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11388)

  **Call shape [`eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11388):**

  ```lm2
  image\gpu\sdl\eglQueryStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Source: [SDL_egl.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1224) · [LMX adapter: image.lm2:11377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11377) · [egl.xml:1742](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1742)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c6fea6b29387086).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L11318)

  **Call shape [`eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L11318):**

  ```lm2
  image\gpu\sdl\eglQueryStreamConsumerEventNV(input_dpy input_stream input_timeout input_event input_aux)
  ```

  Source: [SDL_egl.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2090) · [LMX adapter: image.lm2:11305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11305) · [egl.xml:2063](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2063)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b94d2788741d4a2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11420)

  **Call shape [`eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11420):**

  ```lm2
  image\gpu\sdl\eglQueryStreamKHR(input_dpy input_stream input_attribute input_value)
  ```

  Source: [SDL_egl.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1207) · [LMX adapter: image.lm2:11409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11409) · [egl.xml:1735](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1735)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29d89e5146fe58d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11372)

  **Call shape [`eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11372):**

  ```lm2
  image\gpu\sdl\eglQueryStreamMetadataNV(input_dpy input_stream input_name input_n input_offset input_size input_data)
  ```

  Source: [SDL_egl.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2185) · [LMX adapter: image.lm2:11355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11355) · [egl.xml:1749](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1749)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff61588a7d636219).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L11404)

  **Call shape [`eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L11404):**

  ```lm2
  image\gpu\sdl\eglQueryStreamTimeKHR(input_dpy input_stream input_attribute input_value)
  ```

  Source: [SDL_egl.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1269) · [LMX adapter: image.lm2:11393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11393) · [egl.xml:1759](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1759)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f3d4cb47dd5097d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L11436)

  **Call shape [`eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L11436):**

  ```lm2
  image\gpu\sdl\eglQueryStreamu64KHR(input_dpy input_stream input_attribute input_value)
  ```

  Source: [SDL_egl.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1208) · [LMX adapter: image.lm2:11425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11425) · [egl.xml:1766](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1766)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04b0e0acb9ff515e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L12188)

  **Call shape [`eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L12188):**

  ```lm2
  image\gpu\sdl\eglQueryString(input_dpy input_name)
  ```

  Source: [SDL_egl.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-675) · [LMX adapter: image.lm2:12180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12180) · [eglQueryString.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQueryString.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee52b00a4ce4a142).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L10916)

  **Call shape [`eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L10916):**

  ```lm2
  image\gpu\sdl\eglQuerySupportedCompressionRatesEXT(input_dpy input_config input_attrib_list input_rates input_rate_size input_num_rates)
  ```

  Source: [SDL_egl.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1846) · [LMX adapter: image.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10901) · [egl.xml:1778](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04ed6e04b8567fcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L12427)

  **Call shape [`eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L12427):**

  ```lm2
  image\gpu\sdl\eglQueryWaylandBufferWL(input_dpy input_buffer input_attribute input_value)
  ```

  Source: [SDL_egl.h:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2335) · [LMX adapter: image.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12416) · [egl.xml:2043](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2043)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8791fc6d52033524).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L11235)

  **Call shape [`eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L11235):**

  ```lm2
  image\gpu\sdl\eglResetStreamNV(input_dpy input_stream)
  ```

  Source: [SDL_egl.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2222) · [LMX adapter: image.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3bb42adc307cbad4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11217)

  **Call shape [`eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11217):**

  ```lm2
  image\gpu\sdl\eglSetBlobCacheFuncsANDROID(input_dpy input_set input_get)
  ```

  Source: [SDL_egl.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1327) · [LMX adapter: image.lm2:11208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11208) · [egl.xml:1822](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1822)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a52b91bb2a20eb56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L11841)

  **Call shape [`eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L11841):**

  ```lm2
  image\gpu\sdl\eglSetDamageRegionKHR(input_dpy input_surface input_rects input_n_rects)
  ```

  Source: [SDL_egl.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1135) · [LMX adapter: image.lm2:11830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11830) · [egl.xml:1828](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1828)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c794fb7758c7ad8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11334)

  **Call shape [`eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11334):**

  ```lm2
  image\gpu\sdl\eglSetStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Source: [SDL_egl.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1223) · [LMX adapter: image.lm2:11323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11323) · [egl.xml:1835](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1835)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46eb99aacb8c6adc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11472)

  **Call shape [`eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11472):**

  ```lm2
  image\gpu\sdl\eglSetStreamMetadataNV(input_dpy input_stream input_n input_offset input_size input_data)
  ```

  Source: [SDL_egl.h:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2184) · [LMX adapter: image.lm2:11457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11457) · [egl.xml:1842](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1842)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5decf05daf5e8cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11958)

  **Call shape [`eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11958):**

  ```lm2
  image\gpu\sdl\eglSignalSyncKHR(input_dpy input_sync input_mode)
  ```

  Source: [SDL_egl.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1175) · [LMX adapter: image.lm2:11949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11949) · [egl.xml:1851](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1851)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4ef8b4a12aaf0dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12439)

  **Call shape [`eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12439):**

  ```lm2
  image\gpu\sdl\eglSignalSyncNV(input_sync input_mode)
  ```

  Source: [SDL_egl.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2281) · [LMX adapter: image.lm2:12432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12432) · [egl.xml:1857](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1857)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_390c0be95c56aff9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L11506)

  **Call shape [`eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L11506):**

  ```lm2
  image\gpu\sdl\eglStreamAcquireImageNV(input_dpy input_stream input_pImage input_sync)
  ```

  Source: [SDL_egl.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2091) · [LMX adapter: image.lm2:11495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b219ae3fbf269aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11350)

  **Call shape [`eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11350):**

  ```lm2
  image\gpu\sdl\eglStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Source: [SDL_egl.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1206) · [LMX adapter: image.lm2:11339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11339) · [egl.xml:1862](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1862)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f6aa49eb42bf131).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11520)

  **Call shape [`eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11520):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerAcquireAttribKHR(input_dpy input_stream input_attrib_list)
  ```

  Source: [SDL_egl.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1225) · [LMX adapter: image.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11511)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_855233d3db5f5daf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L11241)

  **Call shape [`eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L11241):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerAcquireKHR(input_dpy input_stream)
  ```

  Source: [SDL_egl.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1240) · [LMX adapter: image.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67d99719f59b49b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L11527)

  **Call shape [`eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L11527):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerGLTextureExternalAttribsNV(input_dpy input_stream input_attrib_list)
  ```

  Source: [SDL_egl.h:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2103) · [LMX adapter: image.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11511)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_47baf6dd795c2636).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L11247)

  **Call shape [`eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L11247):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerGLTextureExternalKHR(input_dpy input_stream)
  ```

  Source: [SDL_egl.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1239) · [LMX adapter: image.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8afed72a0428db1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L11300)

  **Call shape [`eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L11300):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerOutputEXT(input_dpy input_stream input_layer)
  ```

  Source: [SDL_egl.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1800) · [LMX adapter: image.lm2:11291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11291) · [egl.xml:1891](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b94ffe1c6133cb1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L11259)

  **Call shape [`eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L11259):**

  ```lm2
  image\gpu\sdl\eglStreamFlushNV(input_dpy input_stream)
  ```

  Source: [SDL_egl.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2153) · [LMX adapter: image.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d464b27844a3761).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L11490)

  **Call shape [`eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L11490):**

  ```lm2
  image\gpu\sdl\eglStreamImageConsumerConnectNV(input_dpy input_stream input_num_modifiers input_modifiers input_attrib_list)
  ```

  Source: [SDL_egl.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2089) · [LMX adapter: image.lm2:11477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11477) · [egl.xml:2055](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2055)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d65b5f934b4b85a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L2931)

  **Call shape [`eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L2931):**

  ```lm2
  image\gpu\sdl\eglTerminate(input_dpy)
  ```

  Source: [SDL_egl.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-678) · [LMX adapter: image.lm2:2926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2926) · [eglTerminate.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglTerminate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_633462e1bcea5d1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12411)

  **Call shape [`eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12411):**

  ```lm2
  image\gpu\sdl\eglUnbindWaylandDisplayWL(input_dpy input_display)
  ```

  Source: [SDL_egl.h:2334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-2334) · [LMX adapter: image.lm2:12398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12398) · [egl.xml:2038](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2038)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfba6186f9744452).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12071)

  **Call shape [`eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12071):**

  ```lm2
  image\gpu\sdl\eglUnsignalSyncEXT(input_dpy input_sync input_attrib_list)
  ```

  Source: [SDL_egl.h:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1862) · [LMX adapter: image.lm2:12055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12055)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ea7329d53a067c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L48075)

  **Call shape [`eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L48075):**

  ```lm2
  image\gpu\sdl\eglWaitClient()
  ```

  Source: [SDL_egl.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-755) · [LMX adapter: image.lm2:48065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3205d64c8342ab79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L48080)

  **Call shape [`eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L48080):**

  ```lm2
  image\gpu\sdl\eglWaitGL()
  ```

  Source: [SDL_egl.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-679) · [LMX adapter: image.lm2:48065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e53c107c7874eeaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L3214)

  **Call shape [`eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L3214):**

  ```lm2
  image\gpu\sdl\eglWaitNative(input_engine)
  ```

  Source: [SDL_egl.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-680) · [LMX adapter: image.lm2:3209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3209) · [eglWaitNative.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglWaitNative.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_769e33f6e30797e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L12018)

  **Call shape [`eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L12018):**

  ```lm2
  image\gpu\sdl\eglWaitSync(input_dpy input_sync input_flags)
  ```

  Source: [SDL_egl.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-860) · [LMX adapter: image.lm2:12009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12009) · [egl.xml:1983](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7357477a05f92287).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11972)

  **Call shape [`eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11972):**

  ```lm2
  image\gpu\sdl\eglWaitSyncKHR(input_dpy input_sync input_flags)
  ```

  Source: [SDL_egl.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=en#line-1312) · [LMX adapter: image.lm2:11963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-11963) · [egl.xml:1989](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1989)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69e5607e8ffac7ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L57974)

  Android: get native activity handle

  **Call shape [`sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L57974):**

  ```lm2
  image\gpu\sokol\sapp_android_get_native_activity()
  ```

  **Implementation in header:** [sokol_app.h:15221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15221) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_app.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2316) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_app.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2317) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0dc38fbfb164aaeb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2317 (sokol: sapp_android_get_native_activity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2317) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

- [`image\gpu\sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L57474)

  associate a custom mouse cursor image to a sapp_mouse_cursor enum entry

  **Call shape [`sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L57474):**

  ```lm2
  image\gpu\sokol\sapp_bind_mouse_cursor_image(input_cursor input_desc)
  ```

  **Implementation in header:** [sokol_app.h:14823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14823) · [LMX adapter: image.lm2:57466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57466)

  Source: [sokol_app.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2243) · [LMX adapter: image.lm2:57466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57466) · [sokol_app.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2244) · [LMX adapter: image.lm2:57466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57466)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4280226fe6e1f2d1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2244 (sokol: sapp_bind_mouse_cursor_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2244) · [LMX adapter: image.lm2:57466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57466)

- [`image\gpu\sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L57992)

  EGL: get EGLContext object

  **Call shape [`sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L57992):**

  ```lm2
  image\gpu\sokol\sapp_egl_get_context()
  ```

  **Implementation in header:** [sokol_app.h:14728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14728) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_app.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2283) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_app.h:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2284) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_88a795716111079c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2284 (sokol: sapp_egl_get_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2284) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

- [`image\gpu\sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L57998)

  EGL: get EGLDisplay object

  **Call shape [`sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L57998):**

  ```lm2
  image\gpu\sokol\sapp_egl_get_display()
  ```

  **Implementation in header:** [sokol_app.h:14717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14717) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_app.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2281) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_app.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2282) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2e1b6fe12d0bd646).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2282 (sokol: sapp_egl_get_display)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2282) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

<a id="family-context-input"></a>
### Cursor and input

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Touch index in the current event. |
| `lock` | Cursor lock, visibility and selected shape. |
| `request`, `str` | Dropped-file access request or clipboard text. |

- [`image\gpu\sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L57965)

  read string from clipboard (usually during SAPP_EVENTTYPE_CLIPBOARD_PASTED)

  **Call shape [`sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L57965):**

  ```lm2
  image\gpu\sokol\sapp_get_clipboard_string()
  ```

  **Implementation in header:** [sokol_app.h:14914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14914) · [LMX adapter: image.lm2:57959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57959)

  Source: [sokol_app.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2267) · [LMX adapter: image.lm2:57959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57959) · [sokol_app.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2268) · [LMX adapter: image.lm2:57959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57959)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f719405f94d55f13).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2268 (sokol: sapp_get_clipboard_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2268) · [LMX adapter: image.lm2:57959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57959)

- [`image\gpu\sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L56889)

  gets the dropped file paths

  **Call shape [`sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L56889):**

  ```lm2
  image\gpu\sokol\sapp_get_dropped_file_path(input_index)
  ```

  **Implementation in header:** [sokol_app.h:14979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14979) · [LMX adapter: image.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56883)

  Source: [sokol_app.h:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2275) · [LMX adapter: image.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56883) · [sokol_app.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2276) · [LMX adapter: image.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56883)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f67e8a425105e334).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2276 (sokol: sapp_get_dropped_file_path)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2276) · [LMX adapter: image.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56883)

- [`image\gpu\sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L58301)

  get current mouse cursor type

  **Call shape [`sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L58301):**

  ```lm2
  image\gpu\sokol\sapp_get_mouse_cursor()
  ```

  **Implementation in header:** [sokol_app.h:14819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14819) · [LMX adapter: image.lm2:58295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58295)

  Source: [sokol_app.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2241) · [LMX adapter: image.lm2:58295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58295) · [sokol_app.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2242) · [LMX adapter: image.lm2:58295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58295)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_37d26a94174446af).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2242 (sokol: sapp_get_mouse_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2242) · [LMX adapter: image.lm2:58295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58295)

- [`image\gpu\sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L58139)

  gets the total number of dropped files (after an SAPP_EVENTTYPE_FILES_DROPPED event)

  **Call shape [`sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L58139):**

  ```lm2
  image\gpu\sokol\sapp_get_num_dropped_files()
  ```

  **Implementation in header:** [sokol_app.h:14972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14972) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  Source: [sokol_app.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2273) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133) · [sokol_app.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2274) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4a53f0adacf3d09f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2274 (sokol: sapp_get_num_dropped_files)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2274) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

- [`image\gpu\sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L58821)

  HTML5: asynchronously load the content of a dropped file

  **Call shape [`sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L58821):**

  ```lm2
  image\gpu\sokol\sapp_html5_fetch_dropped_file(input_request)
  ```

  **Implementation in header:** [sokol_app.h:15004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15004) · [LMX adapter: image.lm2:58815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58815)

  Source: [sokol_app.h:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2290) · [LMX adapter: image.lm2:58815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58815) · [sokol_app.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2291) · [LMX adapter: image.lm2:58815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58815)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f9c702824701754a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2291 (sokol: sapp_html5_fetch_dropped_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2291) · [LMX adapter: image.lm2:58815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58815)

- [`image\gpu\sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L56911)

  HTML5: get byte size of a dropped file

  **Call shape [`sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L56911):**

  ```lm2
  image\gpu\sokol\sapp_html5_get_dropped_file_size(input_index)
  ```

  <a id="worked-capi_083771a9cc950cc0"></a>
  **LMX example · `sapp_html5_get_dropped_file_size`**

  Compare the result of `sapp_html5_get_dropped_file_size` with a threshold of 16, including the boundary.

  ```lm2
  uint32_t: measured := image\gpu\sokol\sapp_html5_get_dropped_file_size(index)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [sokol_app.h:14991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14991) · [LMX adapter: image.lm2:56905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56905)

  Source: [sokol_app.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2288) · [LMX adapter: image.lm2:56905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56905) · [sokol_app.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2289) · [LMX adapter: image.lm2:56905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56905)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_083771a9cc950cc0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2289 (sokol: sapp_html5_get_dropped_file_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2289) · [LMX adapter: image.lm2:56905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56905)

- [`image\gpu\sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L58231)

  return true if the mobile device onscreen keyboard is currently shown

  **Call shape [`sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L58231):**

  ```lm2
  image\gpu\sokol\sapp_keyboard_shown()
  ```

  **Implementation in header:** [sokol_app.h:14749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14749) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  Source: [sokol_app.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2225) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201) · [sokol_app.h:2226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2226) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_09b7d6954ccbf63e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2226 (sokol: sapp_keyboard_shown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2226) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

- [`image\gpu\sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L57940)

  enable/disable mouse-pointer-lock mode

  **Call shape [`sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L57940):**

  ```lm2
  image\gpu\sokol\sapp_lock_mouse(input_lock)
  ```

  **Implementation in header:** [sokol_app.h:14794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14794) · [LMX adapter: image.lm2:57935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57935)

  Source: [sokol_app.h:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2235) · [LMX adapter: image.lm2:57935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57935) · [sokol_app.h:2236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2236) · [LMX adapter: image.lm2:57935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57935)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ba882ce11468e55a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2236 (sokol: sapp_lock_mouse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2236) · [LMX adapter: image.lm2:57935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57935)

- [`image\gpu\sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L58237)

  return true if in mouse-pointer-lock mode (this may toggle a few frames later)

  **Call shape [`sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L58237):**

  ```lm2
  image\gpu\sokol\sapp_mouse_locked()
  ```

  **Implementation in header:** [sokol_app.h:14808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14808) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  Source: [sokol_app.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2237) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201) · [sokol_app.h:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2238) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_855b2eeaa5fe6064).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2238 (sokol: sapp_mouse_locked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2238) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

- [`image\gpu\sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L58243)

  show or hide the mouse cursor

  **Call shape [`sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L58243):**

  ```lm2
  image\gpu\sokol\sapp_mouse_shown()
  ```

  **Implementation in header:** [sokol_app.h:14790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14790) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  Source: [sokol_app.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2233) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201) · [sokol_app.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2234) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6c5c5270c1bb6cbc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2234 (sokol: sapp_mouse_shown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2234) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

- [`image\gpu\sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L56310)

  write string into clipboard

  **Call shape [`sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L56310):**

  ```lm2
  image\gpu\sokol\sapp_set_clipboard_string(input_str)
  ```

  **Implementation in header:** [sokol_app.h:14895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14895) · [LMX adapter: image.lm2:56305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56305)

  Source: [sokol_app.h:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2265) · [LMX adapter: image.lm2:56305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56305) · [sokol_app.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2266) · [LMX adapter: image.lm2:56305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56305)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8876c61ce2715fb6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2266 (sokol: sapp_set_clipboard_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2266) · [LMX adapter: image.lm2:56305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56305)

<a id="family-context-properties"></a>
### Window settings and capabilities

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer`, `window` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `desc`, `props` | Application/window settings, property object and window-icon description. |
| `format_flags`, `texture`, `name` | GPU format flags, texture or requested capability/driver name. |

- [`image\gpu\GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L10395)

  Checks for GPU runtime support.

  **Result:** true if supported, false otherwise.

  **Call shape [`SDL_GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L10395):**

  ```lm2
  image\gpu\sdl\GPUSupportsProperties(input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUDeviceWithProperties

  </details>

  **C implementation:** [SDL_gpu.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-685)

  Source: [SDL_gpu.h:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2217) · [LMX adapter: image.lm2:10388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10388) · [SDL_gpu.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2227) · [LMX adapter: image.lm2:10388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10388)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad759623fa6b061e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GPUSupportsProperties](https://wiki.libsdl.org/SDL3/SDL_GPUSupportsProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L45213)

  Checks for GPU runtime support.

  **Result:** true if supported, false otherwise.

  **Call shape [`SDL_GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L45213):**

  ```lm2
  image\gpu\sdl\GPUSupportsShaderFormats(input_format_flags input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUDevice

  </details>

  **C implementation:** [SDL_gpu.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-668)

  Source: [SDL_gpu.h:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2200) · [LMX adapter: image.lm2:45204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45204) · [SDL_gpu.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2213) · [LMX adapter: image.lm2:45204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45204)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d2ba5973fde80cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GPUSupportsShaderFormats](https://wiki.libsdl.org/SDL3/SDL_GPUSupportsShaderFormats) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L48654)

  Returns the name of the backend used to create this GPU context.

  **Result:** the name of the device's driver, or NULL on error.

  **Call shape [`SDL_GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L48654):**

  ```lm2
  image\gpu\sdl\GetGPUDeviceDriver(input_device)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-781)

  Source: [SDL_gpu.h:2467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2467) · [LMX adapter: image.lm2:48647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48647) · [SDL_gpu.h:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2475) · [LMX adapter: image.lm2:48647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48647)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb87f3ac1dcc4be0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GetGPUDeviceDriver](https://wiki.libsdl.org/SDL3/SDL_GetGPUDeviceDriver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L48643)

  Get the properties associated with a GPU device.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L48643):**

  ```lm2
  image\gpu\sdl\GetGPUDeviceProperties(input_device)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  All properties are optional and may differ between GPU backends and SDL
  versions.

  The following properties are provided by SDL:

  `SDL_PROP_GPU_DEVICE_NAME_STRING`: Contains the name of the underlying
  device as reported by the system driver. This string has no standardized
  format, is highly inconsistent between hardware devices and drivers, and is
  able to change at any time. Do not attempt to parse this string as it is
  bound to fail at some point in the future when system drivers are updated,
  new hardware devices are introduced, or when SDL adds new GPU backends or
  modifies existing ones.

  Strings that have been found in the wild include:

  - GTX 970
  - GeForce GTX 970
  - NVIDIA GeForce GTX 970
  - Microsoft Direct3D12 (NVIDIA GeForce GTX 970)
  - NVIDIA Graphics Device
  - GeForce GPU
  - P106-100
  - AMD 15D8:C9
  - AMD Custom GPU 0405
  - AMD Radeon (TM) Graphics
  - ASUS Radeon RX 470 Series
  - Intel(R) Arc(tm) A380 Graphics (DG2)
  - Virtio-GPU Venus (NVIDIA TITAN V)
  - SwiftShader Device (LLVM 16.0.0)
  - llvmpipe (LLVM 15.0.4, 256 bits)
  - Microsoft Basic Render Driver
  - unknown device

  The above list shows that the same device can have different formats, the
  vendor name may or may not appear in the string, the included vendor name
  may not be the vendor of the chipset on the device, some manufacturers
  include pseudo-legal marks while others don't, some devices may not use a
  marketing name in the string, the device string may be wrapped by the name
  of a translation interface, the device may be emulated in software, or the
  string may contain generic text that does not identify the device at all.

  `SDL_PROP_GPU_DEVICE_DRIVER_NAME_STRING`: Contains the self-reported name
  of the underlying system driver.

  Strings that have been found in the wild include:

  - Intel Corporation
  - Intel open-source Mesa driver
  - Qualcomm Technologies Inc. Adreno Vulkan Driver
  - MoltenVK
  - Mali-G715
  - venus

  `SDL_PROP_GPU_DEVICE_DRIVER_VERSION_STRING`: Contains the self-reported
  version of the underlying system driver. This is a relatively short version
  string in an unspecified format. If SDL_PROP_GPU_DEVICE_DRIVER_INFO_STRING
  is available then that property should be preferred over this one as it may
  contain additional information that is useful for identifying the exact
  driver version used.

  Strings that have been found in the wild include:

  - 53.0.0
  - 0.405.2463
  - 32.0.15.6614

  `SDL_PROP_GPU_DEVICE_DRIVER_INFO_STRING`: Contains the detailed version
  information of the underlying system driver as reported by the driver. This
  is an arbitrary string with no standardized format and it may contain
  newlines. This property should be preferred over
  SDL_PROP_GPU_DEVICE_DRIVER_VERSION_STRING if it is available as it usually
  contains the same information but in a format that is easier to read.

  Strings that have been found in the wild include:

  - 101.6559
  - 1.2.11
  - Mesa 21.2.2 (LLVM 12.0.1)
  - Mesa 22.2.0-devel (git-f226222 2022-04-14 impish-oibaf-ppa)
  - v1.r53p0-00eac0.824c4f31403fb1fbf8ee1042422c2129

  This string has also been observed to be a multiline string (which has a
  trailing newline):

  ```
  Driver Build: 85da404, I46ff5fc46f, 1606794520
  Date: 11/30/20
  Compiler Version: EV031.31.04.01
  Driver Branch: promo490_3_Google
  ```

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_gpu.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-793)

  Source: [SDL_gpu.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2488) · [LMX adapter: image.lm2:48636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48636) · [SDL_gpu.h:2590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2590) · [LMX adapter: image.lm2:48636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48636)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a88584c9abe50328).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GetGPUDeviceProperties](https://wiki.libsdl.org/SDL3/SDL_GetGPUDeviceProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L48811)

  Return the GPU device used by a renderer.

  **Result:** the GPU device used by the renderer, or NULL if the renderer is
  not a GPU renderer; call SDL_GetError() for more information.

  **Call shape [`SDL_GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L48811):**

  ```lm2
  image\gpu\sdl\GetGPURendererDevice(input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_render.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1306)

  Source: [SDL_render.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-389) · [LMX adapter: image.lm2:48803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48803) · [SDL_render.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-400) · [LMX adapter: image.lm2:48803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48803)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27184c2d7def8607).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GetGPURendererDevice](https://wiki.libsdl.org/SDL3/SDL_GetGPURendererDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L48927)

  Get the renderer associated with a window.

  **Result:** the rendering context on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L48927):**

  ```lm2
  image\gpu\sdl\GetRenderer(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_render.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1339)

  Source: [SDL_render.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-423) · [LMX adapter: image.lm2:48920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48920) · [SDL_render.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-434) · [LMX adapter: image.lm2:48920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48920)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_118141c35c2b3609).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRenderer](https://wiki.libsdl.org/SDL3/SDL_GetRenderer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L48889)

  Get the renderer that created an SDL_Texture.

  **Result:** a pointer to the SDL_Renderer that created the texture, or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L48889):**

  ```lm2
  image\gpu\sdl\GetRendererFromTexture(input_texture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_render.c:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1905)

  Source: [SDL_render.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-966) · [LMX adapter: image.lm2:48881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48881) · [SDL_render.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-977) · [LMX adapter: image.lm2:48881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48881)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63578cd71f6d8a33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRendererFromTexture](https://wiki.libsdl.org/SDL3/SDL_GetRendererFromTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L48740)

  Get the name of a renderer.

  **Result:** the name of the selected renderer, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L48740):**

  ```lm2
  image\gpu\sdl\GetRendererName(input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateRenderer
  sa: SDL_CreateRendererWithProperties

  </details>

  **C implementation:** [SDL_render.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1350)

  Source: [SDL_render.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-449) · [LMX adapter: image.lm2:48733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48733) · [SDL_render.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-463) · [LMX adapter: image.lm2:48733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48733)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3cf8819ad0d6a20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRendererName](https://wiki.libsdl.org/SDL3/SDL_GetRendererName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L48729)

  Get the properties associated with a renderer.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L48729):**

  ```lm2
  image\gpu\sdl\GetRendererProperties(input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The following read-only properties are provided by SDL:

  - `SDL_PROP_RENDERER_NAME_STRING`: the name of the rendering driver
  - `SDL_PROP_RENDERER_WINDOW_POINTER`: the window where rendering is
  displayed, if any
  - `SDL_PROP_RENDERER_SURFACE_POINTER`: the surface where rendering is
  displayed, if this is a software renderer without a window
  - `SDL_PROP_RENDERER_VSYNC_NUMBER`: the current vsync setting
  - `SDL_PROP_RENDERER_MAX_TEXTURE_SIZE_NUMBER`: the maximum texture width
  and height
  - `SDL_PROP_RENDERER_TEXTURE_FORMATS_POINTER`: a (const SDL_PixelFormat *)
  array of pixel formats, terminated with SDL_PIXELFORMAT_UNKNOWN,
  representing the available texture formats for this renderer.
  - `SDL_PROP_RENDERER_TEXTURE_WRAPPING_BOOLEAN`: true if the renderer
  supports SDL_TEXTURE_ADDRESS_WRAP on non-power-of-two textures.
  - `SDL_PROP_RENDERER_OUTPUT_COLORSPACE_NUMBER`: an SDL_Colorspace value
  describing the colorspace for output to the display, defaults to
  SDL_COLORSPACE_SRGB.
  - `SDL_PROP_RENDERER_HDR_ENABLED_BOOLEAN`: true if the output colorspace is
  SDL_COLORSPACE_SRGB_LINEAR and the renderer is showing on a display with
  HDR enabled. This property can change dynamically when
  SDL_EVENT_WINDOW_HDR_STATE_CHANGED is sent.
  - `SDL_PROP_RENDERER_SDR_WHITE_POINT_FLOAT`: the value of SDR white in the
  SDL_COLORSPACE_SRGB_LINEAR colorspace. When HDR is enabled, this value is
  automatically multiplied into the color scale. This property can change
  dynamically when SDL_EVENT_WINDOW_HDR_STATE_CHANGED is sent.
  - `SDL_PROP_RENDERER_HDR_HEADROOM_FLOAT`: the additional high dynamic range
  that can be displayed, in terms of the SDR white point. When HDR is not
  enabled, this will be 1.0. This property can change dynamically when
  SDL_EVENT_WINDOW_HDR_STATE_CHANGED is sent.

  With the direct3d renderer:

  - `SDL_PROP_RENDERER_D3D9_DEVICE_POINTER`: the IDirect3DDevice9 associated
  with the renderer

  With the direct3d11 renderer:

  - `SDL_PROP_RENDERER_D3D11_DEVICE_POINTER`: the ID3D11Device associated
  with the renderer
  - `SDL_PROP_RENDERER_D3D11_SWAPCHAIN_POINTER`: the IDXGISwapChain1
  associated with the renderer. This may change when the window is resized.

  With the direct3d12 renderer:

  - `SDL_PROP_RENDERER_D3D12_DEVICE_POINTER`: the ID3D12Device associated
  with the renderer
  - `SDL_PROP_RENDERER_D3D12_SWAPCHAIN_POINTER`: the IDXGISwapChain4
  associated with the renderer.
  - `SDL_PROP_RENDERER_D3D12_COMMAND_QUEUE_POINTER`: the ID3D12CommandQueue
  associated with the renderer

  With the vulkan renderer:

  - `SDL_PROP_RENDERER_VULKAN_INSTANCE_POINTER`: the VkInstance associated
  with the renderer
  - `SDL_PROP_RENDERER_VULKAN_SURFACE_NUMBER`: the VkSurfaceKHR associated
  with the renderer
  - `SDL_PROP_RENDERER_VULKAN_PHYSICAL_DEVICE_POINTER`: the VkPhysicalDevice
  associated with the renderer
  - `SDL_PROP_RENDERER_VULKAN_DEVICE_POINTER`: the VkDevice associated with
  the renderer
  - `SDL_PROP_RENDERER_VULKAN_GRAPHICS_QUEUE_FAMILY_INDEX_NUMBER`: the queue
  family index used for rendering
  - `SDL_PROP_RENDERER_VULKAN_PRESENT_QUEUE_FAMILY_INDEX_NUMBER`: the queue
  family index used for presentation
  - `SDL_PROP_RENDERER_VULKAN_SWAPCHAIN_IMAGE_COUNT_NUMBER`: the number of
  swapchain images, or potential frames in flight, used by the Vulkan
  renderer

  With the gpu renderer:

  - `SDL_PROP_RENDERER_GPU_DEVICE_POINTER`: the SDL_GPUDevice associated with
  the renderer

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_render.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1357)

  Source: [SDL_render.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-465) · [LMX adapter: image.lm2:48722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48722) · [SDL_render.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-551) · [LMX adapter: image.lm2:48722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48722)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d3c9f24319558dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRendererProperties](https://wiki.libsdl.org/SDL3/SDL_GetRendererProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L58562)

  cancel a pending quit (when SAPP_EVENTTYPE_QUIT_REQUESTED has been received)

  **Call shape [`sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L58562):**

  ```lm2
  image\gpu\sokol\sapp_cancel_quit()
  ```

  **Implementation in header:** [sokol_app.h:14882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14882) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_app.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2253) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_app.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2254) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_20d3718a1efdda46).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2254 (sokol: sapp_cancel_quit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2254) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L58310)

  get default framebuffer color pixel format

  **Call shape [`sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L58310):**

  ```lm2
  image\gpu\sokol\sapp_color_format()
  ```

  **Implementation in header:** [sokol_app.h:14632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14632) · [LMX adapter: image.lm2:58304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58304)

  Source: [sokol_app.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2213) · [LMX adapter: image.lm2:58304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58304) · [sokol_app.h:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2214) · [LMX adapter: image.lm2:58304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58304)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c82c74ae38032841).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2214 (sokol: sapp_color_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2214) · [LMX adapter: image.lm2:58304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58304)

- [`image\gpu\sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L58316)

  get default framebuffer depth pixel format

  **Call shape [`sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L58316):**

  ```lm2
  image\gpu\sokol\sapp_depth_format()
  ```

  **Implementation in header:** [sokol_app.h:14701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14701) · [LMX adapter: image.lm2:58304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58304)

  Source: [sokol_app.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2215) · [LMX adapter: image.lm2:58304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58304) · [sokol_app.h:2216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2216) · [LMX adapter: image.lm2:58304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58304)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fa045acd9bd93e4f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2216 (sokol: sapp_depth_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2216) · [LMX adapter: image.lm2:58304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58304)

- [`image\gpu\sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L58118)

  returns the dpi scaling factor (window pixels to framebuffer pixels)

  **Call shape [`sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L58118):**

  ```lm2
  image\gpu\sokol\sapp_dpi_scale()
  ```

  **Implementation in header:** [sokol_app.h:14713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14713) · [LMX adapter: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58112)

  Source: [sokol_app.h:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2221) · [LMX adapter: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58112) · [sokol_app.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2222) · [LMX adapter: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58112)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9080c6cabed50b03).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2222 (sokol: sapp_dpi_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2222) · [LMX adapter: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58112)

- [`image\gpu\sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L58292)

  get runtime environment information

  **Call shape [`sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L58292):**

  ```lm2
  image\gpu\sokol\sapp_get_environment()
  ```

  **Implementation in header:** [sokol_app.h:15040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15040) · [LMX adapter: image.lm2:58286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58286)

  Source: [sokol_app.h:2198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2198) · [LMX adapter: image.lm2:58286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58286) · [sokol_app.h:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2199) · [LMX adapter: image.lm2:58286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58286)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7fd7ba67608b0f7f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2199 (sokol: sapp_get_environment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2199) · [LMX adapter: image.lm2:58286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58286)

- [`image\gpu\sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L58145)

  GL: get major version

  **Call shape [`sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L58145):**

  ```lm2
  image\gpu\sokol\sapp_gl_get_major_version()
  ```

  **Implementation in header:** [sokol_app.h:15179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15179) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  Source: [sokol_app.h:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2304) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133) · [sokol_app.h:2305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2305) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c4b7cf648a223473).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2305 (sokol: sapp_gl_get_major_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2305) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

- [`image\gpu\sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L58151)

  GL: get minor version

  **Call shape [`sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L58151):**

  ```lm2
  image\gpu\sokol\sapp_gl_get_minor_version()
  ```

  **Implementation in header:** [sokol_app.h:15188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15188) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  Source: [sokol_app.h:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2306) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133) · [sokol_app.h:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2307) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5f5665eced2a0e2a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2307 (sokol: sapp_gl_get_minor_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2307) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

- [`image\gpu\sapp_height`](../../docs/core_catalog/bindings/image.lm2#L58157)

  returns the current framebuffer height in pixels

  **Call shape [`sapp_height`](../../docs/core_catalog/bindings/image.lm2#L58157):**

  ```lm2
  image\gpu\sokol\sapp_height()
  ```

  **Implementation in header:** [sokol_app.h:14624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14624) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  Source: [sokol_app.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2209) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133) · [sokol_app.h:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2210) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_49df59d9cce996ad).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2210 (sokol: sapp_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2210) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

- [`image\gpu\sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L58124)

  same as sapp_height(), but returns float

  **Call shape [`sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L58124):**

  ```lm2
  image\gpu\sokol\sapp_heightf()
  ```

  <a id="worked-capi_92c9b5f64733519e"></a>
  **LMX example · `sapp_heightf`**

  Divide the screen horizontally between two players.

  ```lm2
  float: height := image\gpu\sokol\sapp_heightf()
  float: halfHeight := height / 2.0
  ```

  At 1080 pixels high, each view gets 540 pixels.

  **Implementation in header:** [sokol_app.h:14628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14628) · [LMX adapter: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58112)

  Source: [sokol_app.h:2211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2211) · [LMX adapter: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58112) · [sokol_app.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2212) · [LMX adapter: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58112)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_92c9b5f64733519e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2212 (sokol: sapp_heightf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2212) · [LMX adapter: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58112)

- [`image\gpu\sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L58213)

  returns true when high_dpi was requested and actually running in a high-dpi scenario

  **Call shape [`sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L58213):**

  ```lm2
  image\gpu\sokol\sapp_high_dpi()
  ```

  **Implementation in header:** [sokol_app.h:14709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14709) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  Source: [sokol_app.h:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2219) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201) · [sokol_app.h:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2220) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_61014fbc9ed4db07).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2220 (sokol: sapp_high_dpi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2220) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

- [`image\gpu\sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L58225)

  returns true after sokol-app has been initialized

  **Call shape [`sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L58225):**

  ```lm2
  image\gpu\sokol\sapp_isvalid()
  ```

  **Implementation in header:** [sokol_app.h:14579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14579) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  Source: [sokol_app.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2203) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201) · [sokol_app.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2204) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8258145ffae37235).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2204 (sokol: sapp_isvalid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2204) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

- [`image\gpu\sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L58283)

  return a copy of the sapp_desc structure

  **Call shape [`sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L58283):**

  ```lm2
  image\gpu\sokol\sapp_query_desc()
  ```

  **Implementation in header:** [sokol_app.h:14587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14587) · [LMX adapter: image.lm2:58277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58277)

  Source: [sokol_app.h:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2249) · [LMX adapter: image.lm2:58277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58277) · [sokol_app.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2250) · [LMX adapter: image.lm2:58277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58277)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8357d0cbe844e672).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2250 (sokol: sapp_query_desc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2250) · [LMX adapter: image.lm2:58277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58277)

- [`image\gpu\sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L58574)

  initiate a "hard quit" (quit application without sending SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Call shape [`sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L58574):**

  ```lm2
  image\gpu\sokol\sapp_quit()
  ```

  **Implementation in header:** [sokol_app.h:14886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14886) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_app.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2255) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_app.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2256) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_490a09576b9fb415).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2256 (sokol: sapp_quit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2256) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L58580)

  initiate a "soft quit" (sends SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Call shape [`sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L58580):**

  ```lm2
  image\gpu\sokol\sapp_request_quit()
  ```

  **Implementation in header:** [sokol_app.h:14878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14878) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_app.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2251) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_app.h:2252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2252) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_da473aa61e98e4e4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2252 (sokol: sapp_request_quit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2252) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sapp_run`](../../docs/core_catalog/bindings/image.lm2#L58810)

  special run-function for SOKOL_NO_ENTRY (in standard mode this is an empty stub)

  **Call shape [`sapp_run`](../../docs/core_catalog/bindings/image.lm2#L58810):**

  ```lm2
  image\gpu\sokol\sapp_run(input_desc)
  ```

  **Implementation in header — source variants:** [sokol_app.h:14548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14548) · [LMX adapter: image.lm2:58805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58805) · [sokol_app.h:14574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14574) · [LMX adapter: image.lm2:58805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58805)

  Source: [sokol_app.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2278) · [LMX adapter: image.lm2:58805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58805) · [sokol_app.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2279) · [LMX adapter: image.lm2:58805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58805)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_235e5a78a9c0715a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2279 (sokol: sapp_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2279) · [LMX adapter: image.lm2:58805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58805)

- [`image\gpu\sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L58163)

  get default framebuffer sample count

  **Call shape [`sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L58163):**

  ```lm2
  image\gpu\sokol\sapp_sample_count()
  ```

  **Implementation in header:** [sokol_app.h:14705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14705) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  Source: [sokol_app.h:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2217) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133) · [sokol_app.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2218) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0d9435c8130395e8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2218 (sokol: sapp_sample_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2218) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

<a id="family-context-events"></a>
### Events and frame timing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ask` | Whether closing the application window/tab should request confirmation. |

- [`image\gpu\sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L58568)

  call from inside event callback to consume the current event (don't forward to platform)

  **Call shape [`sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L58568):**

  ```lm2
  image\gpu\sokol\sapp_consume_event()
  ```

  **Implementation in header:** [sokol_app.h:14890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14890) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_app.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2257) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_app.h:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2258) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_80674dcc4a1400e8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2258 (sokol: sapp_consume_event)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2258) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L58549)

  get the current frame counter (for comparison with sapp_event.frame_count)

  **Call shape [`sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L58549):**

  ```lm2
  image\gpu\sokol\sapp_frame_count()
  ```

  **Implementation in header:** [sokol_app.h:14591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14591) · [LMX adapter: image.lm2:58543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58543)

  Source: [sokol_app.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2259) · [LMX adapter: image.lm2:58543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58543) · [sokol_app.h:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2260) · [LMX adapter: image.lm2:58543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58543)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8f6d09523ef35872).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2260 (sokol: sapp_frame_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2260) · [LMX adapter: image.lm2:58543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58543)

- [`image\gpu\sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L58103)

  get an averaged/smoothed frame duration in seconds

  **Call shape [`sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L58103):**

  ```lm2
  image\gpu\sokol\sapp_frame_duration()
  ```

  <a id="worked-capi_a6411ebad487be8d"></a>
  **LMX example · `sapp_frame_duration`**

  Convert average frame duration from seconds to milliseconds.

  ```lm2
  double: seconds := image\gpu\sokol\sapp_frame_duration()
  double: milliseconds := seconds * 1000.0
  ```

  At 60 frames per second each frame takes about 16.67 ms.

  **Implementation in header:** [sokol_app.h:14595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14595) · [LMX adapter: image.lm2:58097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58097)

  Source: [sokol_app.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2261) · [LMX adapter: image.lm2:58097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58097) · [sokol_app.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2262) · [LMX adapter: image.lm2:58097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58097)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a6411ebad487be8d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2262 (sokol: sapp_frame_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2262) · [LMX adapter: image.lm2:58097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58097)

- [`image\gpu\sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L58109)

  get 'raw' unfiltered frame duration in seconds

  **Call shape [`sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L58109):**

  ```lm2
  image\gpu\sokol\sapp_frame_duration_unfiltered()
  ```

  **Implementation in header:** [sokol_app.h:14612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14612) · [LMX adapter: image.lm2:58097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58097)

  Source: [sokol_app.h:2263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2263) · [LMX adapter: image.lm2:58097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58097) · [sokol_app.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2264) · [LMX adapter: image.lm2:58097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58097)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_27d99a95fa7349c7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2264 (sokol: sapp_frame_duration_unfiltered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2264) · [LMX adapter: image.lm2:58097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58097)

- [`image\gpu\sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L57931)

  HTML5: enable or disable the hardwired "Leave Site?" dialog box

  **Call shape [`sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L57931):**

  ```lm2
  image\gpu\sokol\sapp_html5_ask_leave_site(input_ask)
  ```

  **Implementation in header:** [sokol_app.h:15239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15239) · [LMX adapter: image.lm2:57926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57926)

  Source: [sokol_app.h:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2286) · [LMX adapter: image.lm2:57926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57926) · [sokol_app.h:2287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2287) · [LMX adapter: image.lm2:57926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57926)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_115d6c5f6c6f923e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2287 (sokol: sapp_html5_ask_leave_site)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2287) · [LMX adapter: image.lm2:57926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57926)

<a id="family-context-environment"></a>
### Application backend and environment

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pname`, `params` | igloo extension selector and data; pname determines the params layout. |

- [`image\gpu\glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L25752)

  **Call shape [`glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L25752):**

  ```lm2
  image\gpu\sdl\glIglooInterfaceSGIX(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12740) · [LMX adapter: image.lm2:25744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25744) · [gl.xml:16598](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16598)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5016b781c111bbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L58400)

  The compiled API, queryable before the host creates a context/device. Upstream sg_query_backend() instead describes initialized sg_setup state.

  **Call shape [`lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L58400):**

  ```lm2
  image\gpu\sokol\lmx_sokol_compiled_backend()
  ```

  **C implementation:** [sokol_renderer.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Fsrc%2Fsokol_renderer.c&lang=en#line-9)

  Source: [lmx_sokol_backend.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=en#line-7) · [LMX adapter: image.lm2:58393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58393) · [lmx_sokol_backend.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=en#line-9) · [LMX adapter: image.lm2:58393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58393)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d8a3397a06caea26).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L58207)

  GL: return true if the context is GLES

  **Call shape [`sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L58207):**

  ```lm2
  image\gpu\sokol\sapp_gl_is_gles()
  ```

  <a id="worked-capi_e07b2847eda459da"></a>
  **LMX example · `sapp_gl_is_gles`**

  Record the answer from `sapp_gl_is_gles` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sokol\sapp_gl_is_gles()
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [sokol_app.h:15197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15197) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  Source: [sokol_app.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2308) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201) · [sokol_app.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2309) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e07b2847eda459da).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2309 (sokol: sapp_gl_is_gles)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2309) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
