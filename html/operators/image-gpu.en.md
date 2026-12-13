# Graphics and GPU

Graphics and GPU — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56224) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2633) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Devices, contexts and surfaces — 1](image-gpu--context-01.en.md) | 300 |
| [Devices, contexts and surfaces — 2](image-gpu--context-02.en.md) | 20 |
| [Buffers and data transfer](image-gpu--buffers.en.md) | 160 |
| [Textures, images and samplers — 1](image-gpu--textures-01.en.md) | 300 |
| [Textures, images and samplers — 2](image-gpu--textures-02.en.md) | 301 |
| [Textures, images and samplers — 3](image-gpu--textures-03.en.md) | 63 |
| [Shaders, programs and uniforms — 1](image-gpu--shaders-01.en.md) | 301 |
| [Shaders, programs and uniforms — 2](image-gpu--shaders-02.en.md) | 259 |
| [Vertices and attributes — 1](image-gpu--vertices-01.en.md) | 324 |
| [Vertices and attributes — 2](image-gpu--vertices-02.en.md) | 284 |
| [Framebuffers and render targets](image-gpu--framebuffers.en.md) | 157 |
| [Coordinates and transformations](image-gpu--transforms.en.md) | 150 |
| [Color, depth and raster state — 1](image-gpu--raster-state-01.en.md) | 283 |
| [Color, depth and raster state — 2](image-gpu--raster-state-02.en.md) | 62 |
| [Drawing and dispatch — 1](image-gpu--drawing-01.en.md) | 249 |
| [Drawing and dispatch — 2](image-gpu--drawing-02.en.md) | 37 |
| [Commands and graphics pipelines](image-gpu--commands.en.md) | 114 |
| [Pixel processing and convolution](image-gpu--image-processing.en.md) | 113 |
| [GPU synchronization](image-gpu--synchronization.en.md) | 87 |
| [State and result queries](image-gpu--queries.en.md) | 164 |
| [Diagnostics and implementation information](image-gpu--diagnostics.en.md) | 61 |

## Contents

