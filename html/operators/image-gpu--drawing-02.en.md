# Drawing and dispatch — 2

Drawing and dispatch — the Sokol library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54962) | Application windows, input, graphics and resource loading. |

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

- [`image\gpu\sg_alloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57025)

  **Call shape [`sg_alloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57025):**

  ```lm2
  image\gpu\sokol\sg_alloc_pipeline()
  ```

  **Implementation in header:** [sokol_gfx.h:28943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28943) · [LMX adapter: image.lm2:57020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57020)

  Source: [sokol_gfx.h:6395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6395) · [LMX adapter: image.lm2:57020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57020)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1f290f1c1e6f4239).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6395 (sokol: sg_alloc_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6395) · [LMX adapter: image.lm2:57020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57020)

- [`image\gpu\sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59166)

  **Call shape [`sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59166):**

  ```lm2
  image\gpu\sokol\sg_apply_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:29604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29604) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

  Source: [sokol_gfx.h:6316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6316) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_087c95bdd70e1fc1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6316 (sokol: sg_apply_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6316) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

- [`image\gpu\sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59171)

  **Call shape [`sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59171):**

  ```lm2
  image\gpu\sokol\sg_dealloc_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:29009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29009) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

  Source: [sokol_gfx.h:6401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6401) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a1a2599832a1157c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6401 (sokol: sg_dealloc_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6401) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

- [`image\gpu\sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59176)

  **Call shape [`sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59176):**

  ```lm2
  image\gpu\sokol\sg_destroy_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:29489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29489) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

  Source: [sokol_gfx.h:6307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6307) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_626ef9fba6e99613).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6307 (sokol: sg_destroy_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6307) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

- [`image\gpu\sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59181)

  **Call shape [`sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59181):**

  ```lm2
  image\gpu\sokol\sg_fail_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:29267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29267) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

  Source: [sokol_gfx.h:6419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6419) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2d100f4f909997ac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6419 (sokol: sg_fail_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6419) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

- [`image\gpu\sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56318)

  **Call shape [`sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56318):**

  ```lm2
  image\gpu\sokol\sg_init_pipeline(input_pip input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29099) · [LMX adapter: image.lm2:56312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56312)

  Source: [sokol_gfx.h:6407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6407) · [LMX adapter: image.lm2:56312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56312)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c0710656402da259).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6407 (sokol: sg_init_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6407) · [LMX adapter: image.lm2:56312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56312)

- [`image\gpu\sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57590)

  **Call shape [`sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57590):**

  ```lm2
  image\gpu\sokol\sg_make_pipeline(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29395) · [LMX adapter: image.lm2:57585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57585)

  Source: [sokol_gfx.h:6301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6301) · [LMX adapter: image.lm2:57585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57585)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b63352b3c89bbde6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6301 (sokol: sg_make_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6301) · [LMX adapter: image.lm2:57585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57585)

- [`image\gpu\sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59186)

  **Call shape [`sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59186):**

  ```lm2
  image\gpu\sokol\sg_uninit_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:29187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29187) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

  Source: [sokol_gfx.h:6413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6413) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9dec7817e6c0bcc3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6413 (sokol: sg_uninit_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6413) · [LMX adapter: image.lm2:59162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

- [`image\gpu\sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56412)

  **Call shape [`sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56412):**

  ```lm2
  image\gpu\sokol\sgl_context_make_pipeline(input_ctx input_desc)
  ```

  **Implementation in header:** [sokol_gl.h:3806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3806) · [LMX adapter: image.lm2:56405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56405)

  Source: [sokol_gl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-858) · [LMX adapter: image.lm2:56405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56405)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_25fb5c8f94cf28c3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:858 (sokol: sgl_context_make_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-858) · [LMX adapter: image.lm2:56405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56405)

- [`image\gpu\sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59931)

  **Call shape [`sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59931):**

  ```lm2
  image\gpu\sokol\sgl_destroy_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gl.h:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3816) · [LMX adapter: image.lm2:59927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)

  Source: [sokol_gl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-859) · [LMX adapter: image.lm2:59927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927) · [sokol_gl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-859) · [LMX adapter: image.lm2:59927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_38ca8a850fa82d96).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:859 (sokol: sgl_destroy_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-859) · [LMX adapter: image.lm2:59927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)

