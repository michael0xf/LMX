# Drawing and dispatch — 2

Drawing and dispatch — the Sokol library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Application windows, input, graphics and resource loading. |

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

- [`image.gpu\sg_alloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56099)

  **Call shape [`sg_alloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56099):**

  ```lm2
  image.gpu\sokol\sg_alloc_pipeline()
  ```

  **Implementation in header:** [sokol_gfx.h:28943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28943) · [LMX adapter: image.lm2:56094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56094)

  Source: [sokol_gfx.h:6395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6395) · [LMX adapter: image.lm2:56094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56094)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1f290f1c1e6f4239).

  <a id="reading-method-capi_1f290f1c1e6f4239"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57400)

  **Call shape [`sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57400):**

  ```lm2
  image.gpu\sokol\sg_apply_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:29604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29604) · [LMX adapter: image.lm2:57396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57396)

  Source: [sokol_gfx.h:6316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6316) · [LMX adapter: image.lm2:57396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57396)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_087c95bdd70e1fc1).

  <a id="reading-method-capi_087c95bdd70e1fc1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57405)

  **Call shape [`sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57405):**

  ```lm2
  image.gpu\sokol\sg_dealloc_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:29009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29009) · [LMX adapter: image.lm2:57396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57396)

  Source: [sokol_gfx.h:6401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6401) · [LMX adapter: image.lm2:57396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57396)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a1a2599832a1157c).

  <a id="reading-method-capi_a1a2599832a1157c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57410)

  **Call shape [`sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57410):**

  ```lm2
  image.gpu\sokol\sg_destroy_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:29489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29489) · [LMX adapter: image.lm2:57396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57396)

  Source: [sokol_gfx.h:6307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6307) · [LMX adapter: image.lm2:57396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57396)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_626ef9fba6e99613).

  <a id="reading-method-capi_626ef9fba6e99613"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57415)

  **Call shape [`sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57415):**

  ```lm2
  image.gpu\sokol\sg_fail_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:29267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29267) · [LMX adapter: image.lm2:57396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57396)

  Source: [sokol_gfx.h:6419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6419) · [LMX adapter: image.lm2:57396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57396)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2d100f4f909997ac).

  <a id="reading-method-capi_2d100f4f909997ac"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55392)

  **Call shape [`sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55392):**

  ```lm2
  image.gpu\sokol\sg_init_pipeline(input_pip input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29099) · [LMX adapter: image.lm2:55386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55386)

  Source: [sokol_gfx.h:6407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6407) · [LMX adapter: image.lm2:55386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55386)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c0710656402da259).

  <a id="reading-method-capi_c0710656402da259"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56664)

  **Call shape [`sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56664):**

  ```lm2
  image.gpu\sokol\sg_make_pipeline(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29395) · [LMX adapter: image.lm2:56659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56659)

  Source: [sokol_gfx.h:6301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6301) · [LMX adapter: image.lm2:56659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56659)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b63352b3c89bbde6).

  <a id="reading-method-capi_b63352b3c89bbde6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57420)

  **Call shape [`sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57420):**

  ```lm2
  image.gpu\sokol\sg_uninit_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:29187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29187) · [LMX adapter: image.lm2:57396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57396)

  Source: [sokol_gfx.h:6413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6413) · [LMX adapter: image.lm2:57396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57396)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9dec7817e6c0bcc3).

  <a id="reading-method-capi_9dec7817e6c0bcc3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55486)

  **Call shape [`sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55486):**

  ```lm2
  image.gpu\sokol\sgl_context_make_pipeline(input_ctx input_desc)
  ```

  **Implementation in header:** [sokol_gl.h:3806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3806) · [LMX adapter: image.lm2:55479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55479)

  Source: [sokol_gl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-858) · [LMX adapter: image.lm2:55479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55479)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_25fb5c8f94cf28c3).

  <a id="reading-method-capi_25fb5c8f94cf28c3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57757)

  **Call shape [`sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57757):**

  ```lm2
  image.gpu\sokol\sgl_destroy_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gl.h:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3816) · [LMX adapter: image.lm2:57753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57753)

  Source: [sokol_gl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-859) · [LMX adapter: image.lm2:57753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57753) · [sokol_gl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-859) · [LMX adapter: image.lm2:57753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57753)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_38ca8a850fa82d96).

  <a id="reading-method-capi_38ca8a850fa82d96"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56366)

  pipeline stack functions

  **Call shape [`sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56366):**

  ```lm2
  image.gpu\sokol\sgl_load_default_pipeline()
  ```

  **Implementation in header:** [sokol_gl.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3831) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-872) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185) · [sokol_gl.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-873) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_42c7fa91916ee927).

  <a id="reading-method-capi_42c7fa91916ee927"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57762)

  **Call shape [`sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57762):**

  ```lm2
  image.gpu\sokol\sgl_load_pipeline(input_pip)
  ```

  **Implementation in header:** [sokol_gl.h:3821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3821) · [LMX adapter: image.lm2:57753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57753)

  Source: [sokol_gl.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-874) · [LMX adapter: image.lm2:57753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57753) · [sokol_gl.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-874) · [LMX adapter: image.lm2:57753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57753)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bfa25dc48b097ed2).

  <a id="reading-method-capi_bfa25dc48b097ed2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56683)

  create and destroy pipeline objects

  **Call shape [`sgl_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56683):**

  ```lm2
  image.gpu\sokol\sgl_make_pipeline(input_desc)
  ```

  <a id="worked-capi_4e0c25d81ab4eef2"></a>
  **LMX example · `sgl_make_pipeline`**

  Collect the inputs of `sgl_make_pipeline` in one method description.

  ```lm2
  ReadSglMakePipeline:
      const: desc :@image.gpu\sokol\sg_pipeline_desc
      return: image.gpu\sokol\sgl_pipeline
      run:
          return: image.gpu\sokol\sgl_make_pipeline(desc)
  ```

  Calling `run` yields a `sgl_pipeline` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_gl.h:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3796) · [LMX adapter: image.lm2:56677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56677)

  Source: [sokol_gl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-856) · [LMX adapter: image.lm2:56677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56677) · [sokol_gl.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-857) · [LMX adapter: image.lm2:56677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56677)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4e0c25d81ab4eef2).

  <a id="reading-method-capi_4e0c25d81ab4eef2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56397)

  **Call shape [`sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56397):**

  ```lm2
  image.gpu\sokol\sgl_pop_pipeline()
  ```

  **Implementation in header:** [sokol_gl.h:3856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3856) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-876) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8529810bf5c52993).

  <a id="reading-method-capi_8529810bf5c52993"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56407)

  **Call shape [`sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56407):**

  ```lm2
  image.gpu\sokol\sgl_push_pipeline()
  ```

  **Implementation in header:** [sokol_gl.h:3841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3841) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-875) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_008136473ccbe664).

  <a id="reading-method-capi_008136473ccbe664"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-drawing-compute"></a>
