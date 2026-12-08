# Graphics and GPU

Graphics and GPU — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56595) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2707) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L58503)

  bind a data buffer to a request (request must not currently have a buffer bound, must be called from response callback

  **Call shape [`sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L58503):**

  ```lm2
  image\gpu\sokol\sfetch_bind_buffer(input_h input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_fetch.h:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2748)

  Source: [sokol_fetch.h:1105](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1105) · [sokol_fetch.h:1106](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1106)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_29e32547e7c87923).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L60363)

  cancel a request that's in flight (will call response callback with .cancelled + .finished)

  **Call shape [`sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L60363):**

  ```lm2
  image\gpu\sokol\sfetch_cancel(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_fetch.h:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2795)

  Source: [sokol_fetch.h:1109](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1109) · [sokol_fetch.h:1110](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1110)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1d1d0999cd245bf5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L60369)

  continue a paused request

  **Call shape [`sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L60369):**

  ```lm2
  image\gpu\sokol\sfetch_continue(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_fetch.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2785)

  Source: [sokol_fetch.h:1113](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1113) · [sokol_fetch.h:1114](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1114)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d57e6fa33b499ea4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L59184)

  get the desc struct that was passed to sfetch_setup()

  **Call shape [`sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L59184):**

  ```lm2
  image\gpu\sokol\sfetch_desc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_fetch.h:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2679)

  Source: [sokol_fetch.h:1091](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1091) · [sokol_fetch.h:1092](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1092)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e030d28b9a93e786).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L59426)

  do per-frame work, moves requests into and out of IO threads, and invokes response-callbacks

  **Call shape [`sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L59426):**

  ```lm2
  image\gpu\sokol\sfetch_dowork()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_fetch.h:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2729)

  Source: [sokol_fetch.h:1102](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1102) · [sokol_fetch.h:1103](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1103)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c816a048b9fc50a1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L60343)

  return true if a handle is valid *and* the request is alive

  **Call shape [`sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L60343):**

  ```lm2
  image\gpu\sokol\sfetch_handle_valid(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_fetch.h:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2693)

  Source: [sokol_fetch.h:1100](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1100) · [sokol_fetch.h:1101](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1101)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a423a31cacd78c04).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L58975)

  return the value of the SFETCH_MAX_PATH implementation config value

  **Call shape [`sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L58975):**

  ```lm2
  image\gpu\sokol\sfetch_max_path()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_fetch.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2689)

  Source: [sokol_fetch.h:1095](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1095) · [sokol_fetch.h:1096](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1096)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_cd4725b56a252026).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L58981)

  return the max userdata size in number of bytes (SFETCH_MAX_USERDATA_UINT64 * sizeof(uint64_t))

  **Call shape [`sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L58981):**

  ```lm2
  image\gpu\sokol\sfetch_max_userdata_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_fetch.h:2685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2685)

  Source: [sokol_fetch.h:1093](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1093) · [sokol_fetch.h:1094](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1094)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_335889a590959b85).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L60375)

  pause a request (will call response callback each frame with .paused)

  **Call shape [`sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L60375):**

  ```lm2
  image\gpu\sokol\sfetch_pause(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_fetch.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2775)

  Source: [sokol_fetch.h:1111](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1111) · [sokol_fetch.h:1112](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1112)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_33535e37564a56ae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L59718)

  send a fetch-request, get handle to request back

  **Call shape [`sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L59718):**

  ```lm2
  image\gpu\sokol\sfetch_send(input_request)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_fetch.h:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2703)

  Source: [sokol_fetch.h:1098](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1098) · [sokol_fetch.h:1099](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_284b03b8528bb0ac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L59707)

  setup sokol-fetch (can be called on multiple threads)

  **Call shape [`sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L59707):**

  ```lm2
  image\gpu\sokol\sfetch_setup(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_fetch.h:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2630)

  Source: [sokol_fetch.h:1085](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1085) · [sokol_fetch.h:1086](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1086)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4d0aa44ade260cb3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59432)

  discard a sokol-fetch context

  **Call shape [`sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59432):**

  ```lm2
  image\gpu\sokol\sfetch_shutdown()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_fetch.h:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2658)

  Source: [sokol_fetch.h:1087](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1087) · [sokol_fetch.h:1088](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6ac27dcbe143a197).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L60354)

  clear the 'buffer binding' of a request, returns previous buffer pointer (can be 0), must be called from response callback

  **Call shape [`sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L60354):**

  ```lm2
  image\gpu\sokol\sfetch_unbind_buffer(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_fetch.h:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2760)

  Source: [sokol_fetch.h:1107](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1107) · [sokol_fetch.h:1108](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1108)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a7de266250cd401c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L59049)

  return true if sokol-fetch has been setup

  **Call shape [`sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L59049):**

  ```lm2
  image\gpu\sokol\sfetch_valid()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_fetch.h:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2674)

  Source: [sokol_fetch.h:1089](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1089) · [sokol_fetch.h:1090](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1090)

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