- [`image\gpu\sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57292)

  pipeline stack functions

  **Call shape [`sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57292):**

  ```lm2
  image\gpu\sokol\sgl_load_default_pipeline()
  ```

  **Implementation in header:** [sokol_gl.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3831) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  Source: [sokol_gl.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-872) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_gl.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-873) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_42c7fa91916ee927).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:873 (sokol: sgl_load_default_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-873) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

- [`image\gpu\sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59936)

  **Call shape [`sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L59936):**

  ```lm2
  image\gpu\sokol\sgl_load_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gl.h:3821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3821) · [LMX adapter: image.lm2:59927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)

  Source: [sokol_gl.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-874) · [LMX adapter: image.lm2:59927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927) · [sokol_gl.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-874) · [LMX adapter: image.lm2:59927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bfa25dc48b097ed2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:874 (sokol: sgl_load_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-874) · [LMX adapter: image.lm2:59927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)

- [`image\gpu\sgl_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57609)

  create and destroy pipeline objects

  **Call shape [`sgl_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57609):**

  ```lm2
  image\gpu\sokol\sgl_make_pipeline(input_desc)
  ```

  <a id="worked-capi_4e0c25d81ab4eef2"></a>
  **LMX example · `sgl_make_pipeline`**

  Collect the inputs of `sgl_make_pipeline` in one method description.

  ```lm2
  ReadSglMakePipeline:
      const: @image\gpu\sokol\sg_pipeline_desc: desc
      return: image\gpu\sokol\sgl_pipeline
      run:
          return: image\gpu\sokol\sgl_make_pipeline(desc)
  ```

  Calling `run` yields a `sgl_pipeline` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_gl.h:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3796) · [LMX adapter: image.lm2:57603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57603)

  Source: [sokol_gl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-856) · [LMX adapter: image.lm2:57603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57603) · [sokol_gl.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-857) · [LMX adapter: image.lm2:57603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57603)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4e0c25d81ab4eef2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:857 (sokol: sgl_make_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-857) · [LMX adapter: image.lm2:57603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57603)

- [`image\gpu\sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57323)

  **Call shape [`sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57323):**

  ```lm2
  image\gpu\sokol\sgl_pop_pipeline()
  ```

  **Implementation in header:** [sokol_gl.h:3856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3856) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  Source: [sokol_gl.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-876) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8529810bf5c52993).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:876 (sokol: sgl_pop_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-876) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

- [`image\gpu\sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57333)

  **Call shape [`sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57333):**

  ```lm2
  image\gpu\sokol\sgl_push_pipeline()
  ```

  **Implementation in header:** [sokol_gl.h:3841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3841) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  Source: [sokol_gl.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-875) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_008136473ccbe664).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:875 (sokol: sgl_push_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-875) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

<a id="family-drawing-compute"></a>
### Compute and copying

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `num_groups_x`, `num_groups_y`, `num_groups_z` | Workgroup count along each axis. |
| `buf`, `offset` | Indirect-command buffer and byte offset. Indirect dispatch reads launch dimensions from this buffer. |

- [`image\gpu\sg_dispatch`](../../docs/core_catalog/bindings/image.lm2#L55585)

  **Call shape [`sg_dispatch`](../../docs/core_catalog/bindings/image.lm2#L55585):**

  ```lm2
  image\gpu\sokol\sg_dispatch(input_num_groups_x input_num_groups_y input_num_groups_z)
  ```

  **Implementation in header:** [sokol_gfx.h:29798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29798) · [LMX adapter: image.lm2:55579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55579)

  Source: [sokol_gfx.h:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6322) · [LMX adapter: image.lm2:55579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55579) · [sokol_gfx.h:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6322) · [LMX adapter: image.lm2:55579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55579)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_56f13cf1957ec1e6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6322 (sokol: sg_dispatch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6322) · [LMX adapter: image.lm2:55579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55579)

- [`image\gpu\sg_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L56279)

  **Call shape [`sg_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L56279):**

  ```lm2
  image\gpu\sokol\sg_dispatch_indirect(input_buf input_offset)
  ```

  <a id="worked-capi_a79e48141c6eb60e"></a>
  **LMX example · `sg_dispatch_indirect`**

  Count calls to `sg_dispatch_indirect` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sokol\sg_dispatch_indirect(buf offset)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gfx.h:29817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29817) · [LMX adapter: image.lm2:56273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)

  Source: [sokol_gfx.h:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6323) · [LMX adapter: image.lm2:56273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273) · [sokol_gfx.h:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6323) · [LMX adapter: image.lm2:56273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a79e48141c6eb60e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6323 (sokol: sg_dispatch_indirect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6323) · [LMX adapter: image.lm2:56273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)

<a id="family-drawing-indirect"></a>
### Indirect commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `offset` | Command/data buffer and indirect-command address/byte offset. |

- [`image\gpu\sg_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L56285)

  **Call shape [`sg_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L56285):**

  ```lm2
  image\gpu\sokol\sg_draw_indirect(input_buf input_offset)
  ```

  <a id="worked-capi_9224b9376933d079"></a>
  **LMX example · `sg_draw_indirect`**

  Count calls to `sg_draw_indirect` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sokol\sg_draw_indirect(buf offset)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gfx.h:29772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29772) · [LMX adapter: image.lm2:56273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)

  Source: [sokol_gfx.h:6321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6321) · [LMX adapter: image.lm2:56273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273) · [sokol_gfx.h:6321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6321) · [LMX adapter: image.lm2:56273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9224b9376933d079).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6321 (sokol: sg_draw_indirect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6321) · [LMX adapter: image.lm2:56273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)

<a id="family-drawing-geometry"></a>
### Geometry and drawing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `base_element`, `num_elements` | First element and vertex/index count in the current Sokol bindings. The selected pipeline determines the primitive mode. |
| `ctx`, `layer_id` | Render pass/context or command buffer and drawing layer. |
| `base_vertex`, `base_instance`, `num_instances` | Vertex-index offset, first instance and instance count. |
| `s` | Pixel source/destination, format, selected state and clear/preserve masks; s specifies uniform Sokol scaling. |

- [`image\gpu\sg_draw`](../../docs/core_catalog/bindings/image.lm2#L55510)

  **Call shape [`sg_draw`](../../docs/core_catalog/bindings/image.lm2#L55510):**

  ```lm2
  image\gpu\sokol\sg_draw(input_base_element input_num_elements input_num_instances)
  ```

  **Implementation in header:** [sokol_gfx.h:29742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29742) · [LMX adapter: image.lm2:55504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55504)

  Source: [sokol_gfx.h:6319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6319) · [LMX adapter: image.lm2:55504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55504)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_04b22cb3e6c17b60).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6319 (sokol: sg_draw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6319) · [LMX adapter: image.lm2:55504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55504)

- [`image\gpu\sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L55500)

  **Call shape [`sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L55500):**

  ```lm2
  image\gpu\sokol\sg_draw_ex(input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
  ```

  **Implementation in header:** [sokol_gfx.h:29757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29757) · [LMX adapter: image.lm2:55492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55492)

  Source: [sokol_gfx.h:6320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6320) · [LMX adapter: image.lm2:55492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55492) · [sokol_gfx.h:6320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6320) · [LMX adapter: image.lm2:55492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55492)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_51f83e33ee2361ae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6320 (sokol: sg_draw_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6320) · [LMX adapter: image.lm2:55492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55492)

- [`image\gpu\sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L56618)

  Metal: return __bridge-casted MTLRenderCommandEncoder when inside render pass (otherwise zero)

  **Call shape [`sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L56618):**

  ```lm2
  image\gpu\sokol\sg_mtl_render_command_encoder()
  ```

  **Implementation in header:** [sokol_gfx.h:30672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30672) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  Source: [sokol_gfx.h:6565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6565) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6566) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_25f96e04dc0d3def).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6566 (sokol: sg_mtl_render_command_encoder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6566) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

- [`image\gpu\sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L57233)

  **Call shape [`sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L57233):**

  ```lm2
  image\gpu\sokol\sgl_begin_line_strip()
  ```

  **Implementation in header:** [sokol_gl.h:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4006) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  Source: [sokol_gl.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-909) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fb695e57fb81b6d4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:909 (sokol: sgl_begin_line_strip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-909) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

- [`image\gpu\sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L57238)

  **Call shape [`sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L57238):**

  ```lm2
  image\gpu\sokol\sgl_begin_lines()
  ```

  **Implementation in header:** [sokol_gl.h:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3996) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  Source: [sokol_gl.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-908) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_98db00389677cf27).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:908 (sokol: sgl_begin_lines)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-908) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

- [`image\gpu\sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L57244)

  define primitives, each begin/end is one draw command

  **Call shape [`sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L57244):**

  ```lm2
  image\gpu\sokol\sgl_begin_points()
  ```

  **Implementation in header:** [sokol_gl.h:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3986) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  Source: [sokol_gl.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-906) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_gl.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-907) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_204c33df1aeea532).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:907 (sokol: sgl_begin_points)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-907) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

- [`image\gpu\sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L57249)

  **Call shape [`sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L57249):**

  ```lm2
  image\gpu\sokol\sgl_begin_quads()
  ```

  **Implementation in header:** [sokol_gl.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4036) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  Source: [sokol_gl.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-912) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_14de6b79ade390bd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:912 (sokol: sgl_begin_quads)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-912) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

- [`image\gpu\sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L57254)

  **Call shape [`sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L57254):**

  ```lm2
  image\gpu\sokol\sgl_begin_triangle_strip()
  ```

  **Implementation in header:** [sokol_gl.h:4026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4026) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  Source: [sokol_gl.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-911) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6a7e834834804c21).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:911 (sokol: sgl_begin_triangle_strip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-911) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

- [`image\gpu\sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L57259)

  **Call shape [`sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L57259):**

  ```lm2
  image\gpu\sokol\sgl_begin_triangles()
  ```

  **Implementation in header:** [sokol_gl.h:4016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4016) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  Source: [sokol_gl.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-910) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4677b5059928f731).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:910 (sokol: sgl_begin_triangles)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-910) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

- [`image\gpu\sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L59864)

  **Call shape [`sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L59864):**

  ```lm2
  image\gpu\sokol\sgl_context_draw(input_ctx)
  ```

  **Implementation in header:** [sokol_gl.h:4526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4526) · [LMX adapter: image.lm2:59860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)

  Source: [sokol_gl.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-852) · [LMX adapter: image.lm2:59860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_049504034cdcbdf7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:852 (sokol: sgl_context_draw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-852) · [LMX adapter: image.lm2:59860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)

- [`image\gpu\sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L56400)

  **Call shape [`sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L56400):**

  ```lm2
  image\gpu\sokol\sgl_context_draw_layer(input_ctx input_layer_id)
  ```

  **Implementation in header:** [sokol_gl.h:4534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4534) · [LMX adapter: image.lm2:56394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56394)

  Source: [sokol_gl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-854) · [LMX adapter: image.lm2:56394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56394) · [sokol_gl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-854) · [LMX adapter: image.lm2:56394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56394)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6c02092d90a094f4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:854 (sokol: sgl_context_draw_layer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-854) · [LMX adapter: image.lm2:56394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56394)

- [`image\gpu\sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L57276)

  draw recorded commands (call inside a sokol-gfx render pass)

  **Call shape [`sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L57276):**

  ```lm2
  image\gpu\sokol\sgl_draw()
  ```

  **Implementation in header:** [sokol_gl.h:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4510) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  Source: [sokol_gl.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-850) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_gl.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-851) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5048fe8a00160d67).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:851 (sokol: sgl_draw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-851) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

- [`image\gpu\sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55570)

  **Call shape [`sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55570):**

  ```lm2
  image\gpu\sokol\sgl_draw_layer(input_layer_id)
  ```

  **Implementation in header:** [sokol_gl.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4518) · [LMX adapter: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)

  Source: [sokol_gl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-853) · [LMX adapter: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555) · [sokol_gl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-853) · [LMX adapter: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1a739532b9e0943e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:853 (sokol: sgl_draw_layer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-853) · [LMX adapter: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)

- [`image\gpu\sgl_point_size`](../../docs/core_catalog/bindings/image.lm2#L55269)

  **Call shape [`sgl_point_size`](../../docs/core_catalog/bindings/image.lm2#L55269):**

  ```lm2
  image\gpu\sokol\sgl_point_size(input_s)
  ```

  <a id="worked-capi_ef167be65ddc6c34"></a>
  **LMX example · `sgl_point_size`**

  Count calls to `sgl_point_size` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sokol\sgl_point_size(s)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gl.h:4110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4110) · [LMX adapter: image.lm2:55265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55265)

  Source: [sokol_gl.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-904) · [LMX adapter: image.lm2:55265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55265) · [sokol_gl.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-904) · [LMX adapter: image.lm2:55265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55265)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ef167be65ddc6c34).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:904 (sokol: sgl_point_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-904) · [LMX adapter: image.lm2:55265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55265)

<a id="family-drawing-state"></a>
### Command settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `listener` | Command buffer and commit-completion listener. |
| `x`, `y`, `w`, `h`, `width`, `height`, `origin_top_left` | Rectangle coordinates/dimensions and coordinate-origin placement. |

- [`image\gpu\sg_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L55906)

  **Call shape [`sg_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L55906):**

  ```lm2
  image\gpu\sokol\sg_apply_scissor_rect(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gfx.h:29585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29585) · [LMX adapter: image.lm2:55897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55897)

  Source: [sokol_gfx.h:6314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6314) · [LMX adapter: image.lm2:55897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55897)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_86db32f9d39f32da).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6314 (sokol: sg_apply_scissor_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6314) · [LMX adapter: image.lm2:55897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55897)

- [`image\gpu\sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L55716)

  **Call shape [`sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L55716):**

  ```lm2
  image\gpu\sokol\sg_apply_scissor_rectf(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gfx.h:29600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29600) · [LMX adapter: image.lm2:55707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55707)

  Source: [sokol_gfx.h:6315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6315) · [LMX adapter: image.lm2:55707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55707)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a2b04e4f0e06e0de).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6315 (sokol: sg_apply_scissor_rectf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6315) · [LMX adapter: image.lm2:55707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55707)

- [`image\gpu\sg_remove_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L58576)

  **Call shape [`sg_remove_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L58576):**

  ```lm2
  image\gpu\sokol\sg_remove_commit_listener(input_listener)
  ```

  <a id="worked-capi_31aaf36b0a60203d"></a>
  **LMX example · `sg_remove_commit_listener`**

  Record the answer from `sg_remove_commit_listener` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sokol\sg_remove_commit_listener(listener)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [sokol_gfx.h:30124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30124) · [LMX adapter: image.lm2:58566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566)

  Source: [sokol_gfx.h:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6294) · [LMX adapter: image.lm2:58566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566) · [sokol_gfx.h:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6294) · [LMX adapter: image.lm2:58566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_31aaf36b0a60203d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6294 (sokol: sg_remove_commit_listener)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6294) · [LMX adapter: image.lm2:58566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566)

- [`image\gpu\sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L55884)

  **Call shape [`sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L55884):**

  ```lm2
  image\gpu\sokol\sgl_scissor_rect(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gl.h:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3924) · [LMX adapter: image.lm2:55875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55875)

  Source: [sokol_gl.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-865) · [LMX adapter: image.lm2:55875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55875)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b35f951c7a46b327).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:865 (sokol: sgl_scissor_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-865) · [LMX adapter: image.lm2:55875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55875)

- [`image\gpu\sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L55694)

  **Call shape [`sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L55694):**

  ```lm2
  image\gpu\sokol\sgl_scissor_rectf(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gl.h:3943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3943) · [LMX adapter: image.lm2:55685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55685)

  Source: [sokol_gl.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-866) · [LMX adapter: image.lm2:55685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55685)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_46622a81d022613b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:866 (sokol: sgl_scissor_rectf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-866) · [LMX adapter: image.lm2:55685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55685)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