### Compute and copying

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `num_groups_x`, `num_groups_y`, `num_groups_z` | Workgroup count along each axis. |
| `buf`, `offset` | Indirect-command buffer and byte offset. Indirect dispatch reads launch dimensions from this buffer. |

- [`image.gpu\sg_dispatch`](../../docs/core_catalog/bindings/image.lm2#L54659)

  **Call shape [`sg_dispatch`](../../docs/core_catalog/bindings/image.lm2#L54659):**

  ```lm2
  image.gpu\sokol\sg_dispatch(input_num_groups_x input_num_groups_y input_num_groups_z)
  ```

  **Implementation in header:** [sokol_gfx.h:29798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29798) · [LMX adapter: image.lm2:54653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54653)

  Source: [sokol_gfx.h:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6322) · [LMX adapter: image.lm2:54653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54653) · [sokol_gfx.h:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6322) · [LMX adapter: image.lm2:54653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54653)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_56f13cf1957ec1e6).

  <a id="reading-method-capi_56f13cf1957ec1e6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L55353)

  **Call shape [`sg_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L55353):**

  ```lm2
  image.gpu\sokol\sg_dispatch_indirect(input_buf input_offset)
  ```

  <a id="worked-capi_a79e48141c6eb60e"></a>
  **LMX example · `sg_dispatch_indirect`**

  Count calls to `sg_dispatch_indirect` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sokol\sg_dispatch_indirect(buf offset)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gfx.h:29817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29817) · [LMX adapter: image.lm2:55347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55347)

  Source: [sokol_gfx.h:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6323) · [LMX adapter: image.lm2:55347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55347) · [sokol_gfx.h:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6323) · [LMX adapter: image.lm2:55347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55347)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a79e48141c6eb60e).

  <a id="reading-method-capi_a79e48141c6eb60e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-drawing-indirect"></a>
### Indirect commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `offset` | Command/data buffer and indirect-command address/byte offset. |

- [`image.gpu\sg_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L55359)

  **Call shape [`sg_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L55359):**

  ```lm2
  image.gpu\sokol\sg_draw_indirect(input_buf input_offset)
  ```

  <a id="worked-capi_9224b9376933d079"></a>
  **LMX example · `sg_draw_indirect`**

  Count calls to `sg_draw_indirect` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sokol\sg_draw_indirect(buf offset)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gfx.h:29772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29772) · [LMX adapter: image.lm2:55347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55347)

  Source: [sokol_gfx.h:6321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6321) · [LMX adapter: image.lm2:55347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55347) · [sokol_gfx.h:6321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6321) · [LMX adapter: image.lm2:55347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55347)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9224b9376933d079).

  <a id="reading-method-capi_9224b9376933d079"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-drawing-geometry"></a>
### Geometry and drawing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `base_element`, `num_elements` | First element and vertex/index count in the current Sokol bindings. The selected pipeline determines the primitive mode. |
| `ctx`, `layer_id` | Render pass/context or command buffer and drawing layer. |
| `base_vertex`, `base_instance`, `num_instances` | Vertex-index offset, first instance and instance count. |
| `s` | Pixel source/destination, format, selected state and clear/preserve masks; s specifies uniform Sokol scaling. |

- [`image.gpu\sg_draw`](../../docs/core_catalog/bindings/image.lm2#L54584)

  **Call shape [`sg_draw`](../../docs/core_catalog/bindings/image.lm2#L54584):**

  ```lm2
  image.gpu\sokol\sg_draw(input_base_element input_num_elements input_num_instances)
  ```

  **Implementation in header:** [sokol_gfx.h:29742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29742) · [LMX adapter: image.lm2:54578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54578)

  Source: [sokol_gfx.h:6319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6319) · [LMX adapter: image.lm2:54578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54578)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_04b22cb3e6c17b60).

  <a id="reading-method-capi_04b22cb3e6c17b60"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L54574)

  **Call shape [`sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L54574):**

  ```lm2
  image.gpu\sokol\sg_draw_ex(input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
  ```

  **Implementation in header:** [sokol_gfx.h:29757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29757) · [LMX adapter: image.lm2:54566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54566)

  Source: [sokol_gfx.h:6320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6320) · [LMX adapter: image.lm2:54566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54566) · [sokol_gfx.h:6320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6320) · [LMX adapter: image.lm2:54566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54566)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_51f83e33ee2361ae).

  <a id="reading-method-capi_51f83e33ee2361ae"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L55692)

  Metal: return __bridge-casted MTLRenderCommandEncoder when inside render pass (otherwise zero)

  **Call shape [`sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L55692):**

  ```lm2
  image.gpu\sokol\sg_mtl_render_command_encoder()
  ```

  **Implementation in header:** [sokol_gfx.h:30672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30672) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_gfx.h:6565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6565) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_gfx.h:6566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6566) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_25f96e04dc0d3def).

  <a id="reading-method-capi_25f96e04dc0d3def"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L56307)

  **Call shape [`sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L56307):**

  ```lm2
  image.gpu\sokol\sgl_begin_line_strip()
  ```

  **Implementation in header:** [sokol_gl.h:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4006) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-909) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fb695e57fb81b6d4).

  <a id="reading-method-capi_fb695e57fb81b6d4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L56312)

  **Call shape [`sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L56312):**

  ```lm2
  image.gpu\sokol\sgl_begin_lines()
  ```

  **Implementation in header:** [sokol_gl.h:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3996) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-908) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_98db00389677cf27).

  <a id="reading-method-capi_98db00389677cf27"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L56318)

  define primitives, each begin/end is one draw command

  **Call shape [`sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L56318):**

  ```lm2
  image.gpu\sokol\sgl_begin_points()
  ```

  **Implementation in header:** [sokol_gl.h:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3986) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-906) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185) · [sokol_gl.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-907) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_204c33df1aeea532).

  <a id="reading-method-capi_204c33df1aeea532"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L56323)

  **Call shape [`sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L56323):**

  ```lm2
  image.gpu\sokol\sgl_begin_quads()
  ```

  **Implementation in header:** [sokol_gl.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4036) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-912) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_14de6b79ade390bd).

  <a id="reading-method-capi_14de6b79ade390bd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L56328)

  **Call shape [`sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L56328):**

  ```lm2
  image.gpu\sokol\sgl_begin_triangle_strip()
  ```

  **Implementation in header:** [sokol_gl.h:4026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4026) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-911) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6a7e834834804c21).

  <a id="reading-method-capi_6a7e834834804c21"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L56333)

  **Call shape [`sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L56333):**

  ```lm2
  image.gpu\sokol\sgl_begin_triangles()
  ```

  **Implementation in header:** [sokol_gl.h:4016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4016) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-910) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4677b5059928f731).

  <a id="reading-method-capi_4677b5059928f731"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L57738)

  **Call shape [`sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L57738):**

  ```lm2
  image.gpu\sokol\sgl_context_draw(input_ctx)
  ```

  **Implementation in header:** [sokol_gl.h:4526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4526) · [LMX adapter: image.lm2:57734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57734)

  Source: [sokol_gl.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-852) · [LMX adapter: image.lm2:57734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57734)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_049504034cdcbdf7).

  <a id="reading-method-capi_049504034cdcbdf7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55474)

  **Call shape [`sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55474):**

  ```lm2
  image.gpu\sokol\sgl_context_draw_layer(input_ctx input_layer_id)
  ```

  **Implementation in header:** [sokol_gl.h:4534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4534) · [LMX adapter: image.lm2:55468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55468)

  Source: [sokol_gl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-854) · [LMX adapter: image.lm2:55468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55468) · [sokol_gl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-854) · [LMX adapter: image.lm2:55468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55468)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6c02092d90a094f4).

  <a id="reading-method-capi_6c02092d90a094f4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L56350)

  draw recorded commands (call inside a sokol-gfx render pass)

  **Call shape [`sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L56350):**

  ```lm2
  image.gpu\sokol\sgl_draw()
  ```

  **Implementation in header:** [sokol_gl.h:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4510) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-850) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185) · [sokol_gl.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-851) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5048fe8a00160d67).

  <a id="reading-method-capi_5048fe8a00160d67"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L54644)

  **Call shape [`sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L54644):**

  ```lm2
  image.gpu\sokol\sgl_draw_layer(input_layer_id)
  ```

  **Implementation in header:** [sokol_gl.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4518) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54629)

  Source: [sokol_gl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-853) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54629) · [sokol_gl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-853) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54629)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1a739532b9e0943e).

  <a id="reading-method-capi_1a739532b9e0943e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_point_size`](../../docs/core_catalog/bindings/image.lm2#L54343)

  **Call shape [`sgl_point_size`](../../docs/core_catalog/bindings/image.lm2#L54343):**

  ```lm2
  image.gpu\sokol\sgl_point_size(input_s)
  ```

  <a id="worked-capi_ef167be65ddc6c34"></a>
  **LMX example · `sgl_point_size`**

  Count calls to `sgl_point_size` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sokol\sgl_point_size(s)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gl.h:4110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4110) · [LMX adapter: image.lm2:54339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54339)

  Source: [sokol_gl.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-904) · [LMX adapter: image.lm2:54339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54339) · [sokol_gl.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-904) · [LMX adapter: image.lm2:54339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54339)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ef167be65ddc6c34).

  <a id="reading-method-capi_ef167be65ddc6c34"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-drawing-state"></a>
