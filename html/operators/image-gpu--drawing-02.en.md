# Drawing and dispatch — 2

Drawing and dispatch — the Sokol library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56595) | Application windows, input, graphics and resource loading. |

<a id="purpose-drawing"></a>
## Drawing and dispatch

A draw command uses prepared vertices, programs, resources and state. Indexed forms read vertex order from a separate buffer; indirect forms read command parameters from memory. Dispatch launches compute workgroups.

<a id="family-drawing-pipeline"></a>
### Pipeline preparation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pip` | Graphics or compute pipeline. |
| `desc` | Pipeline creation description and state. |
| `ctx` | Context/command buffer or pass in which the pipeline becomes current. |

- [`image\gpu\sg_alloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59265)

  **Call shape [`sg_alloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59265):**

  ```lm2
  image\gpu\sokol\sg_alloc_pipeline()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gfx.h:28943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28943)

  Source: [sokol_gfx.h:6395](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6395)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1f290f1c1e6f4239).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_alloc_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6395)

- [`image\gpu\sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61076)

  **Call shape [`sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61076):**

  ```lm2
  image\gpu\sokol\sg_apply_pipeline(input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29604)

  Source: [sokol_gfx.h:6316](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6316)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_087c95bdd70e1fc1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_apply_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6316)

- [`image\gpu\sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61081)

  **Call shape [`sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61081):**

  ```lm2
  image\gpu\sokol\sg_dealloc_pipeline(input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29009)

  Source: [sokol_gfx.h:6401](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6401)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a1a2599832a1157c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dealloc_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6401)

- [`image\gpu\sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61086)

  **Call shape [`sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61086):**

  ```lm2
  image\gpu\sokol\sg_destroy_pipeline(input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29489)

  Source: [sokol_gfx.h:6307](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6307)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_626ef9fba6e99613).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_destroy_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6307)

- [`image\gpu\sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61091)

  **Call shape [`sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61091):**

  ```lm2
  image\gpu\sokol\sg_fail_pipeline(input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29267)

  Source: [sokol_gfx.h:6419](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6419)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2d100f4f909997ac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_fail_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6419)

- [`image\gpu\sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L58553)

  **Call shape [`sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L58553):**

  ```lm2
  image\gpu\sokol\sg_init_pipeline(input_pip input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29099)

  Source: [sokol_gfx.h:6407](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6407)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c0710656402da259).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_init_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6407)

- [`image\gpu\sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59824)

  **Call shape [`sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59824):**

  ```lm2
  image\gpu\sokol\sg_make_pipeline(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29395)

  Source: [sokol_gfx.h:6301](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6301)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b63352b3c89bbde6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_make_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6301)

- [`image\gpu\sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61096)

  **Call shape [`sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61096):**

  ```lm2
  image\gpu\sokol\sg_uninit_pipeline(input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29187)

  Source: [sokol_gfx.h:6413](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6413)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9dec7817e6c0bcc3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_uninit_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6413)

- [`image\gpu\sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L58650)

  **Call shape [`sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L58650):**

  ```lm2
  image\gpu\sokol\sgl_context_make_pipeline(input_ctx input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gl.h:3806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3806)

  Source: [sokol_gl.h:858](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L858)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_25fb5c8f94cf28c3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_context_make_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L858)

- [`image\gpu\sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61723)

  **Call shape [`sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61723):**

  ```lm2
  image\gpu\sokol\sgl_destroy_pipeline(input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gl.h:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3816)

  Source: [sokol_gl.h:859](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L859) · [sokol_gl.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L859)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_38ca8a850fa82d96).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_destroy_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L859)

- [`image\gpu\sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59532)

  pipeline stack functions

  **Call shape [`sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59532):**

  ```lm2
  image\gpu\sokol\sgl_load_default_pipeline()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3831)

  Source: [sokol_gl.h:872](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L872) · [sokol_gl.h:873](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L873)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_42c7fa91916ee927).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_load_default_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L873)

- [`image\gpu\sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61728)

  **Call shape [`sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L61728):**

  ```lm2
  image\gpu\sokol\sgl_load_pipeline(input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gl.h:3821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3821)

  Source: [sokol_gl.h:874](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L874) · [sokol_gl.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L874)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bfa25dc48b097ed2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_load_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L874)

- [`image\gpu\sgl_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59843)

  create and destroy pipeline objects

  **Call shape [`sgl_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59843):**

  ```lm2
  image\gpu\sokol\sgl_make_pipeline(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gl.h:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3796)

  Source: [sokol_gl.h:856](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L856) · [sokol_gl.h:857](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L857)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4e0c25d81ab4eef2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_make_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L857)

- [`image\gpu\sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59563)

  **Call shape [`sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59563):**

  ```lm2
  image\gpu\sokol\sgl_pop_pipeline()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:3856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3856)

  Source: [sokol_gl.h:876](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L876)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8529810bf5c52993).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_pop_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L876)