- [Resource loading](#purpose-loading)
- [Geometric primitives](#purpose-geometry)
- [Transform feedback](#purpose-feedback)
- [Surface evaluation and tessellation](#purpose-surfaces)
- [Video resource interoperability](#purpose-interop)
- [Object selection and identifiers](#purpose-selection)
- [Debug text](#purpose-debug-text)
- [Time and frame counters](#purpose-timing)
- [Application arguments](#purpose-arguments)

<a id="purpose-loading"></a>
## Resource loading

Resource loading separates submitting a request from handling arriving data. Initialize the loader, send a request, advance its work regularly and retain the destination buffer until the request completes.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `desc`, `request` | Resource or request description: source, destination and loading options. |
| `h`, `buffer` | Request handle and buffer supplied to the loader. Keep the buffer alive until the request completes. |

- [`image\gpu\sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L57709)

  bind a data buffer to a request (request must not currently have a buffer bound, must be called from response callback

  **Call shape [`sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L57709):**

  ```lm2
  image\gpu\sokol\sfetch_bind_buffer(input_h input_buffer)
  ```

  **Implementation in header:** [sokol_fetch.h:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2748) · [LMX adapter: image.lm2:57701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57701)

  Source: [sokol_fetch.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1105) · [LMX adapter: image.lm2:57701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57701) · [sokol_fetch.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1106) · [LMX adapter: image.lm2:57701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57701)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_29e32547e7c87923).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L59700)

  cancel a request that's in flight (will call response callback with .cancelled + .finished)

  **Call shape [`sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L59700):**

  ```lm2
  image\gpu\sokol\sfetch_cancel(input_h)
  ```

  **Implementation in header:** [sokol_fetch.h:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2795) · [LMX adapter: image.lm2:59695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59695)

  Source: [sokol_fetch.h:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1109) · [LMX adapter: image.lm2:59695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59695) · [sokol_fetch.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1110) · [LMX adapter: image.lm2:59695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59695)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1d1d0999cd245bf5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L59706)

  continue a paused request

  **Call shape [`sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L59706):**

  ```lm2
  image\gpu\sokol\sfetch_continue(input_h)
  ```

  **Implementation in header:** [sokol_fetch.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2785) · [LMX adapter: image.lm2:59695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59695)

  Source: [sokol_fetch.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1113) · [LMX adapter: image.lm2:59695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59695) · [sokol_fetch.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1114) · [LMX adapter: image.lm2:59695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59695)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d57e6fa33b499ea4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L58390)

  get the desc struct that was passed to sfetch_setup()

  **Call shape [`sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L58390):**

  ```lm2
  image\gpu\sokol\sfetch_desc()
  ```

  **Implementation in header:** [sokol_fetch.h:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2679) · [LMX adapter: image.lm2:58384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58384)

  Source: [sokol_fetch.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1091) · [LMX adapter: image.lm2:58384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58384) · [sokol_fetch.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1092) · [LMX adapter: image.lm2:58384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58384)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e030d28b9a93e786).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L58632)

  do per-frame work, moves requests into and out of IO threads, and invokes response-callbacks

  **Call shape [`sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L58632):**

  ```lm2
  image\gpu\sokol\sfetch_dowork()
  ```

  **Implementation in header:** [sokol_fetch.h:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2729) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_fetch.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1102) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_fetch.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1103) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c816a048b9fc50a1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L59680)

  return true if a handle is valid *and* the request is alive

  **Call shape [`sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L59680):**

  ```lm2
  image\gpu\sokol\sfetch_handle_valid(input_h)
  ```

  <a id="worked-capi_a423a31cacd78c04"></a>
  **LMX example · `sfetch_handle_valid`**

  Record the answer from `sfetch_handle_valid` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sokol\sfetch_handle_valid(h)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [sokol_fetch.h:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2693) · [LMX adapter: image.lm2:59674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59674)

  Source: [sokol_fetch.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1100) · [LMX adapter: image.lm2:59674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59674) · [sokol_fetch.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1101) · [LMX adapter: image.lm2:59674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59674)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a423a31cacd78c04).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L58181)

  return the value of the SFETCH_MAX_PATH implementation config value

  **Call shape [`sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L58181):**

  ```lm2
  image\gpu\sokol\sfetch_max_path()
  ```

  **Implementation in header:** [sokol_fetch.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2689) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  Source: [sokol_fetch.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1095) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133) · [sokol_fetch.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1096) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_cd4725b56a252026).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L58187)

  return the max userdata size in number of bytes (SFETCH_MAX_USERDATA_UINT64 * sizeof(uint64_t))

  **Call shape [`sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L58187):**

  ```lm2
  image\gpu\sokol\sfetch_max_userdata_bytes()
  ```

  **Implementation in header:** [sokol_fetch.h:2685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2685) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  Source: [sokol_fetch.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1093) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133) · [sokol_fetch.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1094) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_335889a590959b85).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L59712)

  pause a request (will call response callback each frame with .paused)

  **Call shape [`sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L59712):**

  ```lm2
  image\gpu\sokol\sfetch_pause(input_h)
  ```

  **Implementation in header:** [sokol_fetch.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2775) · [LMX adapter: image.lm2:59695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59695)

  Source: [sokol_fetch.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1111) · [LMX adapter: image.lm2:59695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59695) · [sokol_fetch.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1112) · [LMX adapter: image.lm2:59695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59695)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_33535e37564a56ae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L58927)

  send a fetch-request, get handle to request back

  **Call shape [`sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L58927):**

  ```lm2
  image\gpu\sokol\sfetch_send(input_request)
  ```

  **Implementation in header:** [sokol_fetch.h:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2703) · [LMX adapter: image.lm2:58921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58921)

  Source: [sokol_fetch.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1098) · [LMX adapter: image.lm2:58921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58921) · [sokol_fetch.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1099) · [LMX adapter: image.lm2:58921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58921)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_284b03b8528bb0ac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L58916)

  setup sokol-fetch (can be called on multiple threads)

  **Call shape [`sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L58916):**

  ```lm2
  image\gpu\sokol\sfetch_setup(input_desc)
  ```

  **Implementation in header:** [sokol_fetch.h:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2630) · [LMX adapter: image.lm2:58910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58910)

  Source: [sokol_fetch.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1085) · [LMX adapter: image.lm2:58910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58910) · [sokol_fetch.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1086) · [LMX adapter: image.lm2:58910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58910)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4d0aa44ade260cb3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58638)

  discard a sokol-fetch context

  **Call shape [`sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58638):**

  ```lm2
  image\gpu\sokol\sfetch_shutdown()
  ```

  **Implementation in header:** [sokol_fetch.h:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2658) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_fetch.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1087) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_fetch.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1088) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6ac27dcbe143a197).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L59691)

  clear the 'buffer binding' of a request, returns previous buffer pointer (can be 0), must be called from response callback

  **Call shape [`sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L59691):**

  ```lm2
  image\gpu\sokol\sfetch_unbind_buffer(input_h)
  ```

  **Implementation in header:** [sokol_fetch.h:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2760) · [LMX adapter: image.lm2:59684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59684)

  Source: [sokol_fetch.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1107) · [LMX adapter: image.lm2:59684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59684) · [sokol_fetch.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1108) · [LMX adapter: image.lm2:59684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59684)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a7de266250cd401c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L58255)

  return true if sokol-fetch has been setup

  **Call shape [`sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L58255):**

  ```lm2
  image\gpu\sokol\sfetch_valid()
  ```

  **Implementation in header:** [sokol_fetch.h:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2674) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  Source: [sokol_fetch.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1089) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201) · [sokol_fetch.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1090) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4d8a6f54865540f1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="purpose-geometry"></a>
## Geometric primitives

Primitive generators fill vertex and index arrays. Determine the required sizes, then provide storage for the selected plane, box, sphere, cylinder or torus.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `state`, `params` | Mesh-builder state and shape parameters. |
| `rings`, `sides`, `slices`, `stacks`, `tiles` | Circumferential, vertical or grid subdivisions controlling shape detail. |
| `r`, `g`, `b`, `a` | Geometry color components. |
| `m`, `components`, `vertex_size` | Transform matrix, vertex-component selection and size of one vertex record. |

- [`image\gpu\sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L57880)

  **Call shape [`sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L57880):**

  ```lm2
  image\gpu\sokol\sshape_box_sizes(input_tiles input_vertex_size)
  ```

  **Implementation in header:** [sokol_shape.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-961) · [LMX adapter: image.lm2:57873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57873)

  Source: [sokol_shape.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-541) · [LMX adapter: image.lm2:57873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57873) · [sokol_shape.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-541) · [LMX adapter: image.lm2:57873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57873)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b90bcb20ce8f55e8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L57412)

  **Call shape [`sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L57412):**

  ```lm2
  image\gpu\sokol\sshape_build_box(input_state input_params)
  ```

  **Implementation in header:** [sokol_shape.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1068) · [LMX adapter: image.lm2:57405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57405)

  Source: [sokol_shape.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-531) · [LMX adapter: image.lm2:57405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57405) · [sokol_shape.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-531) · [LMX adapter: image.lm2:57405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57405)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bb138bfb06eac307).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L57424)

  **Call shape [`sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L57424):**

  ```lm2
  image\gpu\sokol\sshape_build_cylinder(input_state input_params)
  ```

  **Implementation in header:** [sokol_shape.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1297) · [LMX adapter: image.lm2:57417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57417)

  Source: [sokol_shape.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-533) · [LMX adapter: image.lm2:57417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57417) · [sokol_shape.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-533) · [LMX adapter: image.lm2:57417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57417)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2f3dfa252e28cfa1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L57437)

  shape builder functions

  **Call shape [`sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L57437):**

  ```lm2
  image\gpu\sokol\sshape_build_plane(input_state input_params)
  ```

  **Implementation in header:** [sokol_shape.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1021) · [LMX adapter: image.lm2:57429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57429)

  Source: [sokol_shape.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-529) · [LMX adapter: image.lm2:57429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57429) · [sokol_shape.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-530) · [LMX adapter: image.lm2:57429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57429)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_88f769846cb783ff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L57449)

  **Call shape [`sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L57449):**

  ```lm2
  image\gpu\sokol\sshape_build_sphere(input_state input_params)
  ```

  **Implementation in header:** [sokol_shape.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1182) · [LMX adapter: image.lm2:57442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57442)

  Source: [sokol_shape.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-532) · [LMX adapter: image.lm2:57442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57442) · [sokol_shape.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-532) · [LMX adapter: image.lm2:57442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57442)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d7ef51bc1e0c4333).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L57461)

  **Call shape [`sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L57461):**

  ```lm2
  image\gpu\sokol\sshape_build_torus(input_state input_params)
  ```

  **Implementation in header:** [sokol_shape.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1388) · [LMX adapter: image.lm2:57454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57454)

  Source: [sokol_shape.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-534) · [LMX adapter: image.lm2:57454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57454) · [sokol_shape.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-534) · [LMX adapter: image.lm2:57454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57454)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b5ece30fe812487b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L61396)

  **Call shape [`sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L61396):**

  ```lm2
  image\gpu\sokol\sshape_color_3b(input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_shape.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-925) · [LMX adapter: image.lm2:61387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61387)

  Source: [sokol_shape.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-560) · [LMX adapter: image.lm2:61387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61387)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b86514e8d10be983).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L56498)

  **Call shape [`sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L56498):**

  ```lm2
  image\gpu\sokol\sshape_color_3f(input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_shape.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-917) · [LMX adapter: image.lm2:56489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56489)

  Source: [sokol_shape.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-558) · [LMX adapter: image.lm2:56489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56489)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2ae104dc3333aff7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L61454)

  **Call shape [`sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L61454):**

  ```lm2
  image\gpu\sokol\sshape_color_4b(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_shape.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-921) · [LMX adapter: image.lm2:61443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61443)

  Source: [sokol_shape.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-559) · [LMX adapter: image.lm2:61443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61443)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_cc5b69f5e5efd334).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L56533)

  helper functions to build packed color value from floats or bytes

  **Call shape [`sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L56533):**

  ```lm2
  image\gpu\sokol\sshape_color_4f(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_shape.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-913) · [LMX adapter: image.lm2:56521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56521)

  Source: [sokol_shape.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-556) · [LMX adapter: image.lm2:56521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56521) · [sokol_shape.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-557) · [LMX adapter: image.lm2:56521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56521)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e44a5a10b236f44b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59212)

  **Call shape [`sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59212):**

  ```lm2
  image\gpu\sokol\sshape_color_vertex_attr_state(input_state)
  ```

  **Implementation in header:** [sokol_shape.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1520) · [LMX adapter: image.lm2:59207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59207)

  Source: [sokol_shape.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-554) · [LMX adapter: image.lm2:59207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59207)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_20d4510bb5648212).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L57914)

  **Call shape [`sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L57914):**

  ```lm2
  image\gpu\sokol\sshape_cylinder_sizes(input_slices input_stacks input_vertex_size)
  ```

  **Implementation in header:** [sokol_shape.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-983) · [LMX adapter: image.lm2:57905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57905)

  Source: [sokol_shape.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-543) · [LMX adapter: image.lm2:57905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57905) · [sokol_shape.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-543) · [LMX adapter: image.lm2:57905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57905)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_57840825797312bf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L59246)

  extract sokol-gfx desc structs and primitive ranges from build state

  **Call shape [`sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L59246):**

  ```lm2
  image\gpu\sokol\sshape_element_range(input_state)
  ```

  **Implementation in header:** [sokol_shape.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1472) · [LMX adapter: image.lm2:59240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59240)

  Source: [sokol_shape.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-546) · [LMX adapter: image.lm2:59240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59240) · [sokol_shape.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-547) · [LMX adapter: image.lm2:59240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59240)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e8fe70b4048cad60).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59198)

  **Call shape [`sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59198):**

  ```lm2
  image\gpu\sokol\sshape_index_buffer_desc(input_state)
  ```

  **Implementation in header:** [sokol_shape.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1461) · [LMX adapter: image.lm2:59193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59193)

  Source: [sokol_shape.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-549) · [LMX adapter: image.lm2:59193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59193)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_10ddf5641d41d16f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L56332)

  adapter function for filling matrix struct from generic float[16] array

  **Call shape [`sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L56332):**

  ```lm2
  image\gpu\sokol\sshape_mat4(input_m)
  ```

  **Implementation in header:** [sokol_shape.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-929) · [LMX adapter: image.lm2:56326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56326)

  Source: [sokol_shape.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-562) · [LMX adapter: image.lm2:56326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56326) · [sokol_shape.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-563) · [LMX adapter: image.lm2:56326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56326)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_33b57831e88b8c83).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L56337)

  **Call shape [`sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L56337):**

  ```lm2
  image\gpu\sokol\sshape_mat4_transpose(input_m)
  ```

  **Implementation in header:** [sokol_shape.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-935) · [LMX adapter: image.lm2:56326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56326)

  Source: [sokol_shape.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-564) · [LMX adapter: image.lm2:56326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56326) · [sokol_shape.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-564) · [LMX adapter: image.lm2:56326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56326)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_06a982e736453aa7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59217)

  **Call shape [`sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59217):**

  ```lm2
  image\gpu\sokol\sshape_normal_vertex_attr_state(input_state)
  ```

  **Implementation in header:** [sokol_shape.h:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1500) · [LMX adapter: image.lm2:59207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59207)

  Source: [sokol_shape.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-552) · [LMX adapter: image.lm2:59207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59207)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_407b8db760dc964e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L57887)

  query required vertex- and index-buffer sizes in bytes

  **Call shape [`sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L57887):**

  ```lm2
  image\gpu\sokol\sshape_plane_sizes(input_tiles input_vertex_size)
  ```

  **Implementation in header:** [sokol_shape.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-950) · [LMX adapter: image.lm2:57873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57873)

  Source: [sokol_shape.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-539) · [LMX adapter: image.lm2:57873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57873) · [sokol_shape.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-540) · [LMX adapter: image.lm2:57873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57873)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_54817bff2d3a6f29).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59222)

  **Call shape [`sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59222):**

  ```lm2
  image\gpu\sokol\sshape_position_vertex_attr_state(input_state)
  ```

  **Implementation in header:** [sokol_shape.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1492) · [LMX adapter: image.lm2:59207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59207)

  Source: [sokol_shape.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-551) · [LMX adapter: image.lm2:59207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59207)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_861820bd17512a5b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L57921)

  **Call shape [`sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L57921):**

  ```lm2
  image\gpu\sokol\sshape_sphere_sizes(input_slices input_stacks input_vertex_size)
  ```

  **Implementation in header:** [sokol_shape.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-972) · [LMX adapter: image.lm2:57905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57905)

  Source: [sokol_shape.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-542) · [LMX adapter: image.lm2:57905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57905) · [sokol_shape.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-542) · [LMX adapter: image.lm2:57905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57905)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e2a9c9a18b8afa52).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59227)

  **Call shape [`sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59227):**

  ```lm2
  image\gpu\sokol\sshape_texcoord_vertex_attr_state(input_state)
  ```

  **Implementation in header:** [sokol_shape.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1510) · [LMX adapter: image.lm2:59207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59207)

  Source: [sokol_shape.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-553) · [LMX adapter: image.lm2:59207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59207)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_02bef11f0222fa28).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L57901)

  **Call shape [`sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L57901):**

  ```lm2
  image\gpu\sokol\sshape_torus_sizes(input_sides input_rings input_vertex_size)
  ```

  **Implementation in header:** [sokol_shape.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-994) · [LMX adapter: image.lm2:57892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57892)

  Source: [sokol_shape.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-544) · [LMX adapter: image.lm2:57892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57892) · [sokol_shape.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-544) · [LMX adapter: image.lm2:57892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57892)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5499efa6c64e373b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59203)

  **Call shape [`sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59203):**

  ```lm2
  image\gpu\sokol\sshape_vertex_buffer_desc(input_state)
  ```

  **Implementation in header:** [sokol_shape.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1450) · [LMX adapter: image.lm2:59193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59193)

  Source: [sokol_shape.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-548) · [LMX adapter: image.lm2:59193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59193)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a106733f86649417).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L59236)

  **Call shape [`sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L59236):**

  ```lm2
  image\gpu\sokol\sshape_vertex_buffer_layout_state(input_state)
  ```

  **Implementation in header:** [sokol_shape.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1485) · [LMX adapter: image.lm2:59231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59231)

  Source: [sokol_shape.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-550) · [LMX adapter: image.lm2:59231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59231)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_021e4618d078fe8c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L59188)

  compute size of vertex given optional components

  **Call shape [`sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L59188):**

  ```lm2
  image\gpu\sokol\sshape_vertex_size(input_components)
  ```

  <a id="worked-capi_a85b158b48f1748e"></a>
  **LMX example · `sshape_vertex_size`**

  Compare the result of `sshape_vertex_size` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := image\gpu\sokol\sshape_vertex_size(components)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [sokol_shape.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-945) · [LMX adapter: image.lm2:59181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59181)

  Source: [sokol_shape.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-536) · [LMX adapter: image.lm2:59181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59181) · [sokol_shape.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-537) · [LMX adapter: image.lm2:59181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59181)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a85b158b48f1748e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="purpose-feedback"></a>
## Transform feedback

Transform feedback records vertex-processing outputs in buffers. Select the outputs and destination buffers, delimit capture and use the captured data in subsequent commands.

<a id="family-feedback-primitive-feedback"></a>
### Processed-primitive feedback buffer

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `size`, `n` | Feedback output array and capacity in elements. Prepare it before enabling feedback mode. |
| `type` | Feedback record layout: coordinates, color and other returned components. |

- [`image\gpu\glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L29977)

  Selection and Feedback

  **Call shape [`glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L29977):**

  ```lm2
  image\gpu\sdl\glFeedbackBuffer(input_size input_type input_buffer)
  ```

  <a id="worked-capi_69a1dc77e914d539"></a>
  **LMX example · `glFeedbackBuffer`**

  Count calls to `glFeedbackBuffer` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glFeedbackBuffer(size givenType buffer)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1466) · [LMX adapter: image.lm2:29966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29966) · [SDL_opengl.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1470) · [LMX adapter: image.lm2:29966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29966)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69a1dc77e914d539).

  **Further reading:** [DevDocs: glFeedbackBuffer](https://devdocs.io/opengl~2.1/glfeedbackbuffer.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L29992)

  **Call shape [`glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L29992):**

  ```lm2
  image\gpu\sdl\glFeedbackBufferxOES(input_n input_type input_buffer)
  ```

  Source: [SDL_opengl_glext.h:5573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5573) · [LMX adapter: image.lm2:29982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29982) · [gl.xml:12126](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d71dd14c166926d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-capture"></a>
### Controlling vertex-output capture

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `primitiveMode` | Primitive category captured by BeginTransformFeedback: points, lines or triangles. End/Pause/Resume operate on the current capture without arguments. |

- [`image\gpu\glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L5102)

  **Call shape [`glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L5102):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedback(input_primitiveMode)
  ```

  <a id="worked-capi_794737f03d20cd01"></a>
  **LMX example · `glBeginTransformFeedback`**

  Call `glBeginTransformFeedback` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glBeginTransformFeedback(primitiveMode)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl_glext.h:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1508) · [LMX adapter: image.lm2:5097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5097) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_794737f03d20cd01).

  **Further reading:** [DevDocs: glBeginTransformFeedback](https://devdocs.io/opengl~4/glbegintransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L5107)

  **Call shape [`glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L5107):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedbackEXT(input_primitiveMode)
  ```

  Source: [SDL_opengl_glext.h:9022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9022) · [LMX adapter: image.lm2:5097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5097) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d728824b544aa206).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L5112)

  **Call shape [`glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L5112):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedbackNV(input_primitiveMode)
  ```

  Source: [SDL_opengl_glext.h:11728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11728) · [LMX adapter: image.lm2:5097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5097) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bf24e74ec6b96ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48233)

  **Call shape [`glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48233):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedback()
  ```

  Source: [SDL_opengl_glext.h:1509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1509) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de1bc631691c9218).

  **Further reading:** [DevDocs: glEndTransformFeedback](https://devdocs.io/opengl~4/glbegintransformfeedback.xhtml#glEndTransformFeedback) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L48238)

  **Call shape [`glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L48238):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedbackEXT()
  ```

  Source: [SDL_opengl_glext.h:9023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9023) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b125896be102a816).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48243)

  **Call shape [`glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48243):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedbackNV()
  ```

  Source: [SDL_opengl_glext.h:11729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11729) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78540e94b7710381).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48293)

  **Call shape [`glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48293):**

  ```lm2
  image\gpu\sdl\glPauseTransformFeedback()
  ```

  Source: [SDL_opengl_glext.h:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2094) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab0c6bf432195381).

  **Further reading:** [DevDocs: glPauseTransformFeedback](https://devdocs.io/opengl~4/glpausetransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48298)

  **Call shape [`glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48298):**

  ```lm2
  image\gpu\sdl\glPauseTransformFeedbackNV()
  ```

  Source: [SDL_opengl_glext.h:11761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11761) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc78e098182d06ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48333)

  **Call shape [`glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48333):**

  ```lm2
  image\gpu\sdl\glResumeTransformFeedback()
  ```

  Source: [SDL_opengl_glext.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2095) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9158146a2012d095).

  **Further reading:** [DevDocs: glResumeTransformFeedback](https://devdocs.io/opengl~4/glresumetransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48338)

  **Call shape [`glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48338):**

  ```lm2
  image\gpu\sdl\glResumeTransformFeedbackNV()
  ```

  Source: [SDL_opengl_glext.h:11762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11762) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_560a204f6b4ecc43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-outputs"></a>
### Selecting outputs and destination buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `size`, `length` | For Get*Varying, size returns the variable’s element count and length its name length. For TransformFeedbackBufferRange, size is the bound range’s byte length. |
| `program`, `xfb` | Program providing vertex-stage outputs, or transform-feedback object. |
| `varyings`, `name`, `attribs`, `locations`, `location`, `bufstreams`, `count` | Names or indices of outputs to capture and their count. locations/attribs select outputs; bufstreams assigns streams. |
| `buffer`, `bufferMode`, `index`, `nbuffers` | Destination buffer, interleaved/separate storage mode and binding index. nbuffers counts buffer descriptions. |
| `offset` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `bufSize`, `type` | Name-buffer capacity, actual name length and queried variable type. |

- [`image\gpu\glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L44198)

  **Call shape [`glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L44198):**

  ```lm2
  image\gpu\sdl\glActiveVaryingNV(input_program input_name)
  ```

  Source: [SDL_opengl_glext.h:11735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11735) · [LMX adapter: image.lm2:44191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44191) · [gl.xml:7252](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7252)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ded9bbce6353872).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L43377)

  **Call shape [`glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L43377):**

  ```lm2
  image\gpu\sdl\glGetActiveVaryingNV(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Source: [SDL_opengl_glext.h:11737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11737) · [LMX adapter: image.lm2:43360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43360) · [gl.xml:13154](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13154)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4409ef4827000905).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L43388)

  **Call shape [`glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L43388):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVarying(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Source: [SDL_opengl_glext.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1513) · [LMX adapter: image.lm2:43360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43360) · [gl.xml:15745](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15745)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f61c1f2010ee61e).

  **Further reading:** [DevDocs: glGetTransformFeedbackVarying](https://devdocs.io/opengl~4/glgettransformfeedbackvarying.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L43399)

  **Call shape [`glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L43399):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVaryingEXT(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Source: [SDL_opengl_glext.h:9028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9028) · [LMX adapter: image.lm2:43360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43360) · [gl.xml:15756](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15756)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ae1cd954221c000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L43920)

  **Call shape [`glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L43920):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVaryingNV(input_program input_index input_location)
  ```

  Source: [SDL_opengl_glext.h:11738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11738) · [LMX adapter: image.lm2:43911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43911) · [gl.xml:15767](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15767)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60a39b3dddf81d85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L44187)

  **Call shape [`glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L44187):**

  ```lm2
  image\gpu\sdl\glGetVaryingLocationNV(input_program input_name)
  ```

  <a id="worked-capi_8c892fc37d2a92d3"></a>
  **LMX example · `glGetVaryingLocationNV`**

  Collect the inputs of `glGetVaryingLocationNV` in one method description.

  ```lm2
  ReadGlGetVaryingLocationNV:
      image\gpu\sdl\GLuint: program
      const: @image\gpu\sdl\GLchar: name
      return: image\gpu\sdl\GLAPI_GLint_APIENTRY
      run:
          return: image\gpu\sdl\glGetVaryingLocationNV(program name)
  ```

  Calling `run` yields a `GLAPI_GLint_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:11736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11736) · [LMX adapter: image.lm2:44148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44148) · [gl.xml:15957](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15957)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c892fc37d2a92d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L30698)

  **Call shape [`glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L30698):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackAttribsNV(input_count input_attribs input_bufferMode)
  ```

  Source: [SDL_opengl_glext.h:11730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11730) · [LMX adapter: image.lm2:30689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30689) · [gl.xml:25688](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25688)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28a94f5e48085a6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L9599)

  **Call shape [`glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L9599):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackBufferBase(input_xfb input_index input_buffer)
  ```

  Source: [SDL_opengl_glext.h:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3019) · [LMX adapter: image.lm2:9590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9590) · [glTransformFeedbackBufferBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTransformFeedbackBufferBase.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8bd04977e7a4846).

  **Further reading:** [DevDocs: glTransformFeedbackBufferBase](https://devdocs.io/opengl~4/gltransformfeedbackbufferbase.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L43716)

  **Call shape [`glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L43716):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackBufferRange(input_xfb input_index input_buffer input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:3020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3020) · [LMX adapter: image.lm2:43703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43703) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_72a27dc53e1d78dd).

  **Further reading:** [DevDocs: glTransformFeedbackBufferRange](https://devdocs.io/opengl~4/gltransformfeedbackbufferrange.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L30716)

  **Call shape [`glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L30716):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackStreamAttribsNV(input_count input_attribs input_nbuffers input_bufstreams input_bufferMode)
  ```

  Source: [SDL_opengl_glext.h:11739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11739) · [LMX adapter: image.lm2:30703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30703) · [gl.xml:25708](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25708)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2fc9d0c135bf840c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L41279)

  **Call shape [`glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L41279):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryings(input_program input_count input_varyings input_bufferMode)
  ```

  Source: [SDL_opengl_glext.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1512) · [LMX adapter: image.lm2:41268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41268) · [gl.xml:25716](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25716)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6df4732aa48fdfc4).

  **Further reading:** [DevDocs: glTransformFeedbackVaryings](https://devdocs.io/opengl~4/gltransformfeedbackvaryings.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L41287)

  **Call shape [`glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L41287):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryingsEXT(input_program input_count input_varyings input_bufferMode)
  ```

  Source: [SDL_opengl_glext.h:9027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9027) · [LMX adapter: image.lm2:41268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41268) · [gl.xml:25724](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25724)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ebbf81d0149b5dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L41637)

  **Call shape [`glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L41637):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryingsNV(input_program input_count input_locations input_bufferMode)
  ```

  Source: [SDL_opengl_glext.h:11734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11734) · [LMX adapter: image.lm2:41626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41626) · [gl.xml:25732](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25732)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73666372c3842a65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-reuse"></a>
### Drawing captured results

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id` | Transform-feedback object containing previously captured vertices. |
| `mode`, `stream`, `instancecount` | Primitive mode, selected stream and draw instance count. |

- [`image\gpu\glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L23472)

  **Call shape [`glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L23472):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedback(input_mode input_id)
  ```

  <a id="worked-capi_1040d0cb0e0793c5"></a>
  **LMX example · `glDrawTransformFeedback`**

  Count calls to `glDrawTransformFeedback` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glDrawTransformFeedback(mode id)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2096) · [LMX adapter: image.lm2:23463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23463) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1040d0cb0e0793c5).

  **Further reading:** [DevDocs: glDrawTransformFeedback](https://devdocs.io/opengl~4/gldrawtransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L23493)

  **Call shape [`glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L23493):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackEXT(input_mode input_id)
  ```

  Source: [SDL_opengles2_gl2ext.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1402) · [LMX adapter: image.lm2:23484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23484) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8db91860aed816ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L24208)

  **Call shape [`glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L24208):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackInstanced(input_mode input_id input_instancecount)
  ```

  Source: [SDL_opengl_glext.h:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2458) · [LMX adapter: image.lm2:24197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24197) · [glDrawTransformFeedbackInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48e218ba4f593c3e).

  **Further reading:** [DevDocs: glDrawTransformFeedbackInstanced](https://devdocs.io/opengl~4/gldrawtransformfeedbackinstanced.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L24223)

  **Call shape [`glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L24223):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackInstancedEXT(input_mode input_id input_instancecount)
  ```

  Source: [SDL_opengles2_gl2ext.h:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1403) · [LMX adapter: image.lm2:24212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24212) · [glDrawTransformFeedbackInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f9fb5efd40009dbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L23480)

  **Call shape [`glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L23480):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackNV(input_mode input_id)
  ```

  Source: [SDL_opengl_glext.h:11763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11763) · [LMX adapter: image.lm2:23463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23463) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78b84074e5a3917c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L24547)

  **Call shape [`glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L24547):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackStream(input_mode input_id input_stream)
  ```

  Source: [SDL_opengl_glext.h:2097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2097) · [LMX adapter: image.lm2:24535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24535) · [glDrawTransformFeedbackStream.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackStream.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_496f55aea08673c0).

  **Further reading:** [DevDocs: glDrawTransformFeedbackStream](https://devdocs.io/opengl~4/gldrawtransformfeedbackstream.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L24743)

  **Call shape [`glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L24743):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackStreamInstanced(input_mode input_id input_stream input_instancecount)
  ```

  Source: [SDL_opengl_glext.h:2459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2459) · [LMX adapter: image.lm2:24729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24729) · [glDrawTransformFeedbackStreamInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackStreamInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be00e1f6d12d45b3).

  **Further reading:** [DevDocs: glDrawTransformFeedbackStreamInstanced](https://devdocs.io/opengl~4/gldrawtransformfeedbackstreaminstanced.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-objects"></a>
### Transform-feedback objects and state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `ids`, `xfb`, `n` | Transform-feedback object, or object array and count. Creation fills the ID array; deletion reads it. |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `pname`, `param` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `index` | Buffer-binding index to query. |

- [`image\gpu\glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L23584)

  **Call shape [`glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L23584):**

  ```lm2
  image\gpu\sdl\glBindTransformFeedback(input_target input_id)
  ```

  Source: [SDL_opengl_glext.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2090) · [LMX adapter: image.lm2:23556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23556) · [glBindTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7dbe54fa29b426b).

  **Further reading:** [DevDocs: glBindTransformFeedback](https://devdocs.io/opengl~4/glbindtransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L23590)

  **Call shape [`glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L23590):**

  ```lm2
  image\gpu\sdl\glBindTransformFeedbackNV(input_target input_id)
  ```

  Source: [SDL_opengl_glext.h:11757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11757) · [LMX adapter: image.lm2:23556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23556) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c69a9d6d12a5c4f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30365)

  **Call shape [`glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30365):**

  ```lm2
  image\gpu\sdl\glCreateTransformFeedbacks(input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:3018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3018) · [LMX adapter: image.lm2:30358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30358) · [glCreateTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateTransformFeedbacks.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_276c5977203af395).

  **Further reading:** [DevDocs: glCreateTransformFeedbacks](https://devdocs.io/opengl~4/glcreatetransformfeedbacks.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30839)

  **Call shape [`glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30839):**

  ```lm2
  image\gpu\sdl\glDeleteTransformFeedbacks(input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2091) · [LMX adapter: image.lm2:30814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30814) · [glDeleteTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTransformFeedbacks.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_658ce86beb49197d).

  **Further reading:** [DevDocs: glDeleteTransformFeedbacks](https://devdocs.io/opengl~4/gldeletetransformfeedbacks.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L30845)

  **Call shape [`glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L30845):**

  ```lm2
  image\gpu\sdl\glDeleteTransformFeedbacksNV(input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:11758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11758) · [LMX adapter: image.lm2:30814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30814) · [glDeleteTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTransformFeedbacks.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3e6a929f9c00245).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30389)

  **Call shape [`glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30389):**

  ```lm2
  image\gpu\sdl\glGenTransformFeedbacks(input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2092) · [LMX adapter: image.lm2:30358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30358) · [glGenTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTransformFeedbacks.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91b1b1531e7d923f).

  **Further reading:** [DevDocs: glGenTransformFeedbacks](https://devdocs.io/opengl~4/glgentransformfeedbacks.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L30395)

  **Call shape [`glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L30395):**

  ```lm2
  image\gpu\sdl\glGenTransformFeedbacksNV(input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:11759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11759) · [LMX adapter: image.lm2:30358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30358) · [glGenTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTransformFeedbacks.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cedb857cb3dce773).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L34847)

  **Call shape [`glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L34847):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbacki64_v(input_xfb input_pname input_index input_param)
  ```

  Source: [SDL_opengl_glext.h:3023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3023) · [LMX adapter: image.lm2:34833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34833) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_530dccaa29b4296a).

  **Further reading:** [DevDocs: glGetTransformFeedbacki64_v](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbacki64_v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L34828)

  **Call shape [`glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L34828):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbacki_v(input_xfb input_pname input_index input_param)
  ```

  Source: [SDL_opengl_glext.h:3022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3022) · [LMX adapter: image.lm2:34814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34814) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ececf2be88d287cd).

  **Further reading:** [DevDocs: glGetTransformFeedbacki_v](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbacki_v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L35872)

  **Call shape [`glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L35872):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackiv(input_xfb input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3021) · [LMX adapter: image.lm2:35860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35860) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c98c7b2e70a026ad).

  **Further reading:** [DevDocs: glGetTransformFeedbackiv](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbackiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L8564)

  **Call shape [`glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L8564):**

  ```lm2
  image\gpu\sdl\glIsTransformFeedback(input_id)
  ```

  <a id="worked-capi_804a145b1a094811"></a>
  **LMX example · `glIsTransformFeedback`**

  Collect the inputs of `glIsTransformFeedback` in one method description.

  ```lm2
  ReadGlIsTransformFeedback:
      image\gpu\sdl\GLuint: id
      return: image\gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image\gpu\sdl\glIsTransformFeedback(id)
  ```

  Calling `run` yields a `GLAPI_GLboolean_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2093) · [LMX adapter: image.lm2:8539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8539) · [glIsTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_804a145b1a094811).

  **Further reading:** [DevDocs: glIsTransformFeedback](https://devdocs.io/opengl~4/glistransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L8569)

  **Call shape [`glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L8569):**

  ```lm2
  image\gpu\sdl\glIsTransformFeedbackNV(input_id)
  ```

  Source: [SDL_opengl_glext.h:11760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11760) · [LMX adapter: image.lm2:8539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8539) · [glIsTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07788fe4cab6ebe6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-surfaces"></a>
## Surface evaluation and tessellation

These operations describe parametric surfaces and subdivision settings. Control points define the shape; the selected evaluation mode determines the resulting drawing primitives.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ustride`, `vstride`, `packed` | Map1/Map2 strides use array elements. MapControlPointsNV ustride/vstride uses bytes, and packed selects densely ordered control points. |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `points`, `coords`, `values` | Control points for a parametric curve/surface, or patch parameter values. |
| `u`, `v`, `u1`, `u2`, `v1`, `v2`, `w1`, `w2` | Parametric coordinates and per-axis domain bounds. |
| `stride`, `wstride`, `order`, `uorder`, `vorder`, `worder` | Control-point spacing in array elements and control-point count along each axis. |
| `i`, `j`, `i1`, `i2`, `j1`, `j2`, `un`, `vn`, `n`, `factor` | Grid indices/bounds and subdivisions. factor specifies tessellation density. |
| `mode`, `type`, `equation`, `mask`, `index`, `pname`, `param`, `params`, `value` | Evaluation mode, selected surface/patch parameter and its value. equation supplies clipping-plane coefficients; packed is a packed value. |

- [`image\gpu\glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L3670)

  **Call shape [`glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L3670):**

  ```lm2
  image\gpu\sdl\glDeformSGIX(input_mask)
  ```

  Source: [SDL_opengl_glext.h:12830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12830) · [LMX adapter: image.lm2:3660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3660) · [gl.xml:10669](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10669)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e03489b20be1a62f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L13281)

  **Call shape [`glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L13281):**

  ```lm2
  image\gpu\sdl\glDeformationMap3dSGIX(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_w1 input_w2 input_wstride input_worder input_points)
  ```

  Source: [SDL_opengl_glext.h:12828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12828) · [LMX adapter: image.lm2:13250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13250) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a116dde71c8b8b43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L18975)

  **Call shape [`glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L18975):**

  ```lm2
  image\gpu\sdl\glDeformationMap3fSGIX(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_w1 input_w2 input_wstride input_worder input_points)
  ```

  Source: [SDL_opengl_glext.h:12829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12829) · [LMX adapter: image.lm2:18944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18944) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_74e0b11ade6363e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L4380)

  **Call shape [`glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L4380):**

  ```lm2
  image\gpu\sdl\glEvalCoord1d(input_u)
  ```

  Source: [SDL_opengl.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1424) · [LMX adapter: image.lm2:4374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4374) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a64f8ac7be1306ed).

  **Further reading:** [DevDocs: glEvalCoord1d](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L49136)

  **Call shape [`glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L49136):**

  ```lm2
  image\gpu\sdl\glEvalCoord1dv(input_u)
  ```

  Source: [SDL_opengl.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1427) · [LMX adapter: image.lm2:49130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49130) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3c4fc845653dd07).

  **Further reading:** [DevDocs: glEvalCoord1dv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L6603)

  **Call shape [`glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L6603):**

  ```lm2
  image\gpu\sdl\glEvalCoord1f(input_u)
  ```

  Source: [SDL_opengl.h:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1425) · [LMX adapter: image.lm2:6597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6597) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ccb486a08f72e1d9).

  **Further reading:** [DevDocs: glEvalCoord1f](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L49603)

  **Call shape [`glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L49603):**

  ```lm2
  image\gpu\sdl\glEvalCoord1fv(input_u)
  ```

  Source: [SDL_opengl.h:1428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1428) · [LMX adapter: image.lm2:49597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49597) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8cf0521d5d4cda6).

  **Further reading:** [DevDocs: glEvalCoord1fv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L5797)

  **Call shape [`glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L5797):**

  ```lm2
  image\gpu\sdl\glEvalCoord1xOES(input_u)
  ```

  Source: [SDL_opengl_glext.h:5569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5569) · [LMX adapter: image.lm2:5792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5792) · [gl.xml:11952](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11952)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de821ce8e34c66d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L49333)

  **Call shape [`glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L49333):**

  ```lm2
  image\gpu\sdl\glEvalCoord1xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5570) · [LMX adapter: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49328) · [gl.xml:11956](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11956)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f1e13d368ee1a55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L4393)

  **Call shape [`glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L4393):**

  ```lm2
  image\gpu\sdl\glEvalCoord2d(input_u input_v)
  ```

  Source: [SDL_opengl.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1430) · [LMX adapter: image.lm2:4384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4384) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95aeb6079ae64946).

  **Further reading:** [DevDocs: glEvalCoord2d](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L49142)

  **Call shape [`glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L49142):**

  ```lm2
  image\gpu\sdl\glEvalCoord2dv(input_u)
  ```

  Source: [SDL_opengl.h:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1433) · [LMX adapter: image.lm2:49130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49130) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68ed0921cbb5ca37).

  **Further reading:** [DevDocs: glEvalCoord2dv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L6616)

  **Call shape [`glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L6616):**

  ```lm2
  image\gpu\sdl\glEvalCoord2f(input_u input_v)
  ```

  Source: [SDL_opengl.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1431) · [LMX adapter: image.lm2:6607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6607) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39e511e01d3a8f1b).

  **Further reading:** [DevDocs: glEvalCoord2f](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L49609)

  **Call shape [`glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L49609):**

  ```lm2
  image\gpu\sdl\glEvalCoord2fv(input_u)
  ```

  Source: [SDL_opengl.h:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1434) · [LMX adapter: image.lm2:49597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49597) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afc0df96cf6af7b1).

  **Further reading:** [DevDocs: glEvalCoord2fv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L5808)

  **Call shape [`glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L5808):**

  ```lm2
  image\gpu\sdl\glEvalCoord2xOES(input_u input_v)
  ```

  Source: [SDL_opengl_glext.h:5571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5571) · [LMX adapter: image.lm2:5801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5801) · [gl.xml:11982](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11982)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_921d1ce6127790d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49338)

  **Call shape [`glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49338):**

  ```lm2
  image\gpu\sdl\glEvalCoord2xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5572) · [LMX adapter: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49328) · [gl.xml:11987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3389d434f8c5978).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L5309)

  **Call shape [`glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L5309):**

  ```lm2
  image\gpu\sdl\glEvalMapsNV(input_target input_mode)
  ```

  Source: [SDL_opengl_glext.h:10233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10233) · [LMX adapter: image.lm2:5302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5302) · [gl.xml:11991](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11991)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6ea2dda121efc4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L19966)

  **Call shape [`glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L19966):**

  ```lm2
  image\gpu\sdl\glEvalMesh1(input_mode input_i1 input_i2)
  ```

  Source: [SDL_opengl.h:1448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1448) · [LMX adapter: image.lm2:19956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19956) · [glEvalMesh.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalMesh.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb00eb7ca95eff01).

  **Further reading:** [DevDocs: glEvalMesh1](https://devdocs.io/opengl~2.1/glevalmesh1.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L20090)

  **Call shape [`glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L20090):**

  ```lm2
  image\gpu\sdl\glEvalMesh2(input_mode input_i1 input_i2 input_j1 input_j2)
  ```

  Source: [SDL_opengl.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1450) · [LMX adapter: image.lm2:20076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20076) · [glEvalMesh.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalMesh.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1dd2024079a2d94).

  **Further reading:** [DevDocs: glEvalMesh2](https://devdocs.io/opengl~2.1/glevalmesh.xml#glEvalMesh2) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L7165)

  **Call shape [`glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L7165):**

  ```lm2
  image\gpu\sdl\glEvalPoint1(input_i)
  ```

  Source: [SDL_opengl.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1444) · [LMX adapter: image.lm2:7155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7155) · [glEvalPoint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalPoint.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a3df4d89ab5d012).

  **Further reading:** [DevDocs: glEvalPoint1](https://devdocs.io/opengl~2.1/glevalpoint.xml#glEvalPoint1) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L7176)

  **Call shape [`glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L7176):**

  ```lm2
  image\gpu\sdl\glEvalPoint2(input_i input_j)
  ```

  Source: [SDL_opengl.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1446) · [LMX adapter: image.lm2:7169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7169) · [glEvalPoint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalPoint.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8ef124f9ea7a474).

  **Further reading:** [DevDocs: glEvalPoint2](https://devdocs.io/opengl~2.1/glevalpoint2.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L48253)

  **Call shape [`glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L48253):**

  ```lm2
  image\gpu\sdl\glEvaluateDepthValuesARB()
  ```

  <a id="worked-capi_36934106ae02bb12"></a>
  **LMX example · `glEvaluateDepthValuesARB`**

  Count calls to `glEvaluateDepthValuesARB` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glEvaluateDepthValuesARB()
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:4302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4302) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36934106ae02bb12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L3675)

  **Call shape [`glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L3675):**

  ```lm2
  image\gpu\sdl\glLoadIdentityDeformationMapSGIX(input_mask)
  ```

  Source: [SDL_opengl_glext.h:12831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12831) · [LMX adapter: image.lm2:3660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3660) · [gl.xml:17344](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17344)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7772f3cdd009442).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1d`](../../docs/core_catalog/bindings/image.lm2#L13351)

  Evaluators

  **Call shape [`glMap1d`](../../docs/core_catalog/bindings/image.lm2#L13351):**

  ```lm2
  image\gpu\sdl\glMap1d(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Source: [SDL_opengl.h:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1400) · [LMX adapter: image.lm2:13328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13328) · [SDL_opengl.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1404) · [LMX adapter: image.lm2:13328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13328)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fd658bc35d39cf6).

  **Further reading:** [DevDocs: glMap1d](https://devdocs.io/opengl~2.1/glmap1.xml#glMap1d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1f`](../../docs/core_catalog/bindings/image.lm2#L19044)

  **Call shape [`glMap1f`](../../docs/core_catalog/bindings/image.lm2#L19044):**

  ```lm2
  image\gpu\sdl\glMap1f(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Source: [SDL_opengl.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1407) · [LMX adapter: image.lm2:19022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19022) · [glMap1.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap1.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3f66c8dfdfb521e).

  **Further reading:** [DevDocs: glMap1f](https://devdocs.io/opengl~2.1/glmap1.xml#glMap1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L18541)

  **Call shape [`glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L18541):**

  ```lm2
  image\gpu\sdl\glMap1xOES(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Source: [SDL_opengl_glext.h:5585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5585) · [LMX adapter: image.lm2:18526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18526) · [gl.xml:17487](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17487)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43acdef80ecfc02b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2d`](../../docs/core_catalog/bindings/image.lm2#L13323)

  **Call shape [`glMap2d`](../../docs/core_catalog/bindings/image.lm2#L13323):**

  ```lm2
  image\gpu\sdl\glMap2d(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Source: [SDL_opengl.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1411) · [LMX adapter: image.lm2:13286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13286) · [glMap2.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap2.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1177683a7d49e711).

  **Further reading:** [DevDocs: glMap2d](https://devdocs.io/opengl~2.1/glmap2.xml#glMap2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2f`](../../docs/core_catalog/bindings/image.lm2#L19017)

  **Call shape [`glMap2f`](../../docs/core_catalog/bindings/image.lm2#L19017):**

  ```lm2
  image\gpu\sdl\glMap2f(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Source: [SDL_opengl.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1415) · [LMX adapter: image.lm2:18980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18980) · [glMap2.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap2.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84ea7c16661f6cd1).

  **Further reading:** [DevDocs: glMap2f](https://devdocs.io/opengl~2.1/glmap2.xml#glMap2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L18569)

  **Call shape [`glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L18569):**

  ```lm2
  image\gpu\sdl\glMap2xOES(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Source: [SDL_opengl_glext.h:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5586) · [LMX adapter: image.lm2:18546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18546) · [gl.xml:17524](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17524)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48d593ee93588f17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L27665)

  **Call shape [`glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L27665):**

  ```lm2
  image\gpu\sdl\glMapGrid1d(input_un input_u1 input_u2)
  ```

  Source: [SDL_opengl.h:1436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1436) · [LMX adapter: image.lm2:27656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27656) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c52c6ea0b3023c5).

  **Further reading:** [DevDocs: glMapGrid1d](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid1d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L28047)

  **Call shape [`glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L28047):**

  ```lm2
  image\gpu\sdl\glMapGrid1f(input_un input_u1 input_u2)
  ```

  Source: [SDL_opengl.h:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1437) · [LMX adapter: image.lm2:28038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28038) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_370815cd738862fb).

  **Further reading:** [DevDocs: glMapGrid1f](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L27977)

  **Call shape [`glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L27977):**

  ```lm2
  image\gpu\sdl\glMapGrid1xOES(input_n input_u1 input_u2)
  ```

  Source: [SDL_opengl_glext.h:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5587) · [LMX adapter: image.lm2:27968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27968) · [gl.xml:17596](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17596)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c05a79ab1bd0d505).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L27719)

  **Call shape [`glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L27719):**

  ```lm2
  image\gpu\sdl\glMapGrid2d(input_un input_u1 input_u2 input_vn input_v1 input_v2)
  ```

  Source: [SDL_opengl.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1439) · [LMX adapter: image.lm2:27704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27704) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_806237beadb61246).

  **Further reading:** [DevDocs: glMapGrid2d](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L28118)

  **Call shape [`glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L28118):**

  ```lm2
  image\gpu\sdl\glMapGrid2f(input_un input_u1 input_u2 input_vn input_v1 input_v2)
  ```

  Source: [SDL_opengl.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1441) · [LMX adapter: image.lm2:28103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28103) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edaf50311ce7efb5).

  **Further reading:** [DevDocs: glMapGrid2f](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L27995)

  **Call shape [`glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L27995):**

  ```lm2
  image\gpu\sdl\glMapGrid2xOES(input_n input_u1 input_u2 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:5588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5588) · [LMX adapter: image.lm2:27982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27982) · [gl.xml:17622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9d98255d71a9b4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17986)

  **Call shape [`glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17986):**

  ```lm2
  image\gpu\sdl\glMapParameterfvNV(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10227) · [LMX adapter: image.lm2:17948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17948)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0214383baa1986c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L18164)

  **Call shape [`glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L18164):**

  ```lm2
  image\gpu\sdl\glMapParameterivNV(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10226) · [LMX adapter: image.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9263cf610b970f4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L26677)

  **Call shape [`glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L26677):**

  ```lm2
  image\gpu\sdl\glPatchParameterfv(input_pname input_values)
  ```

  Source: [SDL_opengl_glext.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2089) · [LMX adapter: image.lm2:26668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26668) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_597336087d6d6c52).

  **Further reading:** [DevDocs: glPatchParameterfv](https://devdocs.io/opengl~4/glpatchparameter.xhtml#glPatchParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L19246)

  **Call shape [`glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L19246):**

  ```lm2
  image\gpu\sdl\glPatchParameteri(input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:2088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2088) · [LMX adapter: image.lm2:19232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19232) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7c9e1cb7fbd5ef8).

  **Further reading:** [DevDocs: glPatchParameteri](https://devdocs.io/opengl~4/glpatchparameter.xhtml#glPatchParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L19258)

  **Call shape [`glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L19258):**

  ```lm2
  image\gpu\sdl\glPatchParameteriEXT(input_pname input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2096) · [LMX adapter: image.lm2:19250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19250) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_309c7cae4d7f8ae6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L19265)

  **Call shape [`glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L19265):**

  ```lm2
  image\gpu\sdl\glPatchParameteriOES(input_pname input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-569) · [LMX adapter: image.lm2:19250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19250) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ed481da0a19364b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L49094)

  **Call shape [`glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L49094):**

  ```lm2
  image\gpu\sdl\glReferencePlaneSGIX(input_equation)
  ```

  Source: [SDL_opengl_glext.h:12841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12841) · [LMX adapter: image.lm2:49089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49089) · [gl.xml:22492](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22492)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4855ab9fd2d412f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L6021)

  **Call shape [`glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L6021):**

  ```lm2
  image\gpu\sdl\glTessellationFactorAMD(input_factor)
  ```

  Source: [SDL_opengl_glext.h:6104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6104) · [LMX adapter: image.lm2:6011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6011) · [gl.xml:23837](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23837)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5969220804cdade).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L4923)

  **Call shape [`glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L4923):**

  ```lm2
  image\gpu\sdl\glTessellationModeAMD(input_mode)
  ```

  Source: [SDL_opengl_glext.h:6105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6105) · [LMX adapter: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4872) · [gl.xml:23841](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23841)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1985da7e11d5948).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L24009)

  **Call shape [`glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L24009):**

  ```lm2
  image\gpu\sdl\glMapControlPointsNV(input_target input_index input_type input_ustride input_vstride input_uorder input_vorder input_packed input_points)
  ```

  Source: [SDL_opengl_glext.h:10225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10225) · [LMX adapter: image.lm2:23987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23987) · [gl.xml:17570](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17570)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de052b7a76ee7a29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L18606)

  **Call shape [`glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L18606):**

  ```lm2
  image\gpu\sdl\glPNTrianglesfATI(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6559) · [LMX adapter: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18587) · [gl.xml:19987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ebe22bd0f8bdb6ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L19151)

  **Call shape [`glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L19151):**

  ```lm2
  image\gpu\sdl\glPNTrianglesiATI(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6558) · [LMX adapter: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19120) · [gl.xml:19992](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19992)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d58bdb092a57b11e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-interop"></a>
## Video resource interoperability

Resource interoperation connects a graphics object to memory or an image owned by another subsystem. Ownership, format and synchronization remain part of that boundary.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `type`, `target0`, `target1`, `target2`, `target3`, `fill0`, `fill1`, `fill2`, `fill3`, `key0`, `key1` | type selects a complete frame or field pair. target0…target3 specifies a texture/renderbuffer kind; fill supplies color images, key supplies key-channel images. |
| `minPresentTime`, `beginPresentTimeId`, `presentDurationId` | Earliest presentation time in nanoseconds and queries for actual presentation start/frame presentation count. |
| `vdpDevice`, `device`, `getProcAddress` | Native video device and its procedure lookup function. |
| `vdpSurface`, `surface`, `surfaces`, `numSurface`, `numSurfaces`, `access` | Video surfaces, their count and allowed access for GPU sharing. |
| `target`, `texture`, `textureNames`, `numTextureNames` | Texture kind and texture IDs associated with the video surface. |
| `video_slot`, `video_capture_slot`, `stream` | Presentation/capture slot and stream index within the slot. |
| `capture_time`, `sequence_num` | Earliest presentation time, queries for presentation start/duration and output capture time/frame number. |
| `pname`, `params`, `values`, `count`, `length`, `offset`, `frame_region`, `isFrameStructure` | Selected video-stream property, value array and length; offset locates data, frame_region selects the frame region, and isFrameStructure specifies frame structure. |

- [`image\gpu\GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L48691)

  Call this to resume GPU operation on Xbox when you receive the SDL_EVENT_WILL_ENTER_FOREGROUND event.

  **Call shape [`SDL_GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L48691):**

  ```lm2
  image\gpu\sdl\GDKResumeGPU(input_device)
  ```

  <a id="worked-capi_f92ead9a2b6be6b9"></a>
  **LMX example · `SDL_GDKResumeGPU`**

  Count calls to `GDKResumeGPU` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\GDKResumeGPU(device)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  When resuming, this function MUST be called before calling any other
  SDL_GPU functions.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddEventWatch

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-68) · [SDL_gpu_d3d12.c:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2Fd3d12%2FSDL_gpu_d3d12.c&lang=en#line-9695)

  Source: [SDL_gpu.h:4615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4615) · [LMX adapter: image.lm2:48680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48680) · [SDL_gpu.h:4628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4628) · [LMX adapter: image.lm2:48680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48680)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f92ead9a2b6be6b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GDKResumeGPU](https://wiki.libsdl.org/SDL3/SDL_GDKResumeGPU) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9570)

  **Call shape [`glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9570):**

  ```lm2
  image\gpu\sdl\glBeginVideoCaptureNV(input_video_capture_slot)
  ```

  Source: [SDL_opengl_glext.h:12214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12214) · [LMX adapter: image.lm2:9565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9565) · [gl.xml:7509](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7509)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f630fc290c656502).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L42485)

  **Call shape [`glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L42485):**

  ```lm2
  image\gpu\sdl\glBindVideoCaptureStreamBufferNV(input_video_capture_slot input_stream input_frame_region input_offset)
  ```

  Source: [SDL_opengl_glext.h:12215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12215) · [LMX adapter: image.lm2:42474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42474) · [gl.xml:7842](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7842)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2d0006b8f44a15c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L42399)

  **Call shape [`glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L42399):**

  ```lm2
  image\gpu\sdl\glBindVideoCaptureStreamTextureNV(input_video_capture_slot input_stream input_frame_region input_target input_texture)
  ```

  Source: [SDL_opengl_glext.h:12216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12216) · [LMX adapter: image.lm2:42386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42386) · [gl.xml:7849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7849)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08f6fccffaf40760).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9575)

  **Call shape [`glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9575):**

  ```lm2
  image\gpu\sdl\glEndVideoCaptureNV(input_video_capture_slot)
  ```

  Source: [SDL_opengl_glext.h:12217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12217) · [LMX adapter: image.lm2:9565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9565) · [gl.xml:11928](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11928)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d28b86564184737).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L42553)

  **Call shape [`glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L42553):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamdvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12221) · [LMX adapter: image.lm2:42542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42542) · [gl.xml:16167](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16167)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26a16c5c81dbe7da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L42569)

  **Call shape [`glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L42569):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamfvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12220) · [LMX adapter: image.lm2:42558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42558) · [gl.xml:16174](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16c47323120a714f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L42659)

  **Call shape [`glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L42659):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamivNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12219) · [LMX adapter: image.lm2:42648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42648) · [gl.xml:16181](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16181)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d103706ab2e3a7d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L35843)

  **Call shape [`glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L35843):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureivNV(input_video_capture_slot input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12218) · [LMX adapter: image.lm2:35834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35834) · [gl.xml:16188](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16188)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_596952fed3b4c88c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L48283)

  **Call shape [`glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L48283):**

  ```lm2
  image\gpu\sdl\glLGPUInterlockNVX()
  ```

  Source: [SDL_opengl_glext.h:9832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9832) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f31bac6a537eefe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L42180)

  **Call shape [`glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L42180):**

  ```lm2
  image\gpu\sdl\glPresentFrameDualFillNV(input_video_slot input_minPresentTime input_beginPresentTimeId input_presentDurationId input_type input_target0 input_fill0 input_target1 input_fill1 input_target2 input_fill2 input_target3 input_fill3)
  ```

  Source: [SDL_opengl_glext.h:11163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11163) · [LMX adapter: image.lm2:42151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42151) · [gl.xml:20549](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20549)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bf3eade1cbe7d42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L42210)

  **Call shape [`glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L42210):**

  ```lm2
  image\gpu\sdl\glPresentFrameKeyedNV(input_video_slot input_minPresentTime input_beginPresentTimeId input_presentDurationId input_type input_target0 input_fill0 input_key0 input_target1 input_fill1 input_key1)
  ```

  Source: [SDL_opengl_glext.h:11162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11162) · [LMX adapter: image.lm2:42185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42185) · [gl.xml:20565](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20565)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_adbbbea1a8f31ee1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L48368)

  **Call shape [`glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L48368):**

  ```lm2
  image\gpu\sdl\glVDPAUFiniNV()
  ```

  Source: [SDL_opengl_glext.h:11793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11793) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de8c53f7ce456197).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L45172)

  **Call shape [`glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L45172):**

  ```lm2
  image\gpu\sdl\glVDPAUGetSurfaceivNV(input_surface input_pname input_count input_length input_values)
  ```

  Source: [SDL_opengl_glext.h:11798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11798) · [LMX adapter: image.lm2:45159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45159) · [gl.xml:26690](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26690)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f224222a19f86a19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L10674)

  **Call shape [`glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L10674):**

  ```lm2
  image\gpu\sdl\glVDPAUInitNV(input_vdpDevice input_getProcAddress)
  ```

  Source: [SDL_opengl_glext.h:11792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11792) · [LMX adapter: image.lm2:10667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10667) · [gl.xml:26698](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26698)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a618296e64415b1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9697)

  **Call shape [`glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9697):**

  ```lm2
  image\gpu\sdl\glVDPAUIsSurfaceNV(input_surface)
  ```

  Source: [SDL_opengl_glext.h:11796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11796) · [LMX adapter: image.lm2:9692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9692) · [gl.xml:26703](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26703)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a77e07970cf4a2de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31212)

  **Call shape [`glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31212):**

  ```lm2
  image\gpu\sdl\glVDPAUMapSurfacesNV(input_numSurfaces input_surfaces)
  ```

  Source: [SDL_opengl_glext.h:11800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11800) · [LMX adapter: image.lm2:31205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31205) · [gl.xml:26707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26707)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23f0a3f9162d6b80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45316)

  **Call shape [`glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45316):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterOutputSurfaceNV(input_vdpSurface input_target input_numTextureNames input_textureNames)
  ```

  Source: [SDL_opengl_glext.h:11795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11795) · [LMX adapter: image.lm2:45305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45305) · [gl.xml:26712](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26712)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_921974159bcf9c02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45324)

  **Call shape [`glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45324):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterVideoSurfaceNV(input_vdpSurface input_target input_numTextureNames input_textureNames)
  ```

  Source: [SDL_opengl_glext.h:11794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11794) · [LMX adapter: image.lm2:45305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45305) · [gl.xml:26719](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26719)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ed1b24081ef312b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L45343)

  **Call shape [`glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L45343):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterVideoSurfaceWithPictureStructureNV(input_vdpSurface input_target input_numTextureNames input_textureNames input_isFrameStructure)
  ```

  Source: [SDL_opengl_glext.h:11809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11809) · [LMX adapter: image.lm2:45329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45329) · [gl.xml:26726](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26726)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5756ee2dc0440ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L45154)

  **Call shape [`glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L45154):**

  ```lm2
  image\gpu\sdl\glVDPAUSurfaceAccessNV(input_surface input_access)
  ```

  Source: [SDL_opengl_glext.h:11799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11799) · [LMX adapter: image.lm2:45147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45147) · [gl.xml:26734](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26734)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10297b55f3d7489d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31201)

  **Call shape [`glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31201):**

  ```lm2
  image\gpu\sdl\glVDPAUUnmapSurfacesNV(input_numSurface input_surfaces)
  ```

  Source: [SDL_opengl_glext.h:11801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11801) · [LMX adapter: image.lm2:31194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31194) · [gl.xml:26739](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26739)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1658335ed553f7b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9706)

  **Call shape [`glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9706):**

  ```lm2
  image\gpu\sdl\glVDPAUUnregisterSurfaceNV(input_surface)
  ```

  Source: [SDL_opengl_glext.h:11797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11797) · [LMX adapter: image.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9701) · [gl.xml:26744](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26744)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd942aff28090087).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L44084)

  **Call shape [`glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L44084):**

  ```lm2
  image\gpu\sdl\glVideoCaptureNV(input_video_capture_slot input_sequence_num input_capture_time)
  ```

  Source: [SDL_opengl_glext.h:12222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12222) · [LMX adapter: image.lm2:44075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44075) · [gl.xml:29123](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62a8993278f72345).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L42744)

  **Call shape [`glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L42744):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterdvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12225) · [LMX adapter: image.lm2:42733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42733) · [gl.xml:29129](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c47d1d30736bad3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L42775)

  **Call shape [`glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L42775):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterfvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12224) · [LMX adapter: image.lm2:42764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42764) · [gl.xml:29136](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29136)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1aee80803b91f7cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L42791)

  **Call shape [`glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L42791):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterivNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12223) · [LMX adapter: image.lm2:42780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42780) · [gl.xml:29143](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab6b9f0e29dfacba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-selection"></a>
## Object selection and identifiers

Selection operations associate rendered objects with numeric names. Those names and the selection result identify objects that intersect the region of interest.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `size` | Selection output buffer and capacity in elements. |
| `name`, `names`, `identifier`, `num`, `range` | Selected object name or generated-name range. |
| `mode`, `token`, `datatype`, `storagetype`, `components` | Selection/render mode, or generated-symbol description: data type, storage class and component count. |

- [`image\gpu\glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L25678)

  **Call shape [`glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L25678):**

  ```lm2
  image\gpu\sdl\glDeleteNamesAMD(input_identifier input_num input_names)
  ```

  Source: [SDL_opengl_glext.h:5934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5934) · [LMX adapter: image.lm2:25669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25669) · [gl.xml:10780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dfe57c8e8cdacd75).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L25470)

  **Call shape [`glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L25470):**

  ```lm2
  image\gpu\sdl\glGenNamesAMD(input_identifier input_num input_names)
  ```

  Source: [SDL_opengl_glext.h:5933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5933) · [LMX adapter: image.lm2:25461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25461) · [gl.xml:12870](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12870)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8314ba36fd3884be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L13816)

  **Call shape [`glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L13816):**

  ```lm2
  image\gpu\sdl\glGenSymbolsEXT(input_datatype input_storagetype input_range input_components)
  ```

  Source: [SDL_opengl_glext.h:9297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9297) · [LMX adapter: image.lm2:13805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13805) · [gl.xml:12963](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12963)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_259285efcd54df8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInitNames`](../../docs/core_catalog/bindings/image.lm2#L48396)

  **Call shape [`glInitNames`](../../docs/core_catalog/bindings/image.lm2#L48396):**

  ```lm2
  image\gpu\sdl\glInitNames()
  ```

  Source: [SDL_opengl.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1476) · [LMX adapter: image.lm2:48371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a36e2730e8c747b1).

  **Further reading:** [DevDocs: glInitNames](https://devdocs.io/opengl~2.1/glinitnames.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadName`](../../docs/core_catalog/bindings/image.lm2#L8915)

  **Call shape [`glLoadName`](../../docs/core_catalog/bindings/image.lm2#L8915):**

  ```lm2
  image\gpu\sdl\glLoadName(input_name)
  ```

  Source: [SDL_opengl.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1478) · [LMX adapter: image.lm2:8910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8910) · [glLoadName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0386971c6f83ca3e).

  **Further reading:** [DevDocs: glLoadName](https://devdocs.io/opengl~2.1/glloadname.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L6580)

  **Call shape [`glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L6580):**

  ```lm2
  image\gpu\sdl\glPassThrough(input_token)
  ```

  Source: [SDL_opengl.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1472) · [LMX adapter: image.lm2:6574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6574) · [glPassThrough.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPassThrough.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53cf5e0798c18dcf).

  **Further reading:** [DevDocs: glPassThrough](https://devdocs.io/opengl~2.1/glpassthrough.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L5788)

  **Call shape [`glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L5788):**

  ```lm2
  image\gpu\sdl\glPassThroughxOES(input_token)
  ```

  Source: [SDL_opengl_glext.h:5598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5598) · [LMX adapter: image.lm2:5783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5783) · [gl.xml:20008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20008)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87fc61a731f458a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopName`](../../docs/core_catalog/bindings/image.lm2#L48422)

  **Call shape [`glPopName`](../../docs/core_catalog/bindings/image.lm2#L48422):**

  ```lm2
  image\gpu\sdl\glPopName()
  ```

  Source: [SDL_opengl.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1482) · [LMX adapter: image.lm2:48371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85f990fdf8dfbbf7).

  **Further reading:** [DevDocs: glPopName](https://devdocs.io/opengl~2.1/glpopname.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushName`](../../docs/core_catalog/bindings/image.lm2#L8920)

  **Call shape [`glPushName`](../../docs/core_catalog/bindings/image.lm2#L8920):**

  ```lm2
  image\gpu\sdl\glPushName(input_name)
  ```

  Source: [SDL_opengl.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1480) · [LMX adapter: image.lm2:8910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8910) · [glPushName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_885dea56f973d072).

  **Further reading:** [DevDocs: glPushName](https://devdocs.io/opengl~2.1/glpushname.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L4868)

  **Call shape [`glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L4868):**

  ```lm2
  image\gpu\sdl\glRenderMode(input_mode)
  ```

  <a id="worked-capi_ff9de020440cf6a6"></a>
  **LMX example · `glRenderMode`**

  Collect the inputs of `glRenderMode` in one method description.

  ```lm2
  ReadGlRenderMode:
      image\gpu\sdl\GLenum: mode
      return: image\gpu\sdl\GLAPI_GLint_GLAPIENTRY
      run:
          return: image\gpu\sdl\glRenderMode(mode)
  ```

  Calling `run` yields a `GLAPI_GLint_GLAPIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-866) · [LMX adapter: image.lm2:4862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4862) · [glRenderMode.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRenderMode.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff9de020440cf6a6).

  **Further reading:** [DevDocs: glRenderMode](https://devdocs.io/opengl~2.1/glrendermode.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L30586)

  **Call shape [`glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L30586):**

  ```lm2
  image\gpu\sdl\glSelectBuffer(input_size input_buffer)
  ```

  Source: [SDL_opengl.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1474) · [LMX adapter: image.lm2:30579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30579) · [glSelectBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSelectBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1fa51d37b8bdc57).

  **Further reading:** [DevDocs: glSelectBuffer](https://devdocs.io/opengl~2.1/glselectbuffer.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-debug-text"></a>
## Debug text

Debug text is assembled from glyphs in the selected font and submitted for drawing. Color, cursor position and text-canvas size are configured separately.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `desc`, `font_index`, `layer_id` | Text-rendering context, configuration, font index and output layer. |
| `str`, `len`, `fmt`, `args`, `varargs`, `c` | String and length, a format with arguments, or an individual character. |
| `x`, `y`, `dx`, `dy`, `w`, `h` | Text position, cursor movement and text-canvas dimensions. |
| `r`, `g`, `b`, `a`, `rgba` | Text color as separate components or packed RGBA. |

- [`image\gpu\sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L56586)

  set a new virtual canvas size in screen pixels

  **Call shape [`sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L56586):**

  ```lm2
  image\gpu\sokol\sdtx_canvas(input_w input_h)
  ```

  **Implementation in header:** [sokol_debugtext.h:4522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4522) · [LMX adapter: image.lm2:56579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56579)

  Source: [sokol_debugtext.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-727) · [LMX adapter: image.lm2:56579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56579) · [sokol_debugtext.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-728) · [LMX adapter: image.lm2:56579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56579)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1b243b73f44475aa).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L61323)

  **Call shape [`sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L61323):**

  ```lm2
  image\gpu\sokol\sdtx_color1i(input_rgba)
  ```

  **Implementation in header:** [sokol_debugtext.h:4649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4649) · [LMX adapter: image.lm2:61319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61319)

  Source: [sokol_debugtext.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-748) · [LMX adapter: image.lm2:61319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61319)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5ad1044ab21486a2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L61409)

  set the current text color

  **Call shape [`sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L61409):**

  ```lm2
  image\gpu\sokol\sdtx_color3b(input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_debugtext.h:4617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4617) · [LMX adapter: image.lm2:61400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61400)

  Source: [sokol_debugtext.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-743) · [LMX adapter: image.lm2:61400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61400) · [sokol_debugtext.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-744) · [LMX adapter: image.lm2:61400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61400)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6bec9442227d3dbe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L56510)

  **Call shape [`sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L56510):**

  ```lm2
  image\gpu\sokol\sdtx_color3f(input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_debugtext.h:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4625) · [LMX adapter: image.lm2:56502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56502)

  Source: [sokol_debugtext.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-745) · [LMX adapter: image.lm2:56502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56502)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0a9c2a9e3046e7b7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L61468)

  **Call shape [`sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L61468):**

  ```lm2
  image\gpu\sokol\sdtx_color4b(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_debugtext.h:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4633) · [LMX adapter: image.lm2:61458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61458)

  Source: [sokol_debugtext.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-746) · [LMX adapter: image.lm2:61458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61458)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5f0110e15f8740ae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L56547)

  **Call shape [`sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L56547):**

  ```lm2
  image\gpu\sokol\sdtx_color4f(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_debugtext.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4641) · [LMX adapter: image.lm2:56537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56537)

  Source: [sokol_debugtext.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-747) · [LMX adapter: image.lm2:56537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56537)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1f90e5c76e116490).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L59473)

  **Call shape [`sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L59473):**

  ```lm2
  image\gpu\sokol\sdtx_context_draw(input_ctx)
  ```

  **Implementation in header:** [sokol_debugtext.h:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4731) · [LMX adapter: image.lm2:59469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59469)

  Source: [sokol_debugtext.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-717) · [LMX adapter: image.lm2:59469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59469)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9d159c9f4d3865db).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L57658)

  **Call shape [`sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L57658):**

  ```lm2
  image\gpu\sokol\sdtx_context_draw_layer(input_ctx input_layer_id)
  ```

  **Implementation in header:** [sokol_debugtext.h:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4747) · [LMX adapter: image.lm2:57652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57652)

  Source: [sokol_debugtext.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-719) · [LMX adapter: image.lm2:57652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57652) · [sokol_debugtext.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-719) · [LMX adapter: image.lm2:57652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57652)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_978a90d1e255b643).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L58603)

  **Call shape [`sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L58603):**

  ```lm2
  image\gpu\sokol\sdtx_crlf()
  ```

  **Implementation in header:** [sokol_debugtext.h:4608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4608) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_debugtext.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-741) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_dc4c2b0a6d97fb84).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L58333)

  **Call shape [`sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L58333):**

  ```lm2
  image\gpu\sokol\sdtx_default_context()
  ```

  **Implementation in header:** [sokol_debugtext.h:4501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4501) · [LMX adapter: image.lm2:58328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58328)

  Source: [sokol_debugtext.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-713) · [LMX adapter: image.lm2:58328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58328)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_589bfb39595d12d6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L59478)

  **Call shape [`sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L59478):**

  ```lm2
  image\gpu\sokol\sdtx_destroy_context(input_ctx)
  ```

  **Implementation in header:** [sokol_debugtext.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4473) · [LMX adapter: image.lm2:59469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59469)

  Source: [sokol_debugtext.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-710) · [LMX adapter: image.lm2:59469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59469)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d1b7aaddb5dce3ca).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L58609)

  drawing functions (call inside sokol-gfx render pass)

  **Call shape [`sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L58609):**

  ```lm2
  image\gpu\sokol\sdtx_draw()
  ```

  **Implementation in header:** [sokol_debugtext.h:4723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4723) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_debugtext.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-715) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_debugtext.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-716) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c338f542c7e21e39).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L56919)

  **Call shape [`sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L56919):**

  ```lm2
  image\gpu\sokol\sdtx_draw_layer(input_layer_id)
  ```

  **Implementation in header:** [sokol_debugtext.h:4739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4739) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915)

  Source: [sokol_debugtext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-718) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915) · [sokol_debugtext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-718) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_15b06f2fd6ab3c66).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L56879)

  switch to a different font

  **Call shape [`sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L56879):**

  ```lm2
  image\gpu\sokol\sdtx_font(input_font_index)
  ```

  **Implementation in header:** [sokol_debugtext.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4513) · [LMX adapter: image.lm2:56874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56874)

  Source: [sokol_debugtext.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-724) · [LMX adapter: image.lm2:56874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56874) · [sokol_debugtext.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-725) · [LMX adapter: image.lm2:56874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56874)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ef0e67f19d58f34e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L58346)

  **Call shape [`sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L58346):**

  ```lm2
  image\gpu\sokol\sdtx_font_c64()
  ```

  **Implementation in header:** [sokol_debugtext.h:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4451) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  Source: [sokol_debugtext.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-705) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9750597071322422).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L58351)

  **Call shape [`sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L58351):**

  ```lm2
  image\gpu\sokol\sdtx_font_cpc()
  ```

  **Implementation in header:** [sokol_debugtext.h:4446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4446) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  Source: [sokol_debugtext.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-704) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ad2b724a0d363f6e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L58357)

  builtin font data (use to populate sdtx_desc.font[])

  **Call shape [`sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L58357):**

  ```lm2
  image\gpu\sokol\sdtx_font_kc853()
  ```

  **Implementation in header:** [sokol_debugtext.h:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4431) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  Source: [sokol_debugtext.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-700) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341) · [sokol_debugtext.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-701) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1c124ff15efc715e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L58362)

  **Call shape [`sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L58362):**

  ```lm2
  image\gpu\sokol\sdtx_font_kc854()
  ```

  **Implementation in header:** [sokol_debugtext.h:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4436) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  Source: [sokol_debugtext.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-702) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a95e7f4998967af1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L58367)

  **Call shape [`sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L58367):**

  ```lm2
  image\gpu\sokol\sdtx_font_oric()
  ```

  **Implementation in header:** [sokol_debugtext.h:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4456) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  Source: [sokol_debugtext.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-706) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2310b78e995a933e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L58372)

  **Call shape [`sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L58372):**

  ```lm2
  image\gpu\sokol\sdtx_font_z1013()
  ```

  **Implementation in header:** [sokol_debugtext.h:4441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4441) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  Source: [sokol_debugtext.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-703) · [LMX adapter: image.lm2:58341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_18148aed3c977434).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L58381)

  language bindings helper: get the internal printf format buffer

  **Call shape [`sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L58381):**

  ```lm2
  image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
  ```

  <a id="worked-capi_f5daf4dc9ed8cedf"></a>
  **LMX example · `sdtx_get_cleared_fmt_buffer`**

  Collect the inputs of `sdtx_get_cleared_fmt_buffer` in one method description.

  ```lm2
  ReadSdtxGetClearedFmtBuffer:
      return: image\gpu\sokol\sdtx_range
      run:
          return: image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
  ```

  Calling `run` yields a `sdtx_range` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_debugtext.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4713) · [LMX adapter: image.lm2:58375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58375)

  Source: [sokol_debugtext.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-757) · [LMX adapter: image.lm2:58375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58375) · [sokol_debugtext.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-758) · [LMX adapter: image.lm2:58375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58375)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f5daf4dc9ed8cedf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L58338)

  **Call shape [`sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L58338):**

  ```lm2
  image\gpu\sokol\sdtx_get_context()
  ```

  **Implementation in header:** [sokol_debugtext.h:4496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4496) · [LMX adapter: image.lm2:58328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58328)

  Source: [sokol_debugtext.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-712) · [LMX adapter: image.lm2:58328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58328)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_eed6e1cce0f2ccae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L58615)

  cursor movement functions (relative to origin in character grid coordinates)

  **Call shape [`sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L58615):**

  ```lm2
  image\gpu\sokol\sdtx_home()
  ```

  **Implementation in header:** [sokol_debugtext.h:4549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4549) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_debugtext.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-733) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_debugtext.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-734) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_093d3a6c6fa8a54a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L56925)

  switch render layer

  **Call shape [`sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L56925):**

  ```lm2
  image\gpu\sokol\sdtx_layer(input_layer_id)
  ```

  **Implementation in header:** [sokol_debugtext.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4505) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915)

  Source: [sokol_debugtext.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-721) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915) · [sokol_debugtext.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-722) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a201bc2aea883220).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L58874)

  context functions

  **Call shape [`sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L58874):**

  ```lm2
  image\gpu\sokol\sdtx_make_context(input_desc)
  ```

  **Implementation in header:** [sokol_debugtext.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4461) · [LMX adapter: image.lm2:58867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58867)

  Source: [sokol_debugtext.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-708) · [LMX adapter: image.lm2:58867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58867) · [sokol_debugtext.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-709) · [LMX adapter: image.lm2:58867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58867)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_61786012798584d1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L56394)

  **Call shape [`sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L56394):**

  ```lm2
  image\gpu\sokol\sdtx_move(input_dx input_dy)
  ```

  **Implementation in header:** [sokol_debugtext.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4583) · [LMX adapter: image.lm2:56388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56388)

  Source: [sokol_debugtext.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-738) · [LMX adapter: image.lm2:56388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56388) · [sokol_debugtext.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-738) · [LMX adapter: image.lm2:56388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56388)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5772101e93494b4b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L56402)

  **Call shape [`sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L56402):**

  ```lm2
  image\gpu\sokol\sdtx_move_x(input_dx)
  ```

  **Implementation in header:** [sokol_debugtext.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4592) · [LMX adapter: image.lm2:56398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56398)

  Source: [sokol_debugtext.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-739) · [LMX adapter: image.lm2:56398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56398) · [sokol_debugtext.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-739) · [LMX adapter: image.lm2:56398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56398)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_201be948beb789c9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L56410)

  **Call shape [`sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L56410):**

  ```lm2
  image\gpu\sokol\sdtx_move_y(input_dy)
  ```

  **Implementation in header:** [sokol_debugtext.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4600) · [LMX adapter: image.lm2:56406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56406)

  Source: [sokol_debugtext.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-740) · [LMX adapter: image.lm2:56406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56406) · [sokol_debugtext.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-740) · [LMX adapter: image.lm2:56406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56406)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8ab59d57a4895e3a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L56605)

  set a new origin in character grid coordinates

  **Call shape [`sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L56605):**

  ```lm2
  image\gpu\sokol\sdtx_origin(input_x input_y)
  ```

  **Implementation in header:** [sokol_debugtext.h:4540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4540) · [LMX adapter: image.lm2:56598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56598)

  Source: [sokol_debugtext.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-730) · [LMX adapter: image.lm2:56598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56598) · [sokol_debugtext.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-731) · [LMX adapter: image.lm2:56598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56598)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_203dc6b697e9ade7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L56611)

  **Call shape [`sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L56611):**

  ```lm2
  image\gpu\sokol\sdtx_pos(input_x input_y)
  ```

  **Implementation in header:** [sokol_debugtext.h:4558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4558) · [LMX adapter: image.lm2:56598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56598)

  Source: [sokol_debugtext.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-735) · [LMX adapter: image.lm2:56598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56598)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_644b59e63d606722).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L56594)

  **Call shape [`sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L56594):**

  ```lm2
  image\gpu\sokol\sdtx_pos_x(input_x)
  ```

  **Implementation in header:** [sokol_debugtext.h:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4567) · [LMX adapter: image.lm2:56590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56590)

  Source: [sokol_debugtext.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-736) · [LMX adapter: image.lm2:56590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56590)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1908f83534139a83).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L56841)

  **Call shape [`sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L56841):**

  ```lm2
  image\gpu\sokol\sdtx_pos_y(input_y)
  ```

  **Implementation in header:** [sokol_debugtext.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4575) · [LMX adapter: image.lm2:56837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56837)

  Source: [sokol_debugtext.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-737) · [LMX adapter: image.lm2:56837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56837)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7eb3a91df056ef72).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_printf`](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3f19a11d23165678)

  **Call form `sdtx_printf`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [sokol_debugtext.h:4700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4700) · [LMX description: graphics_sokol.lmx:2183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_sokol.lmx&lang=en#line-2183)

  Source: [sokol_debugtext.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-754) · [LMX description: graphics_sokol.lmx:2183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_sokol.lmx&lang=en#line-2183)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3f19a11d23165678).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L56232)

  text rendering

  **Call shape [`sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L56232):**

  ```lm2
  image\gpu\sokol\sdtx_putc(input_c)
  ```

  **Implementation in header:** [sokol_debugtext.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4657) · [LMX adapter: image.lm2:56227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56227)

  Source: [sokol_debugtext.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-750) · [LMX adapter: image.lm2:56227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56227) · [sokol_debugtext.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-751) · [LMX adapter: image.lm2:56227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56227)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0636c408909c897a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L56958)

  **Call shape [`sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L56958):**

  ```lm2
  image\gpu\sokol\sdtx_putr(input_str input_len)
  ```

  **Implementation in header:** [sokol_debugtext.h:4676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4676) · [LMX adapter: image.lm2:56952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56952)

  Source: [sokol_debugtext.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-753) · [LMX adapter: image.lm2:56952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56952) · [sokol_debugtext.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-753) · [LMX adapter: image.lm2:56952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56952)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_96a532c193633905).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L56321)

  **Call shape [`sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L56321):**

  ```lm2
  image\gpu\sokol\sdtx_puts(input_str)
  ```

  **Implementation in header:** [sokol_debugtext.h:4665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4665) · [LMX adapter: image.lm2:56305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56305)

  Source: [sokol_debugtext.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-752) · [LMX adapter: image.lm2:56305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56305)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0649b9dc2dca3ce5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L59483)

  **Call shape [`sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L59483):**

  ```lm2
  image\gpu\sokol\sdtx_set_context(input_ctx)
  ```

  **Implementation in header:** [sokol_debugtext.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4485) · [LMX adapter: image.lm2:59469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59469)

  Source: [sokol_debugtext.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-711) · [LMX adapter: image.lm2:59469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59469)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bf10a822c4e5deec).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L58884)

  initialization/shutdown

  **Call shape [`sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L58884):**

  ```lm2
  image\gpu\sokol\sdtx_setup(input_desc)
  ```

  **Implementation in header:** [sokol_debugtext.h:4408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4408) · [LMX adapter: image.lm2:58879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58879)

  Source: [sokol_debugtext.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-696) · [LMX adapter: image.lm2:58879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58879) · [sokol_debugtext.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-697) · [LMX adapter: image.lm2:58879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58879)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3a78e512e288d930).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58620)

  **Call shape [`sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58620):**

  ```lm2
  image\gpu\sokol\sdtx_shutdown()
  ```

  **Implementation in header:** [sokol_debugtext.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4420) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_debugtext.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-698) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7dd2b9d55b20b83a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L56993)

  **Call shape [`sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L56993):**

  ```lm2
  image\gpu\sokol\sdtx_vprintf(input_fmt input_args)
  ```

  **Implementation in header:** [sokol_debugtext.h:4690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4690) · [LMX adapter: image.lm2:56986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56986)

  Source: [sokol_debugtext.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-755) · [LMX adapter: image.lm2:56986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56986)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fe3196d5d07f52ad).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="purpose-timing"></a>