- [`image\gpu\sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L58674)

  **Call shape [`sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L58674):**

  ```lm2
  image\gpu\sokol\sshape_box_sizes(input_tiles input_vertex_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-961)

  Source: [sokol_shape.h:541](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L541) · [sokol_shape.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b90bcb20ce8f55e8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L58211)

  **Call shape [`sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L58211):**

  ```lm2
  image\gpu\sokol\sshape_build_box(input_state input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1068)

  Source: [sokol_shape.h:531](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L531) · [sokol_shape.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bb138bfb06eac307).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L58222)

  **Call shape [`sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L58222):**

  ```lm2
  image\gpu\sokol\sshape_build_cylinder(input_state input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1297)

  Source: [sokol_shape.h:533](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L533) · [sokol_shape.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2f3dfa252e28cfa1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L58234)

  shape builder functions

  **Call shape [`sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L58234):**

  ```lm2
  image\gpu\sokol\sshape_build_plane(input_state input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1021)

  Source: [sokol_shape.h:529](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L529) · [sokol_shape.h:530](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_88f769846cb783ff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L58245)

  **Call shape [`sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L58245):**

  ```lm2
  image\gpu\sokol\sshape_build_sphere(input_state input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1182)

  Source: [sokol_shape.h:532](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L532) · [sokol_shape.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d7ef51bc1e0c4333).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L58256)

  **Call shape [`sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L58256):**

  ```lm2
  image\gpu\sokol\sshape_build_torus(input_state input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1388)

  Source: [sokol_shape.h:534](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L534) · [sokol_shape.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b5ece30fe812487b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L61879)

  **Call shape [`sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L61879):**

  ```lm2
  image\gpu\sokol\sshape_color_3b(input_r input_g input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-925)

  Source: [sokol_shape.h:560](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L560)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b86514e8d10be983).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L57299)

  **Call shape [`sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L57299):**

  ```lm2
  image\gpu\sokol\sshape_color_3f(input_r input_g input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-917)

  Source: [sokol_shape.h:558](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2ae104dc3333aff7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L61937)

  **Call shape [`sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L61937):**

  ```lm2
  image\gpu\sokol\sshape_color_4b(input_r input_g input_b input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-921)

  Source: [sokol_shape.h:559](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_cc5b69f5e5efd334).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L57334)

  helper functions to build packed color value from floats or bytes

  **Call shape [`sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L57334):**

  ```lm2
  image\gpu\sokol\sshape_color_4f(input_r input_g input_b input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-913)

  Source: [sokol_shape.h:556](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L556) · [sokol_shape.h:557](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e44a5a10b236f44b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59995)

  **Call shape [`sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59995):**

  ```lm2
  image\gpu\sokol\sshape_color_vertex_attr_state(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1520)

  Source: [sokol_shape.h:554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_20d4510bb5648212).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L58708)

  **Call shape [`sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L58708):**

  ```lm2
  image\gpu\sokol\sshape_cylinder_sizes(input_slices input_stacks input_vertex_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-983)

  Source: [sokol_shape.h:543](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L543) · [sokol_shape.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_57840825797312bf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L60029)

  extract sokol-gfx desc structs and primitive ranges from build state

  **Call shape [`sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L60029):**

  ```lm2
  image\gpu\sokol\sshape_element_range(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1472)

  Source: [sokol_shape.h:546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L546) · [sokol_shape.h:547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e8fe70b4048cad60).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59981)

  **Call shape [`sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59981):**

  ```lm2
  image\gpu\sokol\sshape_index_buffer_desc(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1461)

  Source: [sokol_shape.h:549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_10ddf5641d41d16f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L56703)

  adapter function for filling matrix struct from generic float[16] array

  **Call shape [`sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L56703):**

  ```lm2
  image\gpu\sokol\sshape_mat4(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-929)

  Source: [sokol_shape.h:562](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L562) · [sokol_shape.h:563](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_33b57831e88b8c83).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L56708)

  **Call shape [`sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L56708):**

  ```lm2
  image\gpu\sokol\sshape_mat4_transpose(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-935)

  Source: [sokol_shape.h:564](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L564) · [sokol_shape.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L564)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_06a982e736453aa7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60000)

  **Call shape [`sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60000):**

  ```lm2
  image\gpu\sokol\sshape_normal_vertex_attr_state(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1500)

  Source: [sokol_shape.h:552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_407b8db760dc964e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L58681)

  query required vertex- and index-buffer sizes in bytes

  **Call shape [`sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L58681):**

  ```lm2
  image\gpu\sokol\sshape_plane_sizes(input_tiles input_vertex_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-950)

  Source: [sokol_shape.h:539](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L539) · [sokol_shape.h:540](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_54817bff2d3a6f29).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60005)

  **Call shape [`sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60005):**

  ```lm2
  image\gpu\sokol\sshape_position_vertex_attr_state(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1492)

  Source: [sokol_shape.h:551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_861820bd17512a5b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L58715)

  **Call shape [`sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L58715):**

  ```lm2
  image\gpu\sokol\sshape_sphere_sizes(input_slices input_stacks input_vertex_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-972)

  Source: [sokol_shape.h:542](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L542) · [sokol_shape.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e2a9c9a18b8afa52).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60010)

  **Call shape [`sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60010):**

  ```lm2
  image\gpu\sokol\sshape_texcoord_vertex_attr_state(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1510)

  Source: [sokol_shape.h:553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L553)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_02bef11f0222fa28).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L58695)

  **Call shape [`sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L58695):**

  ```lm2
  image\gpu\sokol\sshape_torus_sizes(input_sides input_rings input_vertex_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-994)

  Source: [sokol_shape.h:544](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L544) · [sokol_shape.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L544)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5499efa6c64e373b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59986)

  **Call shape [`sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59986):**

  ```lm2
  image\gpu\sokol\sshape_vertex_buffer_desc(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1450)

  Source: [sokol_shape.h:548](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a106733f86649417).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L60019)

  **Call shape [`sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L60019):**

  ```lm2
  image\gpu\sokol\sshape_vertex_buffer_layout_state(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1485)

  Source: [sokol_shape.h:550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_021e4618d078fe8c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L59971)

  compute size of vertex given optional components

  **Call shape [`sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L59971):**

  ```lm2
  image\gpu\sokol\sshape_vertex_size(input_components)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_shape.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-945)

  Source: [sokol_shape.h:536](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L536) · [sokol_shape.h:537](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L537)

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

- [`image\gpu\glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L30392)

  Selection and Feedback

  **Call shape [`glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L30392):**

  ```lm2
  image\gpu\sdl\glFeedbackBuffer(input_size input_type input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1466) · [SDL_opengl.h:1470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1470)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69a1dc77e914d539).

  **Further reading:** [DevDocs: glFeedbackBuffer](https://devdocs.io/opengl~2.1/glfeedbackbuffer.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L30406)

  **Call shape [`glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L30406):**

  ```lm2
  image\gpu\sdl\glFeedbackBufferxOES(input_n input_type input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5573) · [gl.xml:12126](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d71dd14c166926d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-capture"></a>
### Controlling vertex-output capture

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `primitiveMode` | Primitive category captured by BeginTransformFeedback: points, lines or triangles. End/Pause/Resume operate on the current capture without arguments. |

- [`image\gpu\glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L5176)

  **Call shape [`glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L5176):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedback(input_primitiveMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1508) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_794737f03d20cd01).

  **Further reading:** [DevDocs: glBeginTransformFeedback](https://devdocs.io/opengl~4/glbegintransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L5181)

  **Call shape [`glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L5181):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedbackEXT(input_primitiveMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9022) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d728824b544aa206).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L5186)

  **Call shape [`glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L5186):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedbackNV(input_primitiveMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11728) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bf24e74ec6b96ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48634)

  **Call shape [`glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48634):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedback()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:1509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1509)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de1bc631691c9218).

  **Further reading:** [DevDocs: glEndTransformFeedback](https://devdocs.io/opengl~4/glbegintransformfeedback.xhtml#glEndTransformFeedback) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L48639)

  **Call shape [`glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L48639):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedbackEXT()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:9023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9023)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b125896be102a816).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48644)

  **Call shape [`glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48644):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedbackNV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:11729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11729)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78540e94b7710381).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48694)

  **Call shape [`glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48694):**

  ```lm2
  image\gpu\sdl\glPauseTransformFeedback()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2094)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab0c6bf432195381).

  **Further reading:** [DevDocs: glPauseTransformFeedback](https://devdocs.io/opengl~4/glpausetransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48699)

  **Call shape [`glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48699):**

  ```lm2
  image\gpu\sdl\glPauseTransformFeedbackNV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:11761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11761)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc78e098182d06ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48734)

  **Call shape [`glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48734):**

  ```lm2
  image\gpu\sdl\glResumeTransformFeedback()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:2095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2095)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9158146a2012d095).

  **Further reading:** [DevDocs: glResumeTransformFeedback](https://devdocs.io/opengl~4/glresumetransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48739)

  **Call shape [`glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48739):**

  ```lm2
  image\gpu\sdl\glResumeTransformFeedbackNV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:11762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11762)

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

- [`image\gpu\glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L44602)

  **Call shape [`glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L44602):**

  ```lm2
  image\gpu\sdl\glActiveVaryingNV(input_program input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11735) · [gl.xml:7252](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7252)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ded9bbce6353872).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L43782)

  **Call shape [`glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L43782):**

  ```lm2
  image\gpu\sdl\glGetActiveVaryingNV(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11737) · [gl.xml:13154](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13154)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4409ef4827000905).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L43793)

  **Call shape [`glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L43793):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVarying(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1513) · [gl.xml:15745](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15745)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f61c1f2010ee61e).

  **Further reading:** [DevDocs: glGetTransformFeedbackVarying](https://devdocs.io/opengl~4/glgettransformfeedbackvarying.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L43804)

  **Call shape [`glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L43804):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVaryingEXT(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9028) · [gl.xml:15756](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15756)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ae1cd954221c000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L44324)

  **Call shape [`glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L44324):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVaryingNV(input_program input_index input_location)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11738) · [gl.xml:15767](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15767)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60a39b3dddf81d85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L44591)

  **Call shape [`glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L44591):**

  ```lm2
  image\gpu\sdl\glGetVaryingLocationNV(input_program input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11736) · [gl.xml:15957](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15957)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c892fc37d2a92d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L31112)

  **Call shape [`glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L31112):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackAttribsNV(input_count input_attribs input_bufferMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11730) · [gl.xml:25688](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25688)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28a94f5e48085a6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L9673)

  **Call shape [`glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L9673):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackBufferBase(input_xfb input_index input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3019) · [glTransformFeedbackBufferBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTransformFeedbackBufferBase.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8bd04977e7a4846).

  **Further reading:** [DevDocs: glTransformFeedbackBufferBase](https://devdocs.io/opengl~4/gltransformfeedbackbufferbase.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L44121)

  **Call shape [`glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L44121):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackBufferRange(input_xfb input_index input_buffer input_offset input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3020) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_72a27dc53e1d78dd).

  **Further reading:** [DevDocs: glTransformFeedbackBufferRange](https://devdocs.io/opengl~4/gltransformfeedbackbufferrange.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L31130)

  **Call shape [`glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L31130):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackStreamAttribsNV(input_count input_attribs input_nbuffers input_bufstreams input_bufferMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11739) · [gl.xml:25708](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25708)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2fc9d0c135bf840c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L41684)

  **Call shape [`glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L41684):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryings(input_program input_count input_varyings input_bufferMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1512) · [gl.xml:25716](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25716)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6df4732aa48fdfc4).

  **Further reading:** [DevDocs: glTransformFeedbackVaryings](https://devdocs.io/opengl~4/gltransformfeedbackvaryings.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L41692)

  **Call shape [`glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L41692):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryingsEXT(input_program input_count input_varyings input_bufferMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9027) · [gl.xml:25724](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25724)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ebbf81d0149b5dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L42042)

  **Call shape [`glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L42042):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryingsNV(input_program input_count input_locations input_bufferMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11734) · [gl.xml:25732](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25732)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73666372c3842a65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-reuse"></a>
### Drawing captured results

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id` | Transform-feedback object containing previously captured vertices. |
| `mode`, `stream`, `instancecount` | Primitive mode, selected stream and draw instance count. |

- [`image\gpu\glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L23894)

  **Call shape [`glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L23894):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedback(input_mode input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2096) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1040d0cb0e0793c5).

  **Further reading:** [DevDocs: glDrawTransformFeedback](https://devdocs.io/opengl~4/gldrawtransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L23915)

  **Call shape [`glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L23915):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackEXT(input_mode input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1402) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8db91860aed816ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L24628)

  **Call shape [`glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L24628):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackInstanced(input_mode input_id input_instancecount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2458) · [glDrawTransformFeedbackInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48e218ba4f593c3e).

  **Further reading:** [DevDocs: glDrawTransformFeedbackInstanced](https://devdocs.io/opengl~4/gldrawtransformfeedbackinstanced.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L24643)

  **Call shape [`glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L24643):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackInstancedEXT(input_mode input_id input_instancecount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1403) · [glDrawTransformFeedbackInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f9fb5efd40009dbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L23902)

  **Call shape [`glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L23902):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackNV(input_mode input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11763) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78b84074e5a3917c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L24967)

  **Call shape [`glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L24967):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackStream(input_mode input_id input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2097) · [glDrawTransformFeedbackStream.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackStream.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_496f55aea08673c0).

  **Further reading:** [DevDocs: glDrawTransformFeedbackStream](https://devdocs.io/opengl~4/gldrawtransformfeedbackstream.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L25163)

  **Call shape [`glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L25163):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackStreamInstanced(input_mode input_id input_stream input_instancecount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2459) · [glDrawTransformFeedbackStreamInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackStreamInstanced.xml)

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

- [`image\gpu\glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L24006)

  **Call shape [`glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L24006):**

  ```lm2
  image\gpu\sdl\glBindTransformFeedback(input_target input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2090) · [glBindTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7dbe54fa29b426b).

  **Further reading:** [DevDocs: glBindTransformFeedback](https://devdocs.io/opengl~4/glbindtransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L24012)

  **Call shape [`glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L24012):**

  ```lm2
  image\gpu\sdl\glBindTransformFeedbackNV(input_target input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11757) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c69a9d6d12a5c4f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30779)

  **Call shape [`glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30779):**

  ```lm2
  image\gpu\sdl\glCreateTransformFeedbacks(input_n input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3018) · [glCreateTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateTransformFeedbacks.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_276c5977203af395).

  **Further reading:** [DevDocs: glCreateTransformFeedbacks](https://devdocs.io/opengl~4/glcreatetransformfeedbacks.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L31253)

  **Call shape [`glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L31253):**

  ```lm2
  image\gpu\sdl\glDeleteTransformFeedbacks(input_n input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2091) · [glDeleteTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTransformFeedbacks.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_658ce86beb49197d).

  **Further reading:** [DevDocs: glDeleteTransformFeedbacks](https://devdocs.io/opengl~4/gldeletetransformfeedbacks.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L31259)

  **Call shape [`glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L31259):**

  ```lm2
  image\gpu\sdl\glDeleteTransformFeedbacksNV(input_n input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11758) · [glDeleteTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTransformFeedbacks.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3e6a929f9c00245).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30803)

  **Call shape [`glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30803):**

  ```lm2
  image\gpu\sdl\glGenTransformFeedbacks(input_n input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2092) · [glGenTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTransformFeedbacks.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91b1b1531e7d923f).

  **Further reading:** [DevDocs: glGenTransformFeedbacks](https://devdocs.io/opengl~4/glgentransformfeedbacks.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L30809)

  **Call shape [`glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L30809):**

  ```lm2
  image\gpu\sdl\glGenTransformFeedbacksNV(input_n input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11759) · [glGenTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTransformFeedbacks.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cedb857cb3dce773).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L35255)

  **Call shape [`glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L35255):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbacki64_v(input_xfb input_pname input_index input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3023) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_530dccaa29b4296a).

  **Further reading:** [DevDocs: glGetTransformFeedbacki64_v](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbacki64_v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L35236)

  **Call shape [`glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L35236):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbacki_v(input_xfb input_pname input_index input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3022) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ececf2be88d287cd).

  **Further reading:** [DevDocs: glGetTransformFeedbacki_v](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbacki_v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L36280)

  **Call shape [`glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L36280):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackiv(input_xfb input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3021) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c98c7b2e70a026ad).

  **Further reading:** [DevDocs: glGetTransformFeedbackiv](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbackiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L8638)

  **Call shape [`glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L8638):**

  ```lm2
  image\gpu\sdl\glIsTransformFeedback(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2093) · [glIsTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTransformFeedback.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_804a145b1a094811).

  **Further reading:** [DevDocs: glIsTransformFeedback](https://devdocs.io/opengl~4/glistransformfeedback.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L8643)

  **Call shape [`glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L8643):**

  ```lm2
  image\gpu\sdl\glIsTransformFeedbackNV(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11760) · [glIsTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTransformFeedback.xml)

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

- [`image\gpu\glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L3744)

  **Call shape [`glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L3744):**

  ```lm2
  image\gpu\sdl\glDeformSGIX(input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12830) · [gl.xml:10669](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10669)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e03489b20be1a62f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L13712)

  **Call shape [`glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L13712):**

  ```lm2
  image\gpu\sdl\glDeformationMap3dSGIX(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_w1 input_w2 input_wstride input_worder input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12828) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a116dde71c8b8b43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L19402)

  **Call shape [`glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L19402):**

  ```lm2
  image\gpu\sdl\glDeformationMap3fSGIX(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_w1 input_w2 input_wstride input_worder input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12829) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_74e0b11ade6363e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L4454)

  **Call shape [`glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L4454):**

  ```lm2
  image\gpu\sdl\glEvalCoord1d(input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1424) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a64f8ac7be1306ed).

  **Further reading:** [DevDocs: glEvalCoord1d](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L49534)

  **Call shape [`glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L49534):**

  ```lm2
  image\gpu\sdl\glEvalCoord1dv(input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1427) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3c4fc845653dd07).

  **Further reading:** [DevDocs: glEvalCoord1dv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L6677)

  **Call shape [`glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L6677):**

  ```lm2
  image\gpu\sdl\glEvalCoord1f(input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1425) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ccb486a08f72e1d9).

  **Further reading:** [DevDocs: glEvalCoord1f](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L49994)

  **Call shape [`glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L49994):**

  ```lm2
  image\gpu\sdl\glEvalCoord1fv(input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1428) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8cf0521d5d4cda6).

  **Further reading:** [DevDocs: glEvalCoord1fv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L5871)

  **Call shape [`glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L5871):**

  ```lm2
  image\gpu\sdl\glEvalCoord1xOES(input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5569) · [gl.xml:11952](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11952)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de821ce8e34c66d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L49731)

  **Call shape [`glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L49731):**

  ```lm2
  image\gpu\sdl\glEvalCoord1xvOES(input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5570) · [gl.xml:11956](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11956)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f1e13d368ee1a55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L4467)

  **Call shape [`glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L4467):**

  ```lm2
  image\gpu\sdl\glEvalCoord2d(input_u input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1430) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95aeb6079ae64946).

  **Further reading:** [DevDocs: glEvalCoord2d](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L49540)

  **Call shape [`glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L49540):**

  ```lm2
  image\gpu\sdl\glEvalCoord2dv(input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1433) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68ed0921cbb5ca37).

  **Further reading:** [DevDocs: glEvalCoord2dv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L6690)

  **Call shape [`glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L6690):**

  ```lm2
  image\gpu\sdl\glEvalCoord2f(input_u input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1431) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39e511e01d3a8f1b).

  **Further reading:** [DevDocs: glEvalCoord2f](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L50000)

  **Call shape [`glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L50000):**

  ```lm2
  image\gpu\sdl\glEvalCoord2fv(input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1434) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afc0df96cf6af7b1).

  **Further reading:** [DevDocs: glEvalCoord2fv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L5882)

  **Call shape [`glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L5882):**

  ```lm2
  image\gpu\sdl\glEvalCoord2xOES(input_u input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5571) · [gl.xml:11982](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11982)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_921d1ce6127790d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49736)

  **Call shape [`glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49736):**

  ```lm2
  image\gpu\sdl\glEvalCoord2xvOES(input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5572) · [gl.xml:11987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3389d434f8c5978).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L5383)

  **Call shape [`glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L5383):**

  ```lm2
  image\gpu\sdl\glEvalMapsNV(input_target input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10233) · [gl.xml:11991](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11991)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6ea2dda121efc4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L20393)

  **Call shape [`glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L20393):**

  ```lm2
  image\gpu\sdl\glEvalMesh1(input_mode input_i1 input_i2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1448) · [glEvalMesh.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalMesh.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb00eb7ca95eff01).

  **Further reading:** [DevDocs: glEvalMesh1](https://devdocs.io/opengl~2.1/glevalmesh1.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L20517)

  **Call shape [`glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L20517):**

  ```lm2
  image\gpu\sdl\glEvalMesh2(input_mode input_i1 input_i2 input_j1 input_j2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1450) · [glEvalMesh.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalMesh.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1dd2024079a2d94).

  **Further reading:** [DevDocs: glEvalMesh2](https://devdocs.io/opengl~2.1/glevalmesh.xml#glEvalMesh2) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L7239)

  **Call shape [`glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L7239):**

  ```lm2
  image\gpu\sdl\glEvalPoint1(input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1444) · [glEvalPoint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalPoint.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a3df4d89ab5d012).

  **Further reading:** [DevDocs: glEvalPoint1](https://devdocs.io/opengl~2.1/glevalpoint.xml#glEvalPoint1) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L7250)

  **Call shape [`glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L7250):**

  ```lm2
  image\gpu\sdl\glEvalPoint2(input_i input_j)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1446) · [glEvalPoint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalPoint.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8ef124f9ea7a474).

  **Further reading:** [DevDocs: glEvalPoint2](https://devdocs.io/opengl~2.1/glevalpoint2.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L48654)

  **Call shape [`glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L48654):**

  ```lm2
  image\gpu\sdl\glEvaluateDepthValuesARB()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:4302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4302)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36934106ae02bb12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L3749)

  **Call shape [`glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L3749):**

  ```lm2
  image\gpu\sdl\glLoadIdentityDeformationMapSGIX(input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12831) · [gl.xml:17344](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17344)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7772f3cdd009442).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1d`](../../docs/core_catalog/bindings/image.lm2#L13782)

  Evaluators

  **Call shape [`glMap1d`](../../docs/core_catalog/bindings/image.lm2#L13782):**

  ```lm2
  image\gpu\sdl\glMap1d(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1400) · [SDL_opengl.h:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1404)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fd658bc35d39cf6).

  **Further reading:** [DevDocs: glMap1d](https://devdocs.io/opengl~2.1/glmap1.xml#glMap1d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1f`](../../docs/core_catalog/bindings/image.lm2#L19471)

  **Call shape [`glMap1f`](../../docs/core_catalog/bindings/image.lm2#L19471):**

  ```lm2
  image\gpu\sdl\glMap1f(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1407) · [glMap1.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap1.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3f66c8dfdfb521e).

  **Further reading:** [DevDocs: glMap1f](https://devdocs.io/opengl~2.1/glmap1.xml#glMap1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L18968)

  **Call shape [`glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L18968):**

  ```lm2
  image\gpu\sdl\glMap1xOES(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5585) · [gl.xml:17487](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17487)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43acdef80ecfc02b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2d`](../../docs/core_catalog/bindings/image.lm2#L13754)

  **Call shape [`glMap2d`](../../docs/core_catalog/bindings/image.lm2#L13754):**

  ```lm2
  image\gpu\sdl\glMap2d(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1411) · [glMap2.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap2.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1177683a7d49e711).

  **Further reading:** [DevDocs: glMap2d](https://devdocs.io/opengl~2.1/glmap2.xml#glMap2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2f`](../../docs/core_catalog/bindings/image.lm2#L19444)

  **Call shape [`glMap2f`](../../docs/core_catalog/bindings/image.lm2#L19444):**

  ```lm2
  image\gpu\sdl\glMap2f(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1415) · [glMap2.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap2.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84ea7c16661f6cd1).

  **Further reading:** [DevDocs: glMap2f](https://devdocs.io/opengl~2.1/glmap2.xml#glMap2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L18996)

  **Call shape [`glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L18996):**

  ```lm2
  image\gpu\sdl\glMap2xOES(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5586) · [gl.xml:17524](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17524)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48d593ee93588f17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L28080)

  **Call shape [`glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L28080):**

  ```lm2
  image\gpu\sdl\glMapGrid1d(input_un input_u1 input_u2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1436) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c52c6ea0b3023c5).

  **Further reading:** [DevDocs: glMapGrid1d](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid1d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L28462)

  **Call shape [`glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L28462):**

  ```lm2
  image\gpu\sdl\glMapGrid1f(input_un input_u1 input_u2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1437) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_370815cd738862fb).

  **Further reading:** [DevDocs: glMapGrid1f](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L28392)

  **Call shape [`glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L28392):**

  ```lm2
  image\gpu\sdl\glMapGrid1xOES(input_n input_u1 input_u2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5587) · [gl.xml:17596](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17596)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c05a79ab1bd0d505).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L28134)

  **Call shape [`glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L28134):**

  ```lm2
  image\gpu\sdl\glMapGrid2d(input_un input_u1 input_u2 input_vn input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1439) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_806237beadb61246).

  **Further reading:** [DevDocs: glMapGrid2d](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L28533)

  **Call shape [`glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L28533):**

  ```lm2
  image\gpu\sdl\glMapGrid2f(input_un input_u1 input_u2 input_vn input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1441) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edaf50311ce7efb5).

  **Further reading:** [DevDocs: glMapGrid2f](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L28410)

  **Call shape [`glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L28410):**

  ```lm2
  image\gpu\sdl\glMapGrid2xOES(input_n input_u1 input_u2 input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5588) · [gl.xml:17622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9d98255d71a9b4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L18413)

  **Call shape [`glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L18413):**

  ```lm2
  image\gpu\sdl\glMapParameterfvNV(input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10227)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0214383baa1986c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L18591)

  **Call shape [`glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L18591):**

  ```lm2
  image\gpu\sdl\glMapParameterivNV(input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10226)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9263cf610b970f4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L27093)

  **Call shape [`glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L27093):**

  ```lm2
  image\gpu\sdl\glPatchParameterfv(input_pname input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2089) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_597336087d6d6c52).

  **Further reading:** [DevDocs: glPatchParameterfv](https://devdocs.io/opengl~4/glpatchparameter.xhtml#glPatchParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L19673)

  **Call shape [`glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L19673):**

  ```lm2
  image\gpu\sdl\glPatchParameteri(input_pname input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2088) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7c9e1cb7fbd5ef8).

  **Further reading:** [DevDocs: glPatchParameteri](https://devdocs.io/opengl~4/glpatchparameter.xhtml#glPatchParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L19685)

  **Call shape [`glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L19685):**

  ```lm2
  image\gpu\sdl\glPatchParameteriEXT(input_pname input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2096) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_309c7cae4d7f8ae6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L19692)

  **Call shape [`glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L19692):**

  ```lm2
  image\gpu\sdl\glPatchParameteriOES(input_pname input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L569) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ed481da0a19364b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L49492)

  **Call shape [`glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L49492):**

  ```lm2
  image\gpu\sdl\glReferencePlaneSGIX(input_equation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12841) · [gl.xml:22492](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22492)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4855ab9fd2d412f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L6095)

  **Call shape [`glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L6095):**

  ```lm2
  image\gpu\sdl\glTessellationFactorAMD(input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6104) · [gl.xml:23837](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23837)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5969220804cdade).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L4997)

  **Call shape [`glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L4997):**

  ```lm2
  image\gpu\sdl\glTessellationModeAMD(input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6105) · [gl.xml:23841](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23841)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1985da7e11d5948).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L24429)

  **Call shape [`glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L24429):**

  ```lm2
  image\gpu\sdl\glMapControlPointsNV(input_target input_index input_type input_ustride input_vstride input_uorder input_vorder input_packed input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10225) · [gl.xml:17570](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17570)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de052b7a76ee7a29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L19033)

  **Call shape [`glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L19033):**

  ```lm2
  image\gpu\sdl\glPNTrianglesfATI(input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6559) · [gl.xml:19987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ebe22bd0f8bdb6ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L19578)

  **Call shape [`glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L19578):**

  ```lm2
  image\gpu\sdl\glPNTrianglesiATI(input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6558) · [gl.xml:19992](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19992)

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

- [`image\gpu\GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L49092)

  Call this to resume GPU operation on Xbox when you receive the SDL_EVENT_WILL_ENTER_FOREGROUND event.

  **Call shape [`SDL_GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L49092):**

  ```lm2
  image\gpu\sdl\GDKResumeGPU(input_device)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [SDL_core_unsupported.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-68) · [SDL_gpu_d3d12.c:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2Fd3d12%2FSDL_gpu_d3d12.c&lang=en#line-9695)

  Source: [SDL_gpu.h:4615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4615) · [SDL_gpu.h:4628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4628)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f92ead9a2b6be6b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GDKResumeGPU](https://wiki.libsdl.org/SDL3/SDL_GDKResumeGPU) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9644)

  **Call shape [`glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9644):**

  ```lm2
  image\gpu\sdl\glBeginVideoCaptureNV(input_video_capture_slot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12214) · [gl.xml:7509](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7509)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f630fc290c656502).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L42890)

  **Call shape [`glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L42890):**

  ```lm2
  image\gpu\sdl\glBindVideoCaptureStreamBufferNV(input_video_capture_slot input_stream input_frame_region input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12215) · [gl.xml:7842](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7842)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2d0006b8f44a15c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L42804)

  **Call shape [`glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L42804):**

  ```lm2
  image\gpu\sdl\glBindVideoCaptureStreamTextureNV(input_video_capture_slot input_stream input_frame_region input_target input_texture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12216) · [gl.xml:7849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7849)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08f6fccffaf40760).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9649)

  **Call shape [`glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9649):**

  ```lm2
  image\gpu\sdl\glEndVideoCaptureNV(input_video_capture_slot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12217) · [gl.xml:11928](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11928)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d28b86564184737).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L42958)

  **Call shape [`glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L42958):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamdvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12221) · [gl.xml:16167](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16167)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26a16c5c81dbe7da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L42974)

  **Call shape [`glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L42974):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamfvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12220) · [gl.xml:16174](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16c47323120a714f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L43064)

  **Call shape [`glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L43064):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamivNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12219) · [gl.xml:16181](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16181)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d103706ab2e3a7d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L36251)

  **Call shape [`glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L36251):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureivNV(input_video_capture_slot input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12218) · [gl.xml:16188](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16188)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_596952fed3b4c88c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L48684)

  **Call shape [`glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L48684):**

  ```lm2
  image\gpu\sdl\glLGPUInterlockNVX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:9832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9832)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f31bac6a537eefe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L42585)

  **Call shape [`glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L42585):**

  ```lm2
  image\gpu\sdl\glPresentFrameDualFillNV(input_video_slot input_minPresentTime input_beginPresentTimeId input_presentDurationId input_type input_target0 input_fill0 input_target1 input_fill1 input_target2 input_fill2 input_target3 input_fill3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11163) · [gl.xml:20549](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20549)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bf3eade1cbe7d42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L42615)

  **Call shape [`glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L42615):**

  ```lm2
  image\gpu\sdl\glPresentFrameKeyedNV(input_video_slot input_minPresentTime input_beginPresentTimeId input_presentDurationId input_type input_target0 input_fill0 input_key0 input_target1 input_fill1 input_key1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11162) · [gl.xml:20565](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20565)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_adbbbea1a8f31ee1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L48769)

  **Call shape [`glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L48769):**

  ```lm2
  image\gpu\sdl\glVDPAUFiniNV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:11793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11793)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de8c53f7ce456197).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L45575)

  **Call shape [`glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L45575):**

  ```lm2
  image\gpu\sdl\glVDPAUGetSurfaceivNV(input_surface input_pname input_count input_length input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11798) · [gl.xml:26690](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26690)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f224222a19f86a19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L11108)

  **Call shape [`glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L11108):**

  ```lm2
  image\gpu\sdl\glVDPAUInitNV(input_vdpDevice input_getProcAddress)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11792) · [gl.xml:26698](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26698)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a618296e64415b1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9771)

  **Call shape [`glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9771):**

  ```lm2
  image\gpu\sdl\glVDPAUIsSurfaceNV(input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11796) · [gl.xml:26703](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26703)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a77e07970cf4a2de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31626)

  **Call shape [`glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31626):**

  ```lm2
  image\gpu\sdl\glVDPAUMapSurfacesNV(input_numSurfaces input_surfaces)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11800) · [gl.xml:26707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26707)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23f0a3f9162d6b80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45719)

  **Call shape [`glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45719):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterOutputSurfaceNV(input_vdpSurface input_target input_numTextureNames input_textureNames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11795) · [gl.xml:26712](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26712)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_921974159bcf9c02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45727)

  **Call shape [`glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45727):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterVideoSurfaceNV(input_vdpSurface input_target input_numTextureNames input_textureNames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11794) · [gl.xml:26719](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26719)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ed1b24081ef312b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L45745)

  **Call shape [`glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L45745):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterVideoSurfaceWithPictureStructureNV(input_vdpSurface input_target input_numTextureNames input_textureNames input_isFrameStructure)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11809) · [gl.xml:26726](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26726)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5756ee2dc0440ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L45557)

  **Call shape [`glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L45557):**

  ```lm2
  image\gpu\sdl\glVDPAUSurfaceAccessNV(input_surface input_access)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11799) · [gl.xml:26734](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26734)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10297b55f3d7489d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31615)

  **Call shape [`glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31615):**

  ```lm2
  image\gpu\sdl\glVDPAUUnmapSurfacesNV(input_numSurface input_surfaces)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11801) · [gl.xml:26739](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26739)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1658335ed553f7b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9780)

  **Call shape [`glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9780):**

  ```lm2
  image\gpu\sdl\glVDPAUUnregisterSurfaceNV(input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11797) · [gl.xml:26744](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26744)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd942aff28090087).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L44488)

  **Call shape [`glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L44488):**

  ```lm2
  image\gpu\sdl\glVideoCaptureNV(input_video_capture_slot input_sequence_num input_capture_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12222) · [gl.xml:29123](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62a8993278f72345).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L43149)

  **Call shape [`glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L43149):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterdvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12225) · [gl.xml:29129](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c47d1d30736bad3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L43180)

  **Call shape [`glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L43180):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterfvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12224) · [gl.xml:29136](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29136)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1aee80803b91f7cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L43196)

  **Call shape [`glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L43196):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterivNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12223) · [gl.xml:29143](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29143)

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