### Command settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `listener` | Command buffer and commit-completion listener. |
| `x`, `y`, `w`, `h`, `width`, `height`, `origin_top_left` | Rectangle coordinates/dimensions and coordinate-origin placement. |

- [`image.gpu\sg_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L54980)

  **Call shape [`sg_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L54980):**

  ```lm2
  image.gpu\sokol\sg_apply_scissor_rect(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gfx.h:29585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29585) · [LMX adapter: image.lm2:54971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54971)

  Source: [sokol_gfx.h:6314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6314) · [LMX adapter: image.lm2:54971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54971)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_86db32f9d39f32da).

  <a id="reading-method-capi_86db32f9d39f32da"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54790)

  **Call shape [`sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54790):**

  ```lm2
  image.gpu\sokol\sg_apply_scissor_rectf(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gfx.h:29600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29600) · [LMX adapter: image.lm2:54781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54781)

  Source: [sokol_gfx.h:6315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6315) · [LMX adapter: image.lm2:54781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54781)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a2b04e4f0e06e0de).

  <a id="reading-method-capi_a2b04e4f0e06e0de"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_remove_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L57182)

  **Call shape [`sg_remove_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L57182):**

  ```lm2
  image.gpu\sokol\sg_remove_commit_listener(input_listener)
  ```

  <a id="worked-capi_31aaf36b0a60203d"></a>
  **LMX example · `sg_remove_commit_listener`**

  Record the answer from `sg_remove_commit_listener` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sokol\sg_remove_commit_listener(listener)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [sokol_gfx.h:30124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30124) · [LMX adapter: image.lm2:57172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57172)

  Source: [sokol_gfx.h:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6294) · [LMX adapter: image.lm2:57172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57172) · [sokol_gfx.h:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6294) · [LMX adapter: image.lm2:57172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57172)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_31aaf36b0a60203d).

  <a id="reading-method-capi_31aaf36b0a60203d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L54958)

  **Call shape [`sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L54958):**

  ```lm2
  image.gpu\sokol\sgl_scissor_rect(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gl.h:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3924) · [LMX adapter: image.lm2:54949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54949)

  Source: [sokol_gl.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-865) · [LMX adapter: image.lm2:54949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54949)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b35f951c7a46b327).

  <a id="reading-method-capi_b35f951c7a46b327"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54768)

  **Call shape [`sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54768):**

  ```lm2
  image.gpu\sokol\sgl_scissor_rectf(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gl.h:3943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3943) · [LMX adapter: image.lm2:54759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54759)

  Source: [sokol_gl.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-866) · [LMX adapter: image.lm2:54759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54759)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_46622a81d022613b).

  <a id="reading-method-capi_46622a81d022613b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