- [`image\gpu\sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59573)

  **Call shape [`sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59573):**

  ```lm2
  image\gpu\sokol\sgl_push_pipeline()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:3841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3841)

  Source: [sokol_gl.h:875](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L875)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_008136473ccbe664).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_push_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L875)

<a id="family-drawing-compute"></a>
### Compute and copying

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `num_groups_x`, `num_groups_y`, `num_groups_z` | Workgroup count along each axis. |
| `buf`, `offset` | Indirect-command buffer and byte offset. Indirect dispatch reads launch dimensions from this buffer. |

- [`image\gpu\sg_dispatch`](../../docs/core_catalog/bindings/image.lm2#L57748)

  **Call shape [`sg_dispatch`](../../docs/core_catalog/bindings/image.lm2#L57748):**

  ```lm2
  image\gpu\sokol\sg_dispatch(input_num_groups_x input_num_groups_y input_num_groups_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29798)

  Source: [sokol_gfx.h:6322](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6322) · [sokol_gfx.h:6322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6322)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_56f13cf1957ec1e6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dispatch](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6322)

- [`image\gpu\sg_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L58514)

  **Call shape [`sg_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L58514):**

  ```lm2
  image\gpu\sokol\sg_dispatch_indirect(input_buf input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29817)

  Source: [sokol_gfx.h:6323](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6323) · [sokol_gfx.h:6323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6323)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a79e48141c6eb60e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dispatch_indirect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6323)

<a id="family-drawing-indirect"></a>
### Indirect commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `offset` | Command/data buffer and indirect-command address/byte offset. |

- [`image\gpu\sg_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L58520)

  **Call shape [`sg_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L58520):**

  ```lm2
  image\gpu\sokol\sg_draw_indirect(input_buf input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29772)

  Source: [sokol_gfx.h:6321](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6321) · [sokol_gfx.h:6321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6321)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9224b9376933d079).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_draw_indirect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6321)

<a id="family-drawing-geometry"></a>
### Geometry and drawing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `base_element`, `num_elements` | First element and vertex/index count in the current Sokol bindings. The selected pipeline determines the primitive mode. |
| `ctx`, `layer_id` | Render pass/context or command buffer and drawing layer. |
| `base_vertex`, `base_instance`, `num_instances` | Vertex-index offset, first instance and instance count. |
| `s` | Pixel source/destination, format, selected state and clear/preserve masks; s specifies uniform Sokol scaling. |

- [`image\gpu\sg_draw`](../../docs/core_catalog/bindings/image.lm2#L57671)

  **Call shape [`sg_draw`](../../docs/core_catalog/bindings/image.lm2#L57671):**

  ```lm2
  image\gpu\sokol\sg_draw(input_base_element input_num_elements input_num_instances)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29742)

  Source: [sokol_gfx.h:6319](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6319)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_04b22cb3e6c17b60).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_draw](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6319)

- [`image\gpu\sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L57659)

  **Call shape [`sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L57659):**

  ```lm2
  image\gpu\sokol\sg_draw_ex(input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29757)

  Source: [sokol_gfx.h:6320](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6320) · [sokol_gfx.h:6320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6320)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_51f83e33ee2361ae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_draw_ex](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6320)

- [`image\gpu\sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L58858)

  Metal: return __bridge-casted MTLRenderCommandEncoder when inside render pass (otherwise zero)

  **Call shape [`sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L58858):**

  ```lm2
  image\gpu\sokol\sg_mtl_render_command_encoder()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gfx.h:30672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30672)

  Source: [sokol_gfx.h:6565](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6565) · [sokol_gfx.h:6566](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6566)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_25f96e04dc0d3def).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_mtl_render_command_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6566)

- [`image\gpu\sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L59473)

  **Call shape [`sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L59473):**

  ```lm2
  image\gpu\sokol\sgl_begin_line_strip()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4006)

  Source: [sokol_gl.h:909](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L909)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fb695e57fb81b6d4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_line_strip](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L909)

- [`image\gpu\sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L59478)

  **Call shape [`sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L59478):**

  ```lm2
  image\gpu\sokol\sgl_begin_lines()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3996)

  Source: [sokol_gl.h:908](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L908)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_98db00389677cf27).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_lines](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L908)

- [`image\gpu\sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L59484)

  define primitives, each begin/end is one draw command

  **Call shape [`sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L59484):**

  ```lm2
  image\gpu\sokol\sgl_begin_points()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3986)

  Source: [sokol_gl.h:906](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L906) · [sokol_gl.h:907](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L907)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_204c33df1aeea532).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_points](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L907)