- [`image\gpu\glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L26097)

  **Call shape [`glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L26097):**

  ```lm2
  image\gpu\sdl\glDeleteNamesAMD(input_identifier input_num input_names)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5934) · [gl.xml:10780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dfe57c8e8cdacd75).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L25890)

  **Call shape [`glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L25890):**

  ```lm2
  image\gpu\sdl\glGenNamesAMD(input_identifier input_num input_names)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5933) · [gl.xml:12870](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12870)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8314ba36fd3884be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L14247)

  **Call shape [`glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L14247):**

  ```lm2
  image\gpu\sdl\glGenSymbolsEXT(input_datatype input_storagetype input_range input_components)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9297) · [gl.xml:12963](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12963)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_259285efcd54df8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInitNames`](../../docs/core_catalog/bindings/image.lm2#L48797)

  **Call shape [`glInitNames`](../../docs/core_catalog/bindings/image.lm2#L48797):**

  ```lm2
  image\gpu\sdl\glInitNames()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl.h:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1476)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a36e2730e8c747b1).

  **Further reading:** [DevDocs: glInitNames](https://devdocs.io/opengl~2.1/glinitnames.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadName`](../../docs/core_catalog/bindings/image.lm2#L8989)

  **Call shape [`glLoadName`](../../docs/core_catalog/bindings/image.lm2#L8989):**

  ```lm2
  image\gpu\sdl\glLoadName(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1478) · [glLoadName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0386971c6f83ca3e).

  **Further reading:** [DevDocs: glLoadName](https://devdocs.io/opengl~2.1/glloadname.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L6654)

  **Call shape [`glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L6654):**

  ```lm2
  image\gpu\sdl\glPassThrough(input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1472) · [glPassThrough.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPassThrough.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53cf5e0798c18dcf).

  **Further reading:** [DevDocs: glPassThrough](https://devdocs.io/opengl~2.1/glpassthrough.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L5862)

  **Call shape [`glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L5862):**

  ```lm2
  image\gpu\sdl\glPassThroughxOES(input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5598) · [gl.xml:20008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20008)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87fc61a731f458a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopName`](../../docs/core_catalog/bindings/image.lm2#L48823)

  **Call shape [`glPopName`](../../docs/core_catalog/bindings/image.lm2#L48823):**

  ```lm2
  image\gpu\sdl\glPopName()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl.h:1482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1482)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85f990fdf8dfbbf7).

  **Further reading:** [DevDocs: glPopName](https://devdocs.io/opengl~2.1/glpopname.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushName`](../../docs/core_catalog/bindings/image.lm2#L8994)

  **Call shape [`glPushName`](../../docs/core_catalog/bindings/image.lm2#L8994):**

  ```lm2
  image\gpu\sdl\glPushName(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1480) · [glPushName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_885dea56f973d072).

  **Further reading:** [DevDocs: glPushName](https://devdocs.io/opengl~2.1/glpushname.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L4942)

  **Call shape [`glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L4942):**

  ```lm2
  image\gpu\sdl\glRenderMode(input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L866) · [glRenderMode.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRenderMode.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff9de020440cf6a6).

  **Further reading:** [DevDocs: glRenderMode](https://devdocs.io/opengl~2.1/glrendermode.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L31000)

  **Call shape [`glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L31000):**

  ```lm2
  image\gpu\sdl\glSelectBuffer(input_size input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1474) · [glSelectBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSelectBuffer.xml)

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

- [`image\gpu\sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L57387)

  set a new virtual canvas size in screen pixels

  **Call shape [`sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L57387):**

  ```lm2
  image\gpu\sokol\sdtx_canvas(input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4522)

  Source: [sokol_debugtext.h:727](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L727) · [sokol_debugtext.h:728](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L728)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1b243b73f44475aa).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L61806)

  **Call shape [`sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L61806):**

  ```lm2
  image\gpu\sokol\sdtx_color1i(input_rgba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4649)

  Source: [sokol_debugtext.h:748](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L748)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5ad1044ab21486a2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L61892)

  set the current text color

  **Call shape [`sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L61892):**

  ```lm2
  image\gpu\sokol\sdtx_color3b(input_r input_g input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4617)

  Source: [sokol_debugtext.h:743](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L743) · [sokol_debugtext.h:744](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L744)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6bec9442227d3dbe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L57311)

  **Call shape [`sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L57311):**

  ```lm2
  image\gpu\sokol\sdtx_color3f(input_r input_g input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4625)

  Source: [sokol_debugtext.h:745](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L745)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0a9c2a9e3046e7b7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L61951)

  **Call shape [`sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L61951):**

  ```lm2
  image\gpu\sokol\sdtx_color4b(input_r input_g input_b input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4633)

  Source: [sokol_debugtext.h:746](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L746)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5f0110e15f8740ae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L57348)

  **Call shape [`sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L57348):**

  ```lm2
  image\gpu\sokol\sdtx_color4f(input_r input_g input_b input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4641)

  Source: [sokol_debugtext.h:747](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L747)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1f90e5c76e116490).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L60196)

  **Call shape [`sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L60196):**

  ```lm2
  image\gpu\sokol\sdtx_context_draw(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4731)

  Source: [sokol_debugtext.h:717](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L717)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9d159c9f4d3865db).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L58453)

  **Call shape [`sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L58453):**

  ```lm2
  image\gpu\sokol\sdtx_context_draw_layer(input_ctx input_layer_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4747)

  Source: [sokol_debugtext.h:719](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L719) · [sokol_debugtext.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L719)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_978a90d1e255b643).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L59397)

  **Call shape [`sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L59397):**

  ```lm2
  image\gpu\sokol\sdtx_crlf()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4608)

  Source: [sokol_debugtext.h:741](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L741)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_dc4c2b0a6d97fb84).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L59127)

  **Call shape [`sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L59127):**

  ```lm2
  image\gpu\sokol\sdtx_default_context()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4501)

  Source: [sokol_debugtext.h:713](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L713)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_589bfb39595d12d6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L60201)

  **Call shape [`sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L60201):**

  ```lm2
  image\gpu\sokol\sdtx_destroy_context(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4473)

  Source: [sokol_debugtext.h:710](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L710)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d1b7aaddb5dce3ca).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L59403)

  drawing functions (call inside sokol-gfx render pass)

  **Call shape [`sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L59403):**

  ```lm2
  image\gpu\sokol\sdtx_draw()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4723)

  Source: [sokol_debugtext.h:715](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L715) · [sokol_debugtext.h:716](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L716)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c338f542c7e21e39).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L57720)

  **Call shape [`sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L57720):**

  ```lm2
  image\gpu\sokol\sdtx_draw_layer(input_layer_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4739)

  Source: [sokol_debugtext.h:718](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L718) · [sokol_debugtext.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L718)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_15b06f2fd6ab3c66).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L57680)

  switch to a different font

  **Call shape [`sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L57680):**

  ```lm2
  image\gpu\sokol\sdtx_font(input_font_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4513)

  Source: [sokol_debugtext.h:724](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L724) · [sokol_debugtext.h:725](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L725)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ef0e67f19d58f34e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L59140)

  **Call shape [`sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L59140):**

  ```lm2
  image\gpu\sokol\sdtx_font_c64()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4451)

  Source: [sokol_debugtext.h:705](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L705)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9750597071322422).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L59145)

  **Call shape [`sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L59145):**

  ```lm2
  image\gpu\sokol\sdtx_font_cpc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4446)

  Source: [sokol_debugtext.h:704](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L704)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ad2b724a0d363f6e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L59151)

  builtin font data (use to populate sdtx_desc.font[])

  **Call shape [`sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L59151):**

  ```lm2
  image\gpu\sokol\sdtx_font_kc853()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4431)

  Source: [sokol_debugtext.h:700](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L700) · [sokol_debugtext.h:701](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L701)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1c124ff15efc715e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L59156)

  **Call shape [`sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L59156):**

  ```lm2
  image\gpu\sokol\sdtx_font_kc854()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4436)

  Source: [sokol_debugtext.h:702](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a95e7f4998967af1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L59161)

  **Call shape [`sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L59161):**

  ```lm2
  image\gpu\sokol\sdtx_font_oric()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4456)

  Source: [sokol_debugtext.h:706](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2310b78e995a933e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L59166)

  **Call shape [`sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L59166):**

  ```lm2
  image\gpu\sokol\sdtx_font_z1013()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4441)

  Source: [sokol_debugtext.h:703](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L703)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_18148aed3c977434).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L59175)

  language bindings helper: get the internal printf format buffer

  **Call shape [`sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L59175):**

  ```lm2
  image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4713)

  Source: [sokol_debugtext.h:757](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L757) · [sokol_debugtext.h:758](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L758)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f5daf4dc9ed8cedf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L59132)

  **Call shape [`sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L59132):**

  ```lm2
  image\gpu\sokol\sdtx_get_context()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4496)

  Source: [sokol_debugtext.h:712](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_eed6e1cce0f2ccae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L59409)

  cursor movement functions (relative to origin in character grid coordinates)

  **Call shape [`sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L59409):**

  ```lm2
  image\gpu\sokol\sdtx_home()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4549)

  Source: [sokol_debugtext.h:733](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L733) · [sokol_debugtext.h:734](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L734)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_093d3a6c6fa8a54a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L57726)

  switch render layer

  **Call shape [`sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L57726):**

  ```lm2
  image\gpu\sokol\sdtx_layer(input_layer_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4505)

  Source: [sokol_debugtext.h:721](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L721) · [sokol_debugtext.h:722](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L722)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a201bc2aea883220).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L59666)

  context functions

  **Call shape [`sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L59666):**

  ```lm2
  image\gpu\sokol\sdtx_make_context(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4461)

  Source: [sokol_debugtext.h:708](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L708) · [sokol_debugtext.h:709](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L709)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_61786012798584d1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L57195)

  **Call shape [`sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L57195):**

  ```lm2
  image\gpu\sokol\sdtx_move(input_dx input_dy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4583)

  Source: [sokol_debugtext.h:738](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L738) · [sokol_debugtext.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L738)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5772101e93494b4b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L57203)

  **Call shape [`sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L57203):**

  ```lm2
  image\gpu\sokol\sdtx_move_x(input_dx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4592)

  Source: [sokol_debugtext.h:739](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L739) · [sokol_debugtext.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L739)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_201be948beb789c9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L57211)

  **Call shape [`sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L57211):**

  ```lm2
  image\gpu\sokol\sdtx_move_y(input_dy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4600)

  Source: [sokol_debugtext.h:740](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L740) · [sokol_debugtext.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L740)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8ab59d57a4895e3a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L57406)

  set a new origin in character grid coordinates

  **Call shape [`sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L57406):**

  ```lm2
  image\gpu\sokol\sdtx_origin(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4540)

  Source: [sokol_debugtext.h:730](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L730) · [sokol_debugtext.h:731](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L731)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_203dc6b697e9ade7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L57412)

  **Call shape [`sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L57412):**

  ```lm2
  image\gpu\sokol\sdtx_pos(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4558)

  Source: [sokol_debugtext.h:735](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L735)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_644b59e63d606722).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L57395)

  **Call shape [`sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L57395):**

  ```lm2
  image\gpu\sokol\sdtx_pos_x(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4567)

  Source: [sokol_debugtext.h:736](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L736)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1908f83534139a83).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L57642)

  **Call shape [`sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L57642):**

  ```lm2
  image\gpu\sokol\sdtx_pos_y(input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4575)

  Source: [sokol_debugtext.h:737](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L737)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7eb3a91df056ef72).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_printf`](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3f19a11d23165678)

  **Call form `sdtx_printf`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [sokol_debugtext.h:4700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4700)

  Source: [sokol_debugtext.h:754](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L754)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3f19a11d23165678).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L56603)

  text rendering

  **Call shape [`sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L56603):**

  ```lm2
  image\gpu\sokol\sdtx_putc(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4657)

  Source: [sokol_debugtext.h:750](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L750) · [sokol_debugtext.h:751](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L751)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0636c408909c897a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L57759)

  **Call shape [`sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L57759):**

  ```lm2
  image\gpu\sokol\sdtx_putr(input_str input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4676)

  Source: [sokol_debugtext.h:753](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L753) · [sokol_debugtext.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L753)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_96a532c193633905).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L56692)

  **Call shape [`sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L56692):**

  ```lm2
  image\gpu\sokol\sdtx_puts(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4665)

  Source: [sokol_debugtext.h:752](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L752)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0649b9dc2dca3ce5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L60206)

  **Call shape [`sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L60206):**

  ```lm2
  image\gpu\sokol\sdtx_set_context(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4485)

  Source: [sokol_debugtext.h:711](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L711)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bf10a822c4e5deec).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L59676)

  initialization/shutdown

  **Call shape [`sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L59676):**

  ```lm2
  image\gpu\sokol\sdtx_setup(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4408)

  Source: [sokol_debugtext.h:696](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L696) · [sokol_debugtext.h:697](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L697)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3a78e512e288d930).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59414)

  **Call shape [`sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59414):**

  ```lm2
  image\gpu\sokol\sdtx_shutdown()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_debugtext.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4420)

  Source: [sokol_debugtext.h:698](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L698)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7dd2b9d55b20b83a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L57794)

  **Call shape [`sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L57794):**

  ```lm2
  image\gpu\sokol\sdtx_vprintf(input_fmt input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_debugtext.h:4690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4690)

  Source: [sokol_debugtext.h:755](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L755)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fe3196d5d07f52ad).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="purpose-timing"></a>
## Time and frame counters

Time counters measure intervals, while frame information relates them to the application loop. Capture two values from the same clock and convert their difference to the required time unit.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ticks`, `start_ticks`, `old_ticks`, `new_ticks`, `frame_ticks`, `last_time` | Timer values: interval endpoints, frame duration or saved previous time. Conversion methods translate a tick difference to the requested units. |