## Time and frame counters

Time counters measure intervals, while frame information relates them to the application loop. Capture two values from the same clock and convert their difference to the required time unit.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ticks`, `start_ticks`, `old_ticks`, `new_ticks`, `frame_ticks`, `last_time` | Timer values: interval endpoints, frame duration or saved previous time. Conversion methods translate a tick difference to the requested units. |

- [`image\gpu\stm_diff`](../../docs/core_catalog/bindings/image.lm2#L61349)

  **Call shape [`stm_diff`](../../docs/core_catalog/bindings/image.lm2#L61349):**

  ```lm2
  image\gpu\sokol\stm_diff(input_new_ticks input_old_ticks)
  ```

  **Implementation in header:** [sokol_time.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-250) · [LMX adapter: image.lm2:61342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61342)

  Source: [sokol_time.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-130) · [LMX adapter: image.lm2:61342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61342) · [sokol_time.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-130) · [LMX adapter: image.lm2:61342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61342)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_92a4a1aa930f5163).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L59256)

  **Call shape [`stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L59256):**

  ```lm2
  image\gpu\sokol\stm_laptime(input_last_time)
  ```

  **Implementation in header:** [sokol_time.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-263) · [LMX adapter: image.lm2:59251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59251)

  Source: [sokol_time.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-132) · [LMX adapter: image.lm2:59251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59251) · [sokol_time.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-132) · [LMX adapter: image.lm2:59251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59251)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_766ba63b960c2ded).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_ms`](../../docs/core_catalog/bindings/image.lm2#L61367)

  **Call shape [`stm_ms`](../../docs/core_catalog/bindings/image.lm2#L61367):**

  ```lm2
  image\gpu\sokol\stm_ms(input_ticks)
  ```

  **Implementation in header:** [sokol_time.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-307) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362)

  Source: [sokol_time.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-135) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362) · [sokol_time.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-135) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_eccd8e7cba61f777).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_now`](../../docs/core_catalog/bindings/image.lm2#L58554)

  **Call shape [`stm_now`](../../docs/core_catalog/bindings/image.lm2#L58554):**

  ```lm2
  image\gpu\sokol\stm_now()
  ```

  **Implementation in header:** [sokol_time.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-229) · [LMX adapter: image.lm2:58543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58543)

  Source: [sokol_time.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-129) · [LMX adapter: image.lm2:58543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58543)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c8173e9ca0ee1262).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_ns`](../../docs/core_catalog/bindings/image.lm2#L61372)

  **Call shape [`stm_ns`](../../docs/core_catalog/bindings/image.lm2#L61372):**

  ```lm2
  image\gpu\sokol\stm_ns(input_ticks)
  ```

  **Implementation in header:** [sokol_time.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-315) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362)

  Source: [sokol_time.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-137) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362) · [sokol_time.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-137) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9a4884222a1a3e19).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L61338)

  **Call shape [`stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L61338):**

  ```lm2
  image\gpu\sokol\stm_round_to_common_refresh_rate(input_frame_ticks)
  ```

  <a id="worked-capi_9f09852af8c33a50"></a>
  **LMX example · `stm_round_to_common_refresh_rate`**

  Compare the result of `stm_round_to_common_refresh_rate` with a threshold of 16, including the boundary.

  ```lm2
  uint64_t: measured := image\gpu\sokol\stm_round_to_common_refresh_rate(frame_ticks)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [sokol_time.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-289) · [LMX adapter: image.lm2:61333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61333)

  Source: [sokol_time.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-133) · [LMX adapter: image.lm2:61333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61333) · [sokol_time.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-133) · [LMX adapter: image.lm2:61333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9f09852af8c33a50).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_sec`](../../docs/core_catalog/bindings/image.lm2#L61377)

  **Call shape [`stm_sec`](../../docs/core_catalog/bindings/image.lm2#L61377):**

  ```lm2
  image\gpu\sokol\stm_sec(input_ticks)
  ```

  **Implementation in header:** [sokol_time.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-303) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362)

  Source: [sokol_time.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-134) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362) · [sokol_time.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-134) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_73339a629a394836).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_setup`](../../docs/core_catalog/bindings/image.lm2#L58789)

  **Call shape [`stm_setup`](../../docs/core_catalog/bindings/image.lm2#L58789):**

  ```lm2
  image\gpu\sokol\stm_setup()
  ```

  **Implementation in header:** [sokol_time.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-211) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_time.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-128) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b78c514d2e08d6aa).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_since`](../../docs/core_catalog/bindings/image.lm2#L61358)

  **Call shape [`stm_since`](../../docs/core_catalog/bindings/image.lm2#L61358):**

  ```lm2
  image\gpu\sokol\stm_since(input_start_ticks)
  ```

  **Implementation in header:** [sokol_time.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-259) · [LMX adapter: image.lm2:61353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61353)

  Source: [sokol_time.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-131) · [LMX adapter: image.lm2:61353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61353) · [sokol_time.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-131) · [LMX adapter: image.lm2:61353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61353)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_aa3bf4e26801c1a4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_us`](../../docs/core_catalog/bindings/image.lm2#L61382)

  **Call shape [`stm_us`](../../docs/core_catalog/bindings/image.lm2#L61382):**

  ```lm2
  image\gpu\sokol\stm_us(input_ticks)
  ```

  **Implementation in header:** [sokol_time.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-311) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362)

  Source: [sokol_time.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-136) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362) · [sokol_time.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-136) · [LMX adapter: image.lm2:61362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-61362)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e89aa00c0473c88d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="purpose-arguments"></a>
## Application arguments

Application arguments are exposed as key–value pairs. After parser setup, enumerate pairs, check whether a key exists and retrieve its value.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `desc` | Application-startup parameter description. |
| `key`, `val`, `def`, `index` | Parameter key, tested value, default value and entry index for enumeration. |

- [`image\gpu\sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L56275)

  return true if key's value is "true", "yes", "on" or an existing key has no value

  **Call shape [`sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L56275):**

  ```lm2
  image\gpu\sokol\sargs_boolean(input_key)
  ```

  **Implementation in header:** [sokol_args.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-842) · [LMX adapter: image.lm2:56269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56269)

  Source: [sokol_args.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-350) · [LMX adapter: image.lm2:56269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56269) · [sokol_args.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-351) · [LMX adapter: image.lm2:56269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56269)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fe8abf2eb106b130).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L56293)

  return true if val arg matches the value associated with key

  **Call shape [`sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L56293):**

  ```lm2
  image\gpu\sokol\sargs_equals(input_key input_val)
  ```

  **Implementation in header:** [sokol_args.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-837) · [LMX adapter: image.lm2:56285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56285)

  Source: [sokol_args.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-348) · [LMX adapter: image.lm2:56285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56285) · [sokol_args.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-349) · [LMX adapter: image.lm2:56285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56285)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_dee5fc551c304078).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L56281)

  test if an argument exists by key name

  **Call shape [`sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L56281):**

  ```lm2
  image\gpu\sokol\sargs_exists(input_key)
  ```

  **Implementation in header:** [sokol_args.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-811) · [LMX adapter: image.lm2:56269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56269)

  Source: [sokol_args.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-342) · [LMX adapter: image.lm2:56269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56269) · [sokol_args.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-343) · [LMX adapter: image.lm2:56269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56269)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_994190245292b1f9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_find`](../../docs/core_catalog/bindings/image.lm2#L56265)

  get index of arg by key name, return -1 if not exists

  **Call shape [`sargs_find`](../../docs/core_catalog/bindings/image.lm2#L56265):**

  ```lm2
  image\gpu\sokol\sargs_find(input_key)
  ```

  **Implementation in header:** [sokol_args.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-776) · [LMX adapter: image.lm2:56259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56259)

  Source: [sokol_args.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-352) · [LMX adapter: image.lm2:56259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56259) · [sokol_args.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-353) · [LMX adapter: image.lm2:56259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56259)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d63dee681f910296).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L58249)

  true between sargs_setup() and sargs_shutdown()

  **Call shape [`sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L58249):**

  ```lm2
  image\gpu\sokol\sargs_isvalid()
  ```

  <a id="worked-capi_222b6bf6e6ff7fc2"></a>
  **LMX example · `sargs_isvalid`**

  Record the answer from `sargs_isvalid` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sokol\sargs_isvalid()
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [sokol_args.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-772) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  Source: [sokol_args.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-340) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201) · [sokol_args.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-341) · [LMX adapter: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58201)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_222b6bf6e6ff7fc2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L56895)

  get key name of argument at index, or empty string

  **Call shape [`sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L56895):**

  ```lm2
  image\gpu\sokol\sargs_key_at(input_index)
  ```

  **Implementation in header:** [sokol_args.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-791) · [LMX adapter: image.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56883)

  Source: [sokol_args.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-356) · [LMX adapter: image.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56883) · [sokol_args.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-357) · [LMX adapter: image.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56883)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7230a82a34f47566).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L58175)

  get number of parsed arguments

  **Call shape [`sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L58175):**

  ```lm2
  image\gpu\sokol\sargs_num_args()
  ```

  **Implementation in header:** [sokol_args.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-786) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  Source: [sokol_args.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-354) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133) · [sokol_args.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-355) · [LMX adapter: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58133)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e48bd3f1f2923583).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L58841)

  setup sokol-args

  **Call shape [`sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L58841):**

  ```lm2
  image\gpu\sokol\sargs_setup(input_desc)
  ```

  **Implementation in header:** [sokol_args.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-737) · [LMX adapter: image.lm2:58836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58836)

  Source: [sokol_args.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-336) · [LMX adapter: image.lm2:58836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58836) · [sokol_args.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-337) · [LMX adapter: image.lm2:58836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58836)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2571d1b93ea694fe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

  <a id="scenario-more_systems_sokol_arguments"></a>
  **Parse launch settings without a graphics window**

  Pass width=640 and vsync=true to sokol_args. This Sokol module parses key=value pairs independently of the renderer.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_sokol.lm2"

  MoreSystemsSokolArguments:
      return: int
      run:
          []char: program := "viewer"
          []char: width := "width=640"
          []char: sync := "vsync=true"
          []@char: args := [@program[0] @width[0] @sync[0]]
          SokolNative\Arguments: config
          Standard\memset(@config 0 sizeof(config))
          config\argc := 3
          config\argv := @args[0]
          image\gpu\sokol\sargs_setup(@config)
          Standard\assert(image\gpu\sokol\sargs_isvalid())
          Standard\assert(Standard\strcmp(image\gpu\sokol\sargs_value("width") "640") = 0)
          Standard\assert(image\gpu\sokol\sargs_boolean("vsync"))
          Standard\assert(Standard\strcmp(image\gpu\sokol\sargs_value_def("title" "Preview") "Preview") = 0)
          Standard\assert(image\gpu\sokol\sargs_exists("title") = 0)
          image\gpu\sokol\sargs_shutdown()
          Standard\puts("Sokol args: width=640; vsync=true; title=Preview")
          return: 0
  ```

  The width is read as “640”, vertical synchronization is enabled, and the missing title uses the supplied default.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sokol_arguments.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sokol_arguments.lm3&lang=en&ref=main#line-1)

- [`image\gpu\sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58592)

  shutdown sokol-args

  **Call shape [`sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58592):**

  ```lm2
  image\gpu\sokol\sargs_shutdown()
  ```

  **Implementation in header:** [sokol_args.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-759) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_args.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-338) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_args.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-339) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bbb9f8b48e5a2bb7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value`](../../docs/core_catalog/bindings/image.lm2#L56243)

  get value by key name, return empty string if key doesn't exist or an existing key has no value

  **Call shape [`sargs_value`](../../docs/core_catalog/bindings/image.lm2#L56243):**

  ```lm2
  image\gpu\sokol\sargs_value(input_key)
  ```

  **Implementation in header:** [sokol_args.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-816) · [LMX adapter: image.lm2:56237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56237)

  Source: [sokol_args.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-344) · [LMX adapter: image.lm2:56237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56237) · [sokol_args.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-345) · [LMX adapter: image.lm2:56237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56237)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b586ff9c91aedc3c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L56901)

  get value string of argument at index, or empty string

  **Call shape [`sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L56901):**

  ```lm2
  image\gpu\sokol\sargs_value_at(input_index)
  ```

  **Implementation in header:** [sokol_args.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-801) · [LMX adapter: image.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56883)

  Source: [sokol_args.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-358) · [LMX adapter: image.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56883) · [sokol_args.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-359) · [LMX adapter: image.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56883)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bd98e08bf3880ac4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L56255)

  get value by key name, return provided default if key doesn't exist or has no value

  **Call shape [`sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L56255):**

  ```lm2
  image\gpu\sokol\sargs_value_def(input_key input_def)
  ```

  **Implementation in header:** [sokol_args.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-821) · [LMX adapter: image.lm2:56247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56247)

  Source: [sokol_args.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-346) · [LMX adapter: image.lm2:56247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56247) · [sokol_args.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-347) · [LMX adapter: image.lm2:56247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56247)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f89beab4a60f10ac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="example-capi_e48bd3f1f2923583"></a>
### LMX example · `sargs_num_args`

Initialize the Sokol argument parser with two options, `alpha=1` and `beta=2`, after the program name.

```lm2
OptionCount:
    return: int
    run:
        return: image\gpu\sokol\sargs_num_args()
```

The count is 2. The program name is excluded.

[`sargs_num_args`](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e48bd3f1f2923583) · [Reference inputs](../../docs/core_catalog/bindings/graphics_sokol.help.lm2#L43) · [Call check](../../docs/core_catalog/bindings/graphics_sokol.help.lm2#L55)

**Practical examples**

- [Parse launch settings without a graphics window](../../docs/core_catalog/bindings/help/graphics_sokol.md#scenario-more_systems_sokol_arguments)