- [`image\gpu\sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L59489)

  **Call shape [`sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L59489):**

  ```lm2
  image\gpu\sokol\sgl_begin_quads()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4036)

  Source: [sokol_gl.h:912](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L912)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_14de6b79ade390bd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_quads](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L912)

- [`image\gpu\sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L59494)

  **Call shape [`sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L59494):**

  ```lm2
  image\gpu\sokol\sgl_begin_triangle_strip()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:4026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4026)

  Source: [sokol_gl.h:911](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L911)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6a7e834834804c21).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_triangle_strip](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L911)

- [`image\gpu\sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L59499)

  **Call shape [`sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L59499):**

  ```lm2
  image\gpu\sokol\sgl_begin_triangles()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:4016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4016)

  Source: [sokol_gl.h:910](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L910)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4677b5059928f731).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_triangles](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L910)

- [`image\gpu\sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L61684)

  **Call shape [`sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L61684):**

  ```lm2
  image\gpu\sokol\sgl_context_draw(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gl.h:4526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4526)

  Source: [sokol_gl.h:852](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L852)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_049504034cdcbdf7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_context_draw](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L852)

- [`image\gpu\sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L58638)

  **Call shape [`sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L58638):**

  ```lm2
  image\gpu\sokol\sgl_context_draw_layer(input_ctx input_layer_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gl.h:4534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4534)

  Source: [sokol_gl.h:854](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L854) · [sokol_gl.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L854)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6c02092d90a094f4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_context_draw_layer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L854)

- [`image\gpu\sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L59516)

  draw recorded commands (call inside a sokol-gfx render pass)

  **Call shape [`sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L59516):**

  ```lm2
  image\gpu\sokol\sgl_draw()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4510)

  Source: [sokol_gl.h:850](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L850) · [sokol_gl.h:851](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5048fe8a00160d67).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_draw](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L851)

- [`image\gpu\sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L57731)

  **Call shape [`sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L57731):**

  ```lm2
  image\gpu\sokol\sgl_draw_layer(input_layer_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gl.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4518)

  Source: [sokol_gl.h:853](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L853) · [sokol_gl.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L853)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1a739532b9e0943e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_draw_layer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L853)

- [`image\gpu\sgl_point_size`](../../docs/core_catalog/bindings/image.lm2#L57364)

  **Call shape [`sgl_point_size`](../../docs/core_catalog/bindings/image.lm2#L57364):**

  ```lm2
  image\gpu\sokol\sgl_point_size(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gl.h:4110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4110)

  Source: [sokol_gl.h:904](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L904) · [sokol_gl.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L904)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ef167be65ddc6c34).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_point_size](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L904)

<a id="family-drawing-state"></a>
### Command settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `listener` | Command buffer and commit-completion listener. |
| `x`, `y`, `w`, `h`, `width`, `height`, `origin_top_left` | Rectangle coordinates/dimensions and coordinate-origin placement. |

- [`image\gpu\sg_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L58132)

  **Call shape [`sg_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L58132):**

  ```lm2
  image\gpu\sokol\sg_apply_scissor_rect(input_x input_y input_width input_height input_origin_top_left)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29585)

  Source: [sokol_gfx.h:6314](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6314)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_86db32f9d39f32da).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_apply_scissor_rect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6314)

- [`image\gpu\sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L57903)

  **Call shape [`sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L57903):**

  ```lm2
  image\gpu\sokol\sg_apply_scissor_rectf(input_x input_y input_width input_height input_origin_top_left)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29600)

  Source: [sokol_gfx.h:6315](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6315)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a2b04e4f0e06e0de).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_apply_scissor_rectf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6315)

- [`image\gpu\sg_remove_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L60588)

  **Call shape [`sg_remove_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L60588):**

  ```lm2
  image\gpu\sokol\sg_remove_commit_listener(input_listener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:30124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30124)

  Source: [sokol_gfx.h:6294](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6294) · [sokol_gfx.h:6294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6294)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_31aaf36b0a60203d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_remove_commit_listener](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6294)

- [`image\gpu\sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L58107)

  **Call shape [`sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L58107):**

  ```lm2
  image\gpu\sokol\sgl_scissor_rect(input_x input_y input_w input_h input_origin_top_left)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gl.h:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3924)

  Source: [sokol_gl.h:865](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L865)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b35f951c7a46b327).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_scissor_rect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L865)

- [`image\gpu\sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L57878)

  **Call shape [`sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L57878):**

  ```lm2
  image\gpu\sokol\sgl_scissor_rectf(input_x input_y input_w input_h input_origin_top_left)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gl.h:3943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3943)

  Source: [sokol_gl.h:866](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L866)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_46622a81d022613b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_scissor_rectf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L866)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