- [`image\gpu\stm_diff`](../../docs/core_catalog/bindings/image.lm2#L61832)

  **Call shape [`stm_diff`](../../docs/core_catalog/bindings/image.lm2#L61832):**

  ```lm2
  image\gpu\sokol\stm_diff(input_new_ticks input_old_ticks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_time.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-250)

  Source: [sokol_time.h:130](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L130) · [sokol_time.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_92a4a1aa930f5163).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L60039)

  **Call shape [`stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L60039):**

  ```lm2
  image\gpu\sokol\stm_laptime(input_last_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_time.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-263)

  Source: [sokol_time.h:132](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L132) · [sokol_time.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_766ba63b960c2ded).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_ms`](../../docs/core_catalog/bindings/image.lm2#L61850)

  **Call shape [`stm_ms`](../../docs/core_catalog/bindings/image.lm2#L61850):**

  ```lm2
  image\gpu\sokol\stm_ms(input_ticks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_time.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-307)

  Source: [sokol_time.h:135](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L135) · [sokol_time.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_eccd8e7cba61f777).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_now`](../../docs/core_catalog/bindings/image.lm2#L59348)

  **Call shape [`stm_now`](../../docs/core_catalog/bindings/image.lm2#L59348):**

  ```lm2
  image\gpu\sokol\stm_now()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_time.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-229)

  Source: [sokol_time.h:129](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c8173e9ca0ee1262).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_ns`](../../docs/core_catalog/bindings/image.lm2#L61855)

  **Call shape [`stm_ns`](../../docs/core_catalog/bindings/image.lm2#L61855):**

  ```lm2
  image\gpu\sokol\stm_ns(input_ticks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_time.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-315)

  Source: [sokol_time.h:137](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L137) · [sokol_time.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9a4884222a1a3e19).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L61821)

  **Call shape [`stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L61821):**

  ```lm2
  image\gpu\sokol\stm_round_to_common_refresh_rate(input_frame_ticks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_time.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-289)

  Source: [sokol_time.h:133](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L133) · [sokol_time.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9f09852af8c33a50).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_sec`](../../docs/core_catalog/bindings/image.lm2#L61860)

  **Call shape [`stm_sec`](../../docs/core_catalog/bindings/image.lm2#L61860):**

  ```lm2
  image\gpu\sokol\stm_sec(input_ticks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_time.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-303)

  Source: [sokol_time.h:134](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L134) · [sokol_time.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_73339a629a394836).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_setup`](../../docs/core_catalog/bindings/image.lm2#L59583)

  **Call shape [`stm_setup`](../../docs/core_catalog/bindings/image.lm2#L59583):**

  ```lm2
  image\gpu\sokol\stm_setup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_time.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-211)

  Source: [sokol_time.h:128](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b78c514d2e08d6aa).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_since`](../../docs/core_catalog/bindings/image.lm2#L61841)

  **Call shape [`stm_since`](../../docs/core_catalog/bindings/image.lm2#L61841):**

  ```lm2
  image\gpu\sokol\stm_since(input_start_ticks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_time.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-259)

  Source: [sokol_time.h:131](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L131) · [sokol_time.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_aa3bf4e26801c1a4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_us`](../../docs/core_catalog/bindings/image.lm2#L61865)

  **Call shape [`stm_us`](../../docs/core_catalog/bindings/image.lm2#L61865):**

  ```lm2
  image\gpu\sokol\stm_us(input_ticks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_time.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-311)

  Source: [sokol_time.h:136](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L136) · [sokol_time.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L136)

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

- [`image\gpu\sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L56646)

  return true if key's value is "true", "yes", "on" or an existing key has no value

  **Call shape [`sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L56646):**

  ```lm2
  image\gpu\sokol\sargs_boolean(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_args.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-842)

  Source: [sokol_args.h:350](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L350) · [sokol_args.h:351](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fe8abf2eb106b130).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L56664)

  return true if val arg matches the value associated with key

  **Call shape [`sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L56664):**

  ```lm2
  image\gpu\sokol\sargs_equals(input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_args.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-837)

  Source: [sokol_args.h:348](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L348) · [sokol_args.h:349](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_dee5fc551c304078).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L56652)

  test if an argument exists by key name

  **Call shape [`sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L56652):**

  ```lm2
  image\gpu\sokol\sargs_exists(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_args.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-811)

  Source: [sokol_args.h:342](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L342) · [sokol_args.h:343](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_994190245292b1f9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_find`](../../docs/core_catalog/bindings/image.lm2#L56636)

  get index of arg by key name, return -1 if not exists

  **Call shape [`sargs_find`](../../docs/core_catalog/bindings/image.lm2#L56636):**

  ```lm2
  image\gpu\sokol\sargs_find(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_args.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-776)

  Source: [sokol_args.h:352](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L352) · [sokol_args.h:353](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d63dee681f910296).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L59043)

  true between sargs_setup() and sargs_shutdown()

  **Call shape [`sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L59043):**

  ```lm2
  image\gpu\sokol\sargs_isvalid()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_args.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-772)

  Source: [sokol_args.h:340](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L340) · [sokol_args.h:341](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_222b6bf6e6ff7fc2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L57696)

  get key name of argument at index, or empty string

  **Call shape [`sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L57696):**

  ```lm2
  image\gpu\sokol\sargs_key_at(input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_args.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-791)

  Source: [sokol_args.h:356](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L356) · [sokol_args.h:357](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7230a82a34f47566).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L58969)

  get number of parsed arguments

  **Call shape [`sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L58969):**

  ```lm2
  image\gpu\sokol\sargs_num_args()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_args.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-786)

  Source: [sokol_args.h:354](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L354) · [sokol_args.h:355](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e48bd3f1f2923583).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L59634)

  setup sokol-args

  **Call shape [`sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L59634):**

  ```lm2
  image\gpu\sokol\sargs_setup(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_args.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-737)

  Source: [sokol_args.h:336](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L336) · [sokol_args.h:337](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2571d1b93ea694fe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59386)

  shutdown sokol-args

  **Call shape [`sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59386):**

  ```lm2
  image\gpu\sokol\sargs_shutdown()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_args.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-759)

  Source: [sokol_args.h:338](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L338) · [sokol_args.h:339](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L339)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bbb9f8b48e5a2bb7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value`](../../docs/core_catalog/bindings/image.lm2#L56614)

  get value by key name, return empty string if key doesn't exist or an existing key has no value

  **Call shape [`sargs_value`](../../docs/core_catalog/bindings/image.lm2#L56614):**

  ```lm2
  image\gpu\sokol\sargs_value(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_args.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-816)

  Source: [sokol_args.h:344](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L344) · [sokol_args.h:345](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b586ff9c91aedc3c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L57702)

  get value string of argument at index, or empty string

  **Call shape [`sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L57702):**

  ```lm2
  image\gpu\sokol\sargs_value_at(input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_args.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-801)

  Source: [sokol_args.h:358](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L358) · [sokol_args.h:359](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bd98e08bf3880ac4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L56626)

  get value by key name, return provided default if key doesn't exist or has no value

  **Call shape [`sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L56626):**

  ```lm2
  image\gpu\sokol\sargs_value_def(input_key input_def)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_args.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-821)

  Source: [sokol_args.h:346](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L346) · [sokol_args.h:347](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f89beab4a60f10ac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="example-capi_e48bd3f1f2923583"></a>
### Example: `image\gpu\sargs_num_args`

Count the two supplied key/value arguments alpha=1 and beta=2.

```lm2
Examples:
    usage:
        return: int
        run:
            return: image\gpu\sargs_num_args()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_graphics_sokol\Examples\usage\run()
```

Conditions of this example:

- Build and admit SOKOL_ARGS_IMPL, initialize one isolated sargs instance with argc=3 and argv=["lmx-test","alpha=1","beta=2"], then shut it down after the call.
- For this exact count use a native host, or a web fixture with an empty URL query; additional URL arguments change the result.

The check expects the native result: `2`.

[LMX example](../../docs/core_catalog/bindings/graphics_sokol.help.lm2#L43) · [LMX test](../../docs/core_catalog/bindings/graphics_sokol.help.lm2#L55)

Test execution status: `NOT_RUN`.
