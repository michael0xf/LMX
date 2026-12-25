# Vertices and attributes — 1

Vertices and attributes — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-vertices"></a>
## Vertices and attributes

Attributes connect vertex data to shader inputs. An array specifies component count, type, stride and offset; an index buffer lets multiple primitives reuse the same vertex.

A triangle uses three vertices with two coordinates each. The attribute description connects each position pair to the corresponding shader input.

```lmx
Vertices:
    position :[3][2]float [[-1.0 -1.0] [1.0 -1.0] [0.0 1.0]]
```

<a id="family-vertices-drawing"></a>
### Primitive drawing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mode`, `render_pass` | Primitive mode or SDL render pass. |
| `count`, `num_vertices`, `num_indices`, `first_vertex`, `first_index` | Vertex/index count and first position in the corresponding array. |
| `indices`, `type`, `buffer`, `offset` | Index array and type, or command buffer and byte offset. With an element buffer bound, indices is a byte offset. |
| `instancecount`, `num_instances`, `first_instance`, `baseinstance` | Instance count and first instance index. |
| `basevertex`, `vertex_offset`, `start`, `end`, `i` | Offset added to a vertex index; start/end bounds the index range, while i selects one array entry. |
| `draw_count`, `drawcount` | Number of draw commands. |

- [`image.gpu\DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44232)

  Draws data using bound graphics state with an index buffer and instancing enabled.

  **Call shape [`SDL_DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44232):**

  ```lm2
  image.gpu\sdl\DrawGPUIndexedPrimitives(input_render_pass input_num_indices input_num_instances input_first_index input_vertex_offset input_first_instance)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not call this function before binding a graphics pipeline.

  Note that the `first_vertex` and `first_instance` parameters are NOT
  compatible with built-in vertex/instance ID variables in shaders (for
  example, SV_VertexID); GPU APIs and shader languages do not define these
  built-in variables consistently, so if your shader depends on them, the
  only way to keep behavior consistent and portable is to always pass 0 for
  the correlating parameter in the draw calls.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2323)

  Source: [SDL_gpu.h:3549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3549) · [LMX adapter: image.lm2:44219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44219) · [SDL_gpu.h:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3572) · [LMX adapter: image.lm2:44219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44219)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fde9cdf337cd570).

  <a id="reading-method-capi_9fde9cdf337cd570"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44366)

  Draws data using bound graphics state with an index buffer enabled and with draw parameters set from a buffer.

  **Call shape [`SDL_DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44366):**

  ```lm2
  image.gpu\sdl\DrawGPUIndexedPrimitivesIndirect(input_render_pass input_buffer input_offset input_draw_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The buffer must consist of tightly-packed draw parameter sets that each
  match the layout of SDL_GPUIndexedIndirectDrawCommand. You must not call
  this function before binding a graphics pipeline.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2405)

  Source: [SDL_gpu.h:3629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3629) · [LMX adapter: image.lm2:44356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44356) · [SDL_gpu.h:3645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3645) · [LMX adapter: image.lm2:44356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44356)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78503fda954f92f6).

  <a id="reading-method-capi_78503fda954f92f6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\DrawGPUPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44247)

  Draws data using bound graphics state.

  **Call shape [`SDL_DrawGPUPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44247):**

  ```lm2
  image.gpu\sdl\DrawGPUPrimitives(input_render_pass input_num_vertices input_num_instances input_first_vertex input_first_instance)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not call this function before binding a graphics pipeline.

  Note that the `first_vertex` and `first_instance` parameters are NOT
  compatible with built-in vertex/instance ID variables in shaders (for
  example, SV_VertexID); GPU APIs and shader languages do not define these
  built-in variables consistently, so if your shader depends on them, the
  only way to keep behavior consistent and portable is to always pass 0 for
  the correlating parameter in the draw calls.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2351)

  Source: [SDL_gpu.h:3580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3580) · [LMX adapter: image.lm2:44237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44237) · [SDL_gpu.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3600) · [LMX adapter: image.lm2:44237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44237)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f8c8d5186c1c9afb).

  <a id="reading-method-capi_f8c8d5186c1c9afb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44375)

  Draws data using bound graphics state and with draw parameters set from a buffer.

  **Call shape [`SDL_DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44375):**

  ```lm2
  image.gpu\sdl\DrawGPUPrimitivesIndirect(input_render_pass input_buffer input_offset input_draw_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The buffer must consist of tightly-packed draw parameter sets that each
  match the layout of SDL_GPUIndirectDrawCommand. You must not call this
  function before binding a graphics pipeline.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2377)

  Source: [SDL_gpu.h:3607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3607) · [LMX adapter: image.lm2:44356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44356) · [SDL_gpu.h:3623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3623) · [LMX adapter: image.lm2:44356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44356)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff7cf206f1c931ac).

  <a id="reading-method-capi_ff7cf206f1c931ac"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glArrayElement`](../../docs/core_catalog/bindings/image.lm2#L7728)

  **Call shape [`glArrayElement`](../../docs/core_catalog/bindings/image.lm2#L7728):**

  ```lm2
  image.gpu\sdl\glArrayElement(input_i)
  ```

  <a id="worked-capi_110b2948973701b4"></a>
  **LMX example · `glArrayElement`**

  Count calls to `glArrayElement` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glArrayElement(i)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1182) · [LMX adapter: image.lm2:7723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7723) · [glArrayElement.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glArrayElement.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_110b2948973701b4).

  <a id="reading-method-capi_110b2948973701b4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glArrayElementEXT`](../../docs/core_catalog/bindings/image.lm2#L7719)

  **Call shape [`glArrayElementEXT`](../../docs/core_catalog/bindings/image.lm2#L7719):**

  ```lm2
  image.gpu\sdl\glArrayElementEXT(input_i)
  ```

  Source: [SDL_opengl_glext.h:9076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9076) · [LMX adapter: image.lm2:7714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7714) · [glArrayElement.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glArrayElement.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2461c3a73a33c842).

  <a id="reading-method-capi_2461c3a73a33c842"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21176)

  **Call shape [`glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21176):**

  ```lm2
  image.gpu\sdl\glDrawElementsBaseVertex(input_mode input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengl_glext.h:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1769) · [LMX adapter: image.lm2:21163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21163) · [gl.xml:11351](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35625d803b774ee1).

  <a id="reading-method-capi_35625d803b774ee1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21193)

  **Call shape [`glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21193):**

  ```lm2
  image.gpu\sdl\glDrawElementsBaseVertexEXT(input_mode input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1381) · [LMX adapter: image.lm2:21180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21180) · [gl.xml:11359](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11359)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89810e6eb1ef3e9d).

  <a id="reading-method-capi_89810e6eb1ef3e9d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21202)

  **Call shape [`glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21202):**

  ```lm2
  image.gpu\sdl\glDrawElementsBaseVertexOES(input_mode input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-336) · [LMX adapter: image.lm2:21180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21180) · [gl.xml:11368](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11368)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2d2e5bafc001790).

  <a id="reading-method-capi_a2d2e5bafc001790"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21312)

  **Call shape [`glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21312):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseVertex(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Source: [SDL_opengl_glext.h:1771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1771) · [LMX adapter: image.lm2:21297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21297) · [gl.xml:11428](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11428)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b35fd316d05cf0e5).

  <a id="reading-method-capi_b35fd316d05cf0e5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L21363)

  **Call shape [`glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L21363):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseVertexBaseInstance(input_mode input_count input_type input_indices input_instancecount input_basevertex input_baseinstance)
  ```

  Source: [SDL_opengl_glext.h:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2450) · [LMX adapter: image.lm2:21346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21346) · [gl.xml:11437](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0138ab2f5c58b4a1).

  <a id="reading-method-capi_0138ab2f5c58b4a1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L21384)

  **Call shape [`glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L21384):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseVertexBaseInstanceEXT(input_mode input_count input_type input_indices input_instancecount input_basevertex input_baseinstance)
  ```

  Source: [SDL_opengles2_gl2ext.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1116) · [LMX adapter: image.lm2:21367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21367) · [gl.xml:11447](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11447)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b2d10887552622c).

  <a id="reading-method-capi_1b2d10887552622c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21331)

  **Call shape [`glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21331):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseVertexEXT(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1383) · [LMX adapter: image.lm2:21316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21316) · [gl.xml:11458](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11458)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bad275c916442db6).

  <a id="reading-method-capi_bad275c916442db6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21341)

  **Call shape [`glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21341):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseVertexOES(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-338) · [LMX adapter: image.lm2:21316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21316) · [gl.xml:11468](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11468)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb0f8c4385062c0b).

  <a id="reading-method-capi_bb0f8c4385062c0b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L23530)

  **Call shape [`glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L23530):**

  ```lm2
  image.gpu\sdl\glDrawRangeElementsBaseVertex(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengl_glext.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1770) · [LMX adapter: image.lm2:23514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23514) · [gl.xml:11556](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11556)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08001e031d9af623).

  <a id="reading-method-capi_08001e031d9af623"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L23550)

  **Call shape [`glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L23550):**

  ```lm2
  image.gpu\sdl\glDrawRangeElementsBaseVertexEXT(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1382) · [LMX adapter: image.lm2:23534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23534) · [gl.xml:11566](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11566)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71299f92a5ce12c8).

  <a id="reading-method-capi_71299f92a5ce12c8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L23561)

  **Call shape [`glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L23561):**

  ```lm2
  image.gpu\sdl\glDrawRangeElementsBaseVertexOES(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-337) · [LMX adapter: image.lm2:23534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23534) · [gl.xml:11577](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11577)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b87d9d3a5e84ffb5).

  <a id="reading-method-capi_b87d9d3a5e84ffb5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L25888)

  **Call shape [`glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L25888):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsBaseVertex(input_mode input_count input_type input_indices input_drawcount input_basevertex)
  ```

  Source: [SDL_opengl_glext.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1772) · [LMX adapter: image.lm2:25869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25869) · [glMultiDrawElementsBaseVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsBaseVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b39112b4386252fd).

  <a id="reading-method-capi_b39112b4386252fd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L25911)

  **Call shape [`glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L25911):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsBaseVertexEXT(input_mode input_count input_type input_indices input_drawcount input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-339) · [LMX adapter: image.lm2:25892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25892) · [glMultiDrawElementsBaseVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsBaseVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3528436ce0ef79c4).

  <a id="reading-method-capi_3528436ce0ef79c4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-vertices-layout"></a>
### Arrays and attribute layout

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pointer`, `ptr`, `buffer`, `offset`, `relativeoffset`, `stride`, `ptrstride`, `type`, `size`, `normalized` | For Pointer/Format, size is component count and type is component type; strides/offsets use bytes, and normalized controls integer-to-float conversion. GetActiveAttrib/ARB instead returns a GLSL-value count in size and its type in type: one vec3 has size = 1. |
| `index`, `attribindex`, `bindingindex`, `vaobj` | Attribute index, vertex-buffer binding index and vertex-array object. |
| `divisor` | Instances per attribute-element advance. Zero advances for each vertex. |
| `array`, `arrays`, `n`, `count`, `first` | Vertex-array selector or object array and count; first is the first binding to change. |
| `program`, `programObj`, `name`, `maxLength`, `length`, `pname`, `param`, `params`, `data`, `target`, `bufSize`, `format`, `code`, `v`, `tx`, `ty`, `tz` | Program/attribute name and layout-query outputs. bufSize/maxLength bounds output storage; tx/ty/tz supplies tangent/binormal format coefficients. |

- [`image.gpu\glArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L18798)

  **Call shape [`glArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L18798):**

  ```lm2
  image.gpu\sdl\glArrayObjectATI(input_array input_size input_type input_stride input_buffer input_offset)
  ```

  Source: [SDL_opengl_glext.h:6640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6640) · [LMX adapter: image.lm2:18784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18784) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c07404587a5e892b).

  <a id="reading-method-capi_c07404587a5e892b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L41860)

  **Call shape [`glBindAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L41860):**

  ```lm2
  image.gpu\sdl\glBindAttribLocation(input_program input_index input_name)
  ```

  Source: [SDL_opengl_glext.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1046) · [LMX adapter: image.lm2:41851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41851) · [glBindAttribLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindAttribLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcfd31bab6a09f44).

  <a id="reading-method-capi_dcfd31bab6a09f44"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26259)

  **Call shape [`glBindAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26259):**

  ```lm2
  image.gpu\sdl\glBindAttribLocationARB(input_programObj input_index input_name)
  ```

  Source: [SDL_opengl_glext.h:5175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5175) · [LMX adapter: image.lm2:26250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26250) · [gl.xml:7519](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7519)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25091e71a1051936).

  <a id="reading-method-capi_25091e71a1051936"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8660)

  **Call shape [`glBindVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8660):**

  ```lm2
  image.gpu\sdl\glBindVertexArray(input_array)
  ```

  Source: [SDL_opengl_glext.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1582) · [LMX adapter: image.lm2:8655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8655) · [glBindVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbef5d04e4ddb355).

  <a id="reading-method-capi_cbef5d04e4ddb355"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8665)

  **Call shape [`glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8665):**

  ```lm2
  image.gpu\sdl\glBindVertexArrayAPPLE(input_array)
  ```

  Source: [SDL_opengl_glext.h:6262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6262) · [LMX adapter: image.lm2:8655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8655) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29af377fb1b35a38).

  <a id="reading-method-capi_29af377fb1b35a38"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8683)

  **Call shape [`glBindVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8683):**

  ```lm2
  image.gpu\sdl\glBindVertexArrayOES(input_array)
  ```

  Source: [SDL_opengles2_gl2ext.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-743) · [LMX adapter: image.lm2:8678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8678) · [glBindVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_125cd9d38aa8c0df).

  <a id="reading-method-capi_125cd9d38aa8c0df"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBinormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21698)

  **Call shape [`glBinormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21698):**

  ```lm2
  image.gpu\sdl\glBinormalPointerEXT(input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:7023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7023) · [LMX adapter: image.lm2:21689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21689) · [gl.xml:7912](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7912)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b81ebb3cd02d970).

  <a id="reading-method-capi_2b81ebb3cd02d970"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColorPointer`](../../docs/core_catalog/bindings/image.lm2#L26552)

  **Call shape [`glColorPointer`](../../docs/core_catalog/bindings/image.lm2#L26552):**

  ```lm2
  image.gpu\sdl\glColorPointer(input_size input_type input_stride input_ptr)
  ```

  Source: [SDL_opengl.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1169) · [LMX adapter: image.lm2:26537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26537) · [glColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a8a22b6bee52af0).

  <a id="reading-method-capi_9a8a22b6bee52af0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26458)

  **Call shape [`glColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26458):**

  ```lm2
  image.gpu\sdl\glColorPointerEXT(input_size input_type input_stride input_count input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9077) · [LMX adapter: image.lm2:26446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26446) · [gl.xml:9222](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7e678a12b4a7a18).

  <a id="reading-method-capi_e7e678a12b4a7a18"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26379)

  **Call shape [`glColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26379):**

  ```lm2
  image.gpu\sdl\glColorPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9520) · [LMX adapter: image.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26366) · [gl.xml:9230](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9230)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b56be6ef6bee7ef).

  <a id="reading-method-capi_4b56be6ef6bee7ef"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColorPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26590)

  **Call shape [`glColorPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26590):**

  ```lm2
  image.gpu\sdl\glColorPointervINTEL(input_size input_type input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9608) · [LMX adapter: image.lm2:26581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26581) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a35c6ae14cf5fb56).

  <a id="reading-method-capi_a35c6ae14cf5fb56"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L28818)

  **Call shape [`glCreateVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L28818):**

  ```lm2
  image.gpu\sdl\glCreateVertexArrays(input_n input_arrays)
  ```

  Source: [SDL_opengl_glext.h:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3094) · [LMX adapter: image.lm2:28811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28811) · [glCreateVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a4391198e645b6d).

  <a id="reading-method-capi_8a4391198e645b6d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L29290)

  **Call shape [`glDeleteVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L29290):**

  ```lm2
  image.gpu\sdl\glDeleteVertexArrays(input_n input_arrays)
  ```

  Source: [SDL_opengl_glext.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1583) · [LMX adapter: image.lm2:29282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29282) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13ed1e1d583b972d).

  <a id="reading-method-capi_13ed1e1d583b972d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29297)

  **Call shape [`glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29297):**

  ```lm2
  image.gpu\sdl\glDeleteVertexArraysAPPLE(input_n input_arrays)
  ```

  Source: [SDL_opengl_glext.h:6263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6263) · [LMX adapter: image.lm2:29282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29282) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53eb23cfc5bca71f).

  <a id="reading-method-capi_53eb23cfc5bca71f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L29309)

  **Call shape [`glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L29309):**

  ```lm2
  image.gpu\sdl\glDeleteVertexArraysOES(input_n input_arrays)
  ```

  Source: [SDL_opengles2_gl2ext.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-744) · [LMX adapter: image.lm2:29301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29301) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63e011fca6d6e9d7).

  <a id="reading-method-capi_63e011fca6d6e9d7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9853)

  **Call shape [`glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9853):**

  ```lm2
  image.gpu\sdl\glDisableVertexArrayAttrib(input_vaobj input_index)
  ```

  Source: [SDL_opengl_glext.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3095) · [LMX adapter: image.lm2:9846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9846) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ce9976d7237c9e2).

  <a id="reading-method-capi_4ce9976d7237c9e2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9859)

  **Call shape [`glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9859):**

  ```lm2
  image.gpu\sdl\glDisableVertexArrayAttribEXT(input_vaobj input_index)
  ```

  Source: [SDL_opengl_glext.h:7566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7566) · [LMX adapter: image.lm2:9846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9846) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95e81c389bcca92b).

  <a id="reading-method-capi_95e81c389bcca92b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L30684)

  **Call shape [`glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L30684):**

  ```lm2
  image.gpu\sdl\glDisableVertexArrayEXT(input_vaobj input_array)
  ```

  Source: [SDL_opengl_glext.h:7564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7564) · [LMX adapter: image.lm2:30677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30677) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e95c30fe3e11d46d).

  <a id="reading-method-capi_e95c30fe3e11d46d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30606)

  **Call shape [`glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30606):**

  ```lm2
  image.gpu\sdl\glDisableVertexAttribAPPLE(input_index input_pname)
  ```

  Source: [SDL_opengl_glext.h:6307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6307) · [LMX adapter: image.lm2:30599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30599)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0c38f66761bbe6b).

  <a id="reading-method-capi_a0c38f66761bbe6b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDisableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L9042)

  **Call shape [`glDisableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L9042):**

  ```lm2
  image.gpu\sdl\glDisableVertexAttribArray(input_index)
  ```

  Source: [SDL_opengl_glext.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1053) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9037) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2dd35c434f1fa84c).

  <a id="reading-method-capi_2dd35c434f1fa84c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L9047)

  **Call shape [`glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L9047):**

  ```lm2
  image.gpu\sdl\glDisableVertexAttribArrayARB(input_index)
  ```

  Source: [SDL_opengl_glext.h:5154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5154) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9037) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ea76d7067f7c643).

  <a id="reading-method-capi_6ea76d7067f7c643"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/image.lm2#L8445)

  **Call shape [`glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/image.lm2#L8445):**

  ```lm2
  image.gpu\sdl\glEdgeFlagFormatNV(input_stride)
  ```

  Source: [SDL_opengl_glext.h:11923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11923) · [LMX adapter: image.lm2:8440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8440) · [gl.xml:11734](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11734)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8a888f11fcd8b44).

  <a id="reading-method-capi_a8a888f11fcd8b44"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEdgeFlagPointer`](../../docs/core_catalog/bindings/image.lm2#L29764)

  **Call shape [`glEdgeFlagPointer`](../../docs/core_catalog/bindings/image.lm2#L29764):**

  ```lm2
  image.gpu\sdl\glEdgeFlagPointer(input_stride input_ptr)
  ```

  Source: [SDL_opengl.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1178) · [LMX adapter: image.lm2:29756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29756) · [glEdgeFlagPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlagPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_777972b82dbf4152).

  <a id="reading-method-capi_777972b82dbf4152"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L28662)

  **Call shape [`glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L28662):**

  ```lm2
  image.gpu\sdl\glEdgeFlagPointerEXT(input_stride input_count input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9079) · [LMX adapter: image.lm2:28654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28654) · [gl.xml:11743](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11743)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_573cb3d3a8928ce4).

  <a id="reading-method-capi_573cb3d3a8928ce4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L28367)

  **Call shape [`glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L28367):**

  ```lm2
  image.gpu\sdl\glEdgeFlagPointerListIBM(input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9522) · [LMX adapter: image.lm2:28358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28358) · [gl.xml:11749](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11749)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f48e822c93630c1).

  <a id="reading-method-capi_3f48e822c93630c1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glElementPointerAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24427)

  **Call shape [`glElementPointerAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24427):**

  ```lm2
  image.gpu\sdl\glElementPointerAPPLE(input_type input_pointer)
  ```

  Source: [SDL_opengl_glext.h:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6134) · [LMX adapter: image.lm2:24420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24420) · [gl.xml:11760](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11760)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fdd3cd17314e79a1).

  <a id="reading-method-capi_fdd3cd17314e79a1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glElementPointerATI`](../../docs/core_catalog/bindings/image.lm2#L24433)

  **Call shape [`glElementPointerATI`](../../docs/core_catalog/bindings/image.lm2#L24433):**

  ```lm2
  image.gpu\sdl\glElementPointerATI(input_type input_pointer)
  ```

  Source: [SDL_opengl_glext.h:6355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6355) · [LMX adapter: image.lm2:24420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24420) · [gl.xml:11765](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11765)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a05467813ffba44).

  <a id="reading-method-capi_5a05467813ffba44"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9866)

  **Call shape [`glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9866):**

  ```lm2
  image.gpu\sdl\glEnableVertexArrayAttrib(input_vaobj input_index)
  ```

  Source: [SDL_opengl_glext.h:3096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3096) · [LMX adapter: image.lm2:9846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9846) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_050f1e54ce3cf0f4).

  <a id="reading-method-capi_050f1e54ce3cf0f4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9872)

  **Call shape [`glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9872):**

  ```lm2
  image.gpu\sdl\glEnableVertexArrayAttribEXT(input_vaobj input_index)
  ```

  Source: [SDL_opengl_glext.h:7565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7565) · [LMX adapter: image.lm2:9846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9846) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1185ee4daa5c5b92).

  <a id="reading-method-capi_1185ee4daa5c5b92"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L30690)

  **Call shape [`glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L30690):**

  ```lm2
  image.gpu\sdl\glEnableVertexArrayEXT(input_vaobj input_array)
  ```

  Source: [SDL_opengl_glext.h:7563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7563) · [LMX adapter: image.lm2:30677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30677) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31201c25cf7faaa1).

  <a id="reading-method-capi_31201c25cf7faaa1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30612)

  **Call shape [`glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30612):**

  ```lm2
  image.gpu\sdl\glEnableVertexAttribAPPLE(input_index input_pname)
  ```

  Source: [SDL_opengl_glext.h:6306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6306) · [LMX adapter: image.lm2:30599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30599)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ec75af52a5d4d76).

  <a id="reading-method-capi_7ec75af52a5d4d76"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEnableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L9052)

  **Call shape [`glEnableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L9052):**

  ```lm2
  image.gpu\sdl\glEnableVertexAttribArray(input_index)
  ```

  Source: [SDL_opengl_glext.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1054) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9037) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee23b6af9e8db999).

  <a id="reading-method-capi_ee23b6af9e8db999"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L9057)

  **Call shape [`glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L9057):**

  ```lm2
  image.gpu\sdl\glEnableVertexAttribArrayARB(input_index)
  ```

  Source: [SDL_opengl_glext.h:5153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5153) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9037) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c21f012626a1c6d).

  <a id="reading-method-capi_0c21f012626a1c6d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFogCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L21705)

  **Call shape [`glFogCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L21705):**

  ```lm2
  image.gpu\sdl\glFogCoordPointer(input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-724) · [LMX adapter: image.lm2:21689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21689) · [gl.xml:12237](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12237)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee609001c281af6e).

  <a id="reading-method-capi_ee609001c281af6e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFogCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21712)

  **Call shape [`glFogCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21712):**

  ```lm2
  image.gpu\sdl\glFogCoordPointerEXT(input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:7672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7672) · [LMX adapter: image.lm2:21689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21689) · [gl.xml:12243](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12243)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fff52be508d1f2a4).

  <a id="reading-method-capi_fff52be508d1f2a4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20116)

  **Call shape [`glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20116):**

  ```lm2
  image.gpu\sdl\glFogCoordPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9523) · [LMX adapter: image.lm2:20105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20105) · [gl.xml:12250](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12250)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2c9dd0875609a3d).

  <a id="reading-method-capi_f2c9dd0875609a3d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L28824)

  **Call shape [`glGenVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L28824):**

  ```lm2
  image.gpu\sdl\glGenVertexArrays(input_n input_arrays)
  ```

  Source: [SDL_opengl_glext.h:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1584) · [LMX adapter: image.lm2:28811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28811) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1419fae2c065620d).

  <a id="reading-method-capi_1419fae2c065620d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28830)

  **Call shape [`glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28830):**

  ```lm2
  image.gpu\sdl\glGenVertexArraysAPPLE(input_n input_arrays)
  ```

  Source: [SDL_opengl_glext.h:6264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6264) · [LMX adapter: image.lm2:28811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28811) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_002644d7363bbb6a).

  <a id="reading-method-capi_002644d7363bbb6a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L28841)

  **Call shape [`glGenVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L28841):**

  ```lm2
  image.gpu\sdl\glGenVertexArraysOES(input_n input_arrays)
  ```

  Source: [SDL_opengles2_gl2ext.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-745) · [LMX adapter: image.lm2:28834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28834) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_baf24475d6dcbe29).

  <a id="reading-method-capi_baf24475d6dcbe29"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetActiveAttrib`](../../docs/core_catalog/bindings/image.lm2#L41310)

  **Call shape [`glGetActiveAttrib`](../../docs/core_catalog/bindings/image.lm2#L41310):**

  ```lm2
  image.gpu\sdl\glGetActiveAttrib(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Source: [SDL_opengl_glext.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1055) · [LMX adapter: image.lm2:41292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41292) · [glGetActiveAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dad58de22e7b9329).

  <a id="reading-method-capi_dad58de22e7b9329"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetActiveAttribARB`](../../docs/core_catalog/bindings/image.lm2#L26234)

  **Call shape [`glGetActiveAttribARB`](../../docs/core_catalog/bindings/image.lm2#L26234):**

  ```lm2
  image.gpu\sdl\glGetActiveAttribARB(input_programObj input_index input_maxLength input_length input_size input_type input_name)
  ```

  Source: [SDL_opengl_glext.h:5176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5176) · [LMX adapter: image.lm2:26217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26217) · [gl.xml:13061](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13061)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2977b3ceefab4833).

  <a id="reading-method-capi_2977b3ceefab4833"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L16021)

  **Call shape [`glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L16021):**

  ```lm2
  image.gpu\sdl\glGetArrayObjectfvATI(input_array input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6641) · [LMX adapter: image.lm2:16013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16013) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d201787d40e1412).

  <a id="reading-method-capi_0d201787d40e1412"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L16317)

  **Call shape [`glGetArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L16317):**

  ```lm2
  image.gpu\sdl\glGetArrayObjectivATI(input_array input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6642) · [LMX adapter: image.lm2:16309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16309) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1aa3aed67a7820b2).

  <a id="reading-method-capi_1aa3aed67a7820b2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L42058)

  **Call shape [`glGetAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L42058):**

  ```lm2
  image.gpu\sdl\glGetAttribLocation(input_program input_name)
  ```

  Source: [SDL_opengl_glext.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1058) · [LMX adapter: image.lm2:42050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42050) · [glGetAttribLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetAttribLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5cc9505a344fdaf8).

  <a id="reading-method-capi_5cc9505a344fdaf8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26271)

  **Call shape [`glGetAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26271):**

  ```lm2
  image.gpu\sdl\glGetAttribLocationARB(input_programObj input_name)
  ```

  Source: [SDL_opengl_glext.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5177) · [LMX adapter: image.lm2:26264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26264) · [gl.xml:13195](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bc35c794ac623d3).

  <a id="reading-method-capi_9bc35c794ac623d3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L22800)

  **Call shape [`glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L22800):**

  ```lm2
  image.gpu\sdl\glGetMapAttribParameterfvNV(input_target input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10232) · [LMX adapter: image.lm2:22789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22789)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c07423964ced08a1).

  <a id="reading-method-capi_c07423964ced08a1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L22854)

  **Call shape [`glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L22854):**

  ```lm2
  image.gpu\sdl\glGetMapAttribParameterivNV(input_target input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10231) · [LMX adapter: image.lm2:22843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d8e555ed431066b).

  <a id="reading-method-capi_2d8e555ed431066b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24389)

  **Call shape [`glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24389):**

  ```lm2
  image.gpu\sdl\glGetPointerIndexedvEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:7433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7433) · [LMX adapter: image.lm2:24380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24380) · [gl.xml:14794](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14794)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7fa8966d63358d02).

  <a id="reading-method-capi_7fa8966d63358d02"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24376)

  **Call shape [`glGetPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24376):**

  ```lm2
  image.gpu\sdl\glGetPointeri_vEXT(input_pname input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7520) · [LMX adapter: image.lm2:24367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24367) · [gl.xml:14800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2ff920c09b1edcc).

  <a id="reading-method-capi_a2ff920c09b1edcc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPointerv`](../../docs/core_catalog/bindings/image.lm2#L26059)

  **Call shape [`glGetPointerv`](../../docs/core_catalog/bindings/image.lm2#L26059):**

  ```lm2
  image.gpu\sdl\glGetPointerv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1180) · [LMX adapter: image.lm2:26051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26051) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8523f599721216d).

  <a id="reading-method-capi_a8523f599721216d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L26023)

  **Call shape [`glGetPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L26023):**

  ```lm2
  image.gpu\sdl\glGetPointervEXT(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9080) · [LMX adapter: image.lm2:26015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26015) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9958c8ccb88018c).

  <a id="reading-method-capi_c9958c8ccb88018c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPointervKHR`](../../docs/core_catalog/bindings/image.lm2#L26035)

  **Call shape [`glGetPointervKHR`](../../docs/core_catalog/bindings/image.lm2#L26035):**

  ```lm2
  image.gpu\sdl\glGetPointervKHR(input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-134) · [LMX adapter: image.lm2:26027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26027) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a21d6680662cd71d).

  <a id="reading-method-capi_a21d6680662cd71d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/image.lm2#L40724)

  **Call shape [`glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/image.lm2#L40724):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayIndexed64iv(input_vaobj input_index input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3107) · [LMX adapter: image.lm2:40708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40708) · [glGetVertexArrayIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8911345573e76a3a).

  <a id="reading-method-capi_8911345573e76a3a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/image.lm2#L40667)

  **Call shape [`glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/image.lm2#L40667):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayIndexediv(input_vaobj input_index input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3106) · [LMX adapter: image.lm2:40651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40651) · [glGetVertexArrayIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48339301eb0df9f4).

  <a id="reading-method-capi_48339301eb0df9f4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L40675)

  **Call shape [`glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L40675):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayIntegeri_vEXT(input_vaobj input_index input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7569) · [LMX adapter: image.lm2:40651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40651) · [gl.xml:15976](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15976)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fce4243e08abbe08).

  <a id="reading-method-capi_fce4243e08abbe08"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34160)

  **Call shape [`glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34160):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayIntegervEXT(input_vaobj input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7567) · [LMX adapter: image.lm2:34151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34151) · [gl.xml:15983](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73a84ef26145aace).

  <a id="reading-method-capi_73a84ef26145aace"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L40828)

  **Call shape [`glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L40828):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayPointeri_vEXT(input_vaobj input_index input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7570) · [LMX adapter: image.lm2:40818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40818) · [gl.xml:15989](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15989)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4614055ec825664d).

  <a id="reading-method-capi_4614055ec825664d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L34974)

  **Call shape [`glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L34974):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayPointervEXT(input_vaobj input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7568) · [LMX adapter: image.lm2:34965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34965) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91bf98eb40edadc9).

  <a id="reading-method-capi_91bf98eb40edadc9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexArrayiv`](../../docs/core_catalog/bindings/image.lm2#L34167)

  **Call shape [`glGetVertexArrayiv`](../../docs/core_catalog/bindings/image.lm2#L34167):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayiv(input_vaobj input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3105) · [LMX adapter: image.lm2:34151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34151) · [glGetVertexArrayiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayiv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ae33da01d4fb767).

  <a id="reading-method-capi_0ae33da01d4fb767"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L33595)

  **Call shape [`glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L33595):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribArrayObjectfvATI(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6656) · [LMX adapter: image.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33586) · [gl.xml:16008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16008)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c09ce6a47a17f81e).

  <a id="reading-method-capi_c09ce6a47a17f81e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L33872)

  **Call shape [`glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L33872):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribArrayObjectivATI(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6657) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33863) · [gl.xml:16014](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16014)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_039dd27251d8381d).

  <a id="reading-method-capi_039dd27251d8381d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribIiv`](../../docs/core_catalog/bindings/image.lm2#L33883)

  **Call shape [`glGetVertexAttribIiv`](../../docs/core_catalog/bindings/image.lm2#L33883):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribIiv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1518) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33863) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ee1856685332013).

  <a id="reading-method-capi_7ee1856685332013"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33894)

  **Call shape [`glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33894):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribIivEXT(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7937) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33863) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41567e3c3f339d14).

  <a id="reading-method-capi_41567e3c3f339d14"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/image.lm2#L34359)

  **Call shape [`glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/image.lm2#L34359):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribIuiv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1519) · [LMX adapter: image.lm2:34346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34346) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc5a74e2a635de7c).

  <a id="reading-method-capi_bc5a74e2a635de7c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34370)

  **Call shape [`glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34370):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribIuivEXT(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7938) · [LMX adapter: image.lm2:34346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34346) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b80c5292c4dce101).

  <a id="reading-method-capi_b80c5292c4dce101"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribLdv`](../../docs/core_catalog/bindings/image.lm2#L33484)

  **Call shape [`glGetVertexAttribLdv`](../../docs/core_catalog/bindings/image.lm2#L33484):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribLdv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2307) · [LMX adapter: image.lm2:33471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33471) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd445e47705fa621).

  <a id="reading-method-capi_fd445e47705fa621"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33495)

  **Call shape [`glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33495):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribLdvEXT(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9126) · [LMX adapter: image.lm2:33471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33471) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd9487fc1871a248).

  <a id="reading-method-capi_fd9487fc1871a248"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/image.lm2#L34266)

  **Call shape [`glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/image.lm2#L34266):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribLi64vNV(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11871) · [LMX adapter: image.lm2:34257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34257) · [gl.xml:16059](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16059)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80314c64c328520b).

  <a id="reading-method-capi_80314c64c328520b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/image.lm2#L34515)

  **Call shape [`glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/image.lm2#L34515):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribLui64vARB(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3245) · [LMX adapter: image.lm2:34506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34506) · [gl.xml:16065](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14c5c70dc5d32036).

  <a id="reading-method-capi_14c5c70dc5d32036"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/image.lm2#L34522)

  **Call shape [`glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/image.lm2#L34522):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribLui64vNV(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11872) · [LMX adapter: image.lm2:34506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34506) · [gl.xml:16071](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16071)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8c335a9f14681ce).

  <a id="reading-method-capi_d8c335a9f14681ce"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/image.lm2#L34945)

  **Call shape [`glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/image.lm2#L34945):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribPointerv(input_index input_pname input_pointer)
  ```

  Source: [SDL_opengl_glext.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1070) · [LMX adapter: image.lm2:34935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34935) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09516eb85794688c).

  <a id="reading-method-capi_09516eb85794688c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/image.lm2#L34953)

  **Call shape [`glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/image.lm2#L34953):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribPointervARB(input_index input_pname input_pointer)
  ```

  Source: [SDL_opengl_glext.h:5158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5158) · [LMX adapter: image.lm2:34935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34935) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_534acaedfc18e241).

  <a id="reading-method-capi_534acaedfc18e241"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/image.lm2#L34961)

  **Call shape [`glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/image.lm2#L34961):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribPointervNV(input_index input_pname input_pointer)
  ```

  Source: [SDL_opengl_glext.h:12095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12095) · [LMX adapter: image.lm2:34935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34935) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e5a76fb4d79073e).

  <a id="reading-method-capi_2e5a76fb4d79073e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribdv`](../../docs/core_catalog/bindings/image.lm2#L33506)

  **Call shape [`glGetVertexAttribdv`](../../docs/core_catalog/bindings/image.lm2#L33506):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribdv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1067) · [LMX adapter: image.lm2:33471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33471) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93f1fc430122f5b9).

  <a id="reading-method-capi_93f1fc430122f5b9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/image.lm2#L33517)

  **Call shape [`glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/image.lm2#L33517):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribdvARB(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5155) · [LMX adapter: image.lm2:33471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33471) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43068869f4319ce1).

  <a id="reading-method-capi_43068869f4319ce1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/image.lm2#L33528)

  **Call shape [`glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/image.lm2#L33528):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribdvNV(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12092) · [LMX adapter: image.lm2:33471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33471) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08d53c9b7204aebb).

  <a id="reading-method-capi_08d53c9b7204aebb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribfv`](../../docs/core_catalog/bindings/image.lm2#L33606)

  **Call shape [`glGetVertexAttribfv`](../../docs/core_catalog/bindings/image.lm2#L33606):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribfv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1068) · [LMX adapter: image.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33586) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4140388dd0efa2b6).

  <a id="reading-method-capi_4140388dd0efa2b6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/image.lm2#L33617)

  **Call shape [`glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/image.lm2#L33617):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribfvARB(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5156) · [LMX adapter: image.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33586) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_597d063b5a494442).

  <a id="reading-method-capi_597d063b5a494442"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/image.lm2#L33628)

  **Call shape [`glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/image.lm2#L33628):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribfvNV(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12093) · [LMX adapter: image.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33586) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9bdcaaca602acee).

  <a id="reading-method-capi_d9bdcaaca602acee"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribiv`](../../docs/core_catalog/bindings/image.lm2#L33905)

  **Call shape [`glGetVertexAttribiv`](../../docs/core_catalog/bindings/image.lm2#L33905):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribiv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1069) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33863) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e74e509493301d03).

  <a id="reading-method-capi_e74e509493301d03"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribivARB`](../../docs/core_catalog/bindings/image.lm2#L33916)

  **Call shape [`glGetVertexAttribivARB`](../../docs/core_catalog/bindings/image.lm2#L33916):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribivARB(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5157) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33863) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f438a8387ba31c75).

  <a id="reading-method-capi_f438a8387ba31c75"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVertexAttribivNV`](../../docs/core_catalog/bindings/image.lm2#L33927)

  **Call shape [`glGetVertexAttribivNV`](../../docs/core_catalog/bindings/image.lm2#L33927):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribivNV(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12094) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33863) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6084730d1d72e0f6).

  <a id="reading-method-capi_6084730d1d72e0f6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L20703)

  **Call shape [`glIndexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L20703):**

  ```lm2
  image.gpu\sdl\glIndexFormatNV(input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11921) · [LMX adapter: image.lm2:20690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20690) · [gl.xml:16673](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16673)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbf7e49f8fb21387).

  <a id="reading-method-capi_cbf7e49f8fb21387"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexPointer`](../../docs/core_catalog/bindings/image.lm2#L22025)

  **Call shape [`glIndexPointer`](../../docs/core_catalog/bindings/image.lm2#L22025):**

  ```lm2
  image.gpu\sdl\glIndexPointer(input_type input_stride input_ptr)
  ```

  Source: [SDL_opengl.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1172) · [LMX adapter: image.lm2:22014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22014) · [glIndexPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndexPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_147e797f58c93fd5).

  <a id="reading-method-capi_147e797f58c93fd5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21656)

  **Call shape [`glIndexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21656):**

  ```lm2
  image.gpu\sdl\glIndexPointerEXT(input_type input_stride input_count input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9081) · [LMX adapter: image.lm2:21646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21646) · [gl.xml:16699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16699)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a912b8a63db4a48a).

  <a id="reading-method-capi_a912b8a63db4a48a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20124)

  **Call shape [`glIndexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20124):**

  ```lm2
  image.gpu\sdl\glIndexPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9524) · [LMX adapter: image.lm2:20105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20105) · [gl.xml:16706](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16706)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e03666a5efafeab0).

  <a id="reading-method-capi_e03666a5efafeab0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glInterleavedArrays`](../../docs/core_catalog/bindings/image.lm2#L22010)

  **Call shape [`glInterleavedArrays`](../../docs/core_catalog/bindings/image.lm2#L22010):**

  ```lm2
  image.gpu\sdl\glInterleavedArrays(input_format input_stride input_pointer)
  ```

  Source: [SDL_opengl.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1189) · [LMX adapter: image.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21999) · [glInterleavedArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glInterleavedArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd3b0b4e23121d6f).

  <a id="reading-method-capi_bd3b0b4e23121d6f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8646)

  **Call shape [`glIsVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8646):**

  ```lm2
  image.gpu\sdl\glIsVertexArray(input_array)
  ```

  <a id="worked-capi_41c0ae96e38e6b12"></a>
  **LMX example · `glIsVertexArray`**

  Collect the inputs of `glIsVertexArray` in one method description.

  ```lm2
  ReadGlIsVertexArray:
      array :image.gpu\sdl\GLuint
      return: image.gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image.gpu\sdl\glIsVertexArray(array)
  ```

  Calling `run` yields a `GLAPI_GLboolean_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1585) · [LMX adapter: image.lm2:8641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8641) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41c0ae96e38e6b12).

  <a id="reading-method-capi_41c0ae96e38e6b12"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8651)

  **Call shape [`glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8651):**

  ```lm2
  image.gpu\sdl\glIsVertexArrayAPPLE(input_array)
  ```

  Source: [SDL_opengl_glext.h:6265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6265) · [LMX adapter: image.lm2:8641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8641) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edca50ed76da2138).

  <a id="reading-method-capi_edca50ed76da2138"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8674)

  **Call shape [`glIsVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8674):**

  ```lm2
  image.gpu\sdl\glIsVertexArrayOES(input_array)
  ```

  Source: [SDL_opengles2_gl2ext.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-746) · [LMX adapter: image.lm2:8669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8669) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d73ce5ca47ac802).

  <a id="reading-method-capi_4d73ce5ca47ac802"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30595)

  **Call shape [`glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30595):**

  ```lm2
  image.gpu\sdl\glIsVertexAttribEnabledAPPLE(input_index input_pname)
  ```

  Source: [SDL_opengl_glext.h:6308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6308) · [LMX adapter: image.lm2:30588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30588)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6baf8795d20effc).

  <a id="reading-method-capi_a6baf8795d20effc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L27157)

  **Call shape [`glLockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L27157):**

  ```lm2
  image.gpu\sdl\glLockArraysEXT(input_first input_count)
  ```

  Source: [SDL_opengl_glext.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6906) · [LMX adapter: image.lm2:27150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27150) · [gl.xml:17405](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17405)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_992b99ae4bb9f57b).

  <a id="reading-method-capi_992b99ae4bb9f57b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/image.lm2#L26492)

  **Call shape [`glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/image.lm2#L26492):**

  ```lm2
  image.gpu\sdl\glMatrixIndexPointerARB(input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:3984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3984) · [LMX adapter: image.lm2:26481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26481) · [gl.xml:17788](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17788)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1337f3ecdd5ba7d3).

  <a id="reading-method-capi_1337f3ecdd5ba7d3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalFormatNV`](../../docs/core_catalog/bindings/image.lm2#L20709)

  **Call shape [`glNormalFormatNV`](../../docs/core_catalog/bindings/image.lm2#L20709):**

  ```lm2
  image.gpu\sdl\glNormalFormatNV(input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11919) · [LMX adapter: image.lm2:20690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20690) · [gl.xml:19800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88811f0a3bf36f24).

  <a id="reading-method-capi_88811f0a3bf36f24"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalPointer`](../../docs/core_catalog/bindings/image.lm2#L22035)

  **Call shape [`glNormalPointer`](../../docs/core_catalog/bindings/image.lm2#L22035):**

  ```lm2
  image.gpu\sdl\glNormalPointer(input_type input_stride input_ptr)
  ```

  Source: [SDL_opengl.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1166) · [LMX adapter: image.lm2:22014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22014) · [glNormalPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormalPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26762b4d988fddd6).

  <a id="reading-method-capi_26762b4d988fddd6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21664)

  **Call shape [`glNormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21664):**

  ```lm2
  image.gpu\sdl\glNormalPointerEXT(input_type input_stride input_count input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9082) · [LMX adapter: image.lm2:21646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21646) · [gl.xml:19821](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19821)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81634215e578e724).

  <a id="reading-method-capi_81634215e578e724"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20132)

  **Call shape [`glNormalPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20132):**

  ```lm2
  image.gpu\sdl\glNormalPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9525) · [LMX adapter: image.lm2:20105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20105) · [gl.xml:19828](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19828)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f64d81578e84bb09).

  <a id="reading-method-capi_f64d81578e84bb09"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L24590)

  **Call shape [`glNormalPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L24590):**

  ```lm2
  image.gpu\sdl\glNormalPointervINTEL(input_type input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9607) · [LMX adapter: image.lm2:24583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24583) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_506137fac60ccb52).

  <a id="reading-method-capi_506137fac60ccb52"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/image.lm2#L21733)

  **Call shape [`glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/image.lm2#L21733):**

  ```lm2
  image.gpu\sdl\glReplacementCodePointerSUN(input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:13108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13108) · [LMX adapter: image.lm2:21724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21724) · [gl.xml:22608](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22608)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8794bdbc4f2e19bb).

  <a id="reading-method-capi_8794bdbc4f2e19bb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/image.lm2#L8790)

  **Call shape [`glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/image.lm2#L8790):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13102) · [LMX adapter: image.lm2:8785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8785) · [gl.xml:22692](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22692)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ec91e0446a4087e).

  <a id="reading-method-capi_7ec91e0446a4087e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColorPointer`](../../docs/core_catalog/bindings/image.lm2#L26504)

  **Call shape [`glSecondaryColorPointer`](../../docs/core_catalog/bindings/image.lm2#L26504):**

  ```lm2
  image.gpu\sdl\glSecondaryColorPointer(input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-741) · [LMX adapter: image.lm2:26481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26481) · [glSecondaryColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColorPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_314423dc95e8251f).

  <a id="reading-method-capi_314423dc95e8251f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26516)

  **Call shape [`glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26516):**

  ```lm2
  image.gpu\sdl\glSecondaryColorPointerEXT(input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:8373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8373) · [LMX adapter: image.lm2:26481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26481) · [glSecondaryColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColorPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bee7a3a049af0028).

  <a id="reading-method-capi_bee7a3a049af0028"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26388)

  **Call shape [`glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26388):**

  ```lm2
  image.gpu\sdl\glSecondaryColorPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9521) · [LMX adapter: image.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26366) · [gl.xml:23342](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23342)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26e6b29104a375a4).

  <a id="reading-method-capi_26e6b29104a375a4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTangent3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4962)

  **Call shape [`glTangent3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4962):**

  ```lm2
  image.gpu\sdl\glTangent3bEXT(input_tx input_ty input_tz)
  ```

  Source: [SDL_opengl_glext.h:7002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7002) · [LMX adapter: image.lm2:4955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4955) · [gl.xml:23772](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23772)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd040758ebbe4613).

  <a id="reading-method-capi_cd040758ebbe4613"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTangent3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L46846)

  **Call shape [`glTangent3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L46846):**

  ```lm2
  image.gpu\sdl\glTangent3bvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7003) · [LMX adapter: image.lm2:46826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46826) · [gl.xml:23779](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23779)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43b5e09f4dac1238).

  <a id="reading-method-capi_43b5e09f4dac1238"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTangent3dEXT`](../../docs/core_catalog/bindings/image.lm2#L5285)

  **Call shape [`glTangent3dEXT`](../../docs/core_catalog/bindings/image.lm2#L5285):**

  ```lm2
  image.gpu\sdl\glTangent3dEXT(input_tx input_ty input_tz)
  ```

  Source: [SDL_opengl_glext.h:7004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7004) · [LMX adapter: image.lm2:5278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5278) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e73fae24ec17d913).

  <a id="reading-method-capi_e73fae24ec17d913"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTangent3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L46994)

  **Call shape [`glTangent3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L46994):**

  ```lm2
  image.gpu\sdl\glTangent3dvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7005) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46974) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_898e9ed68a86bd81).

  <a id="reading-method-capi_898e9ed68a86bd81"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTangent3fEXT`](../../docs/core_catalog/bindings/image.lm2#L7251)

  **Call shape [`glTangent3fEXT`](../../docs/core_catalog/bindings/image.lm2#L7251):**

  ```lm2
  image.gpu\sdl\glTangent3fEXT(input_tx input_ty input_tz)
  ```

  Source: [SDL_opengl_glext.h:7006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7006) · [LMX adapter: image.lm2:7244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7244) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4bd04c99cb076b24).

  <a id="reading-method-capi_4bd04c99cb076b24"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTangent3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47447)

  **Call shape [`glTangent3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47447):**

  ```lm2
  image.gpu\sdl\glTangent3fvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7007) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47427) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1abec843f5235aed).

  <a id="reading-method-capi_1abec843f5235aed"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTangent3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7978)

  **Call shape [`glTangent3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7978):**

  ```lm2
  image.gpu\sdl\glTangent3iEXT(input_tx input_ty input_tz)
  ```

  Source: [SDL_opengl_glext.h:7008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7008) · [LMX adapter: image.lm2:7971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7971) · [gl.xml:23805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_091fe49baded62d7).

  <a id="reading-method-capi_091fe49baded62d7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTangent3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L47702)

  **Call shape [`glTangent3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L47702):**

  ```lm2
  image.gpu\sdl\glTangent3ivEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7009) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47682) · [gl.xml:23812](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23812)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0ecaa80131ad0d2).

  <a id="reading-method-capi_c0ecaa80131ad0d2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTangent3sEXT`](../../docs/core_catalog/bindings/image.lm2#L8278)

  **Call shape [`glTangent3sEXT`](../../docs/core_catalog/bindings/image.lm2#L8278):**

  ```lm2
  image.gpu\sdl\glTangent3sEXT(input_tx input_ty input_tz)
  ```

  Source: [SDL_opengl_glext.h:7010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7010) · [LMX adapter: image.lm2:8271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8271) · [gl.xml:23816](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23816)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86faefecb7628446).

  <a id="reading-method-capi_86faefecb7628446"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTangent3svEXT`](../../docs/core_catalog/bindings/image.lm2#L47870)

  **Call shape [`glTangent3svEXT`](../../docs/core_catalog/bindings/image.lm2#L47870):**

  ```lm2
  image.gpu\sdl\glTangent3svEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7011) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47850) · [gl.xml:23823](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23823)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85b60b52085e9f64).

  <a id="reading-method-capi_85b60b52085e9f64"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTangentPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21719)

  **Call shape [`glTangentPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21719):**

  ```lm2
  image.gpu\sdl\glTangentPointerEXT(input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:7022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7022) · [LMX adapter: image.lm2:21689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21689) · [gl.xml:23827](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23827)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f3407664357eb1a).

  <a id="reading-method-capi_5f3407664357eb1a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glUnlockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L46181)

  **Call shape [`glUnlockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L46181):**

  ```lm2
  image.gpu\sdl\glUnlockArraysEXT()
  ```

  Source: [SDL_opengl_glext.h:6907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6907) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1c45948c20b1b55).

  <a id="reading-method-capi_a1c45948c20b1b55"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L9796)

  **Call shape [`glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L9796):**

  ```lm2
  image.gpu\sdl\glVertexArrayAttribBinding(input_vaobj input_attribindex input_bindingindex)
  ```

  Source: [SDL_opengl_glext.h:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3100) · [LMX adapter: image.lm2:9788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9788) · [glVertexAttribBinding.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribBinding.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e24088ee2899d6d9).

  <a id="reading-method-capi_e24088ee2899d6d9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L40985)

  **Call shape [`glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L40985):**

  ```lm2
  image.gpu\sdl\glVertexArrayAttribFormat(input_vaobj input_attribindex input_size input_type input_normalized input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3101) · [LMX adapter: image.lm2:40968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40968) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fea6f8831e627e6b).

  <a id="reading-method-capi_fea6f8831e627e6b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L41062)

  **Call shape [`glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L41062):**

  ```lm2
  image.gpu\sdl\glVertexArrayAttribIFormat(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:3102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3102) · [LMX adapter: image.lm2:41049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41049) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fa61031125043eb).

  <a id="reading-method-capi_9fa61031125043eb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L41072)

  **Call shape [`glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L41072):**

  ```lm2
  image.gpu\sdl\glVertexArrayAttribLFormat(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3103) · [LMX adapter: image.lm2:41049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41049) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc0ca970f0adad39).

  <a id="reading-method-capi_cc0ca970f0adad39"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L9814)

  **Call shape [`glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L9814):**

  ```lm2
  image.gpu\sdl\glVertexArrayBindingDivisor(input_vaobj input_bindingindex input_divisor)
  ```

  Source: [SDL_opengl_glext.h:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3104) · [LMX adapter: image.lm2:9807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9807) · [glVertexBindingDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexBindingDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1a1a3eb2011fb04).

  <a id="reading-method-capi_c1a1a3eb2011fb04"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41014)

  **Call shape [`glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41014):**

  ```lm2
  image.gpu\sdl\glVertexArrayColorOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7553) · [LMX adapter: image.lm2:41000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41000) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79b75d7fac88dfff).

  <a id="reading-method-capi_79b75d7fac88dfff"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41216)

  **Call shape [`glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41216):**

  ```lm2
  image.gpu\sdl\glVertexArrayEdgeFlagOffsetEXT(input_vaobj input_buffer input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7554) · [LMX adapter: image.lm2:41206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41206) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d56cfc18a68e6e22).

  <a id="reading-method-capi_d56cfc18a68e6e22"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40541)

  **Call shape [`glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40541):**

  ```lm2
  image.gpu\sdl\glVertexArrayFogCoordOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7559) · [LMX adapter: image.lm2:40529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40529) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_193ffc2fca927a36).

  <a id="reading-method-capi_193ffc2fca927a36"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40550)

  **Call shape [`glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40550):**

  ```lm2
  image.gpu\sdl\glVertexArrayIndexOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7555) · [LMX adapter: image.lm2:40529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40529) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5aea8fb928ddbe1).

  <a id="reading-method-capi_c5aea8fb928ddbe1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40559)

  **Call shape [`glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40559):**

  ```lm2
  image.gpu\sdl\glVertexArrayNormalOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7556) · [LMX adapter: image.lm2:40529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40529) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_840a0718b91b970c).

  <a id="reading-method-capi_840a0718b91b970c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18164)

  **Call shape [`glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18164):**

  ```lm2
  image.gpu\sdl\glVertexArrayParameteriAPPLE(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6282) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a25bebd1c8676577).

  <a id="reading-method-capi_a25bebd1c8676577"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28742)

  **Call shape [`glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28742):**

  ```lm2
  image.gpu\sdl\glVertexArrayRangeAPPLE(input_length input_pointer)
  ```

  Source: [SDL_opengl_glext.h:6280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6280) · [LMX adapter: image.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28729) · [gl.xml:27162](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27162)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2395091a3bb60e8).

  <a id="reading-method-capi_a2395091a3bb60e8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L28710)

  **Call shape [`glVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L28710):**

  ```lm2
  image.gpu\sdl\glVertexArrayRangeNV(input_length input_pointer)
  ```

  Source: [SDL_opengl_glext.h:11824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11824) · [LMX adapter: image.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28703) · [gl.xml:27167](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27167)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3f135eeca126325).

  <a id="reading-method-capi_a3f135eeca126325"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41024)

  **Call shape [`glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41024):**

  ```lm2
  image.gpu\sdl\glVertexArraySecondaryColorOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7560) · [LMX adapter: image.lm2:41000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41000) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_464de3e6431a5026).

  <a id="reading-method-capi_464de3e6431a5026"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/image.lm2#L9803)

  **Call shape [`glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/image.lm2#L9803):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribBindingEXT(input_vaobj input_attribindex input_bindingindex)
  ```

  Source: [SDL_opengl_glext.h:7605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7605) · [LMX adapter: image.lm2:9788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9788) · [gl.xml:27190](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27190)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07838133c312bdb2).

  <a id="reading-method-capi_07838133c312bdb2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9842)

  **Call shape [`glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9842):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribDivisorEXT(input_vaobj input_index input_divisor)
  ```

  Source: [SDL_opengl_glext.h:7609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7609) · [LMX adapter: image.lm2:9835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9835) · [gl.xml:27196](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27196)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3fbbe09c96ab96a4).

  <a id="reading-method-capi_3fbbe09c96ab96a4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L40995)

  **Call shape [`glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L40995):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribFormatEXT(input_vaobj input_attribindex input_size input_type input_normalized input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:7602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7602) · [LMX adapter: image.lm2:40968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40968) · [gl.xml:27202](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27202)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1baa6405ba5c309b).

  <a id="reading-method-capi_1baa6405ba5c309b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41081)

  **Call shape [`glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41081):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribIFormatEXT(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:7603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7603) · [LMX adapter: image.lm2:41049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41049) · [gl.xml:27211](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27211)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c6fd254329acbaf).

  <a id="reading-method-capi_8c6fd254329acbaf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41597)

  **Call shape [`glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41597):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribIOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7562) · [LMX adapter: image.lm2:41582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41582) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9ce814eebc5bc48).

  <a id="reading-method-capi_d9ce814eebc5bc48"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41090)

  **Call shape [`glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41090):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribLFormatEXT(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:7604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7604) · [LMX adapter: image.lm2:41049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41049) · [gl.xml:27229](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27229)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dacfda274968cd24).

  <a id="reading-method-capi_dacfda274968cd24"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41608)

  **Call shape [`glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41608):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribLOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7607) · [LMX adapter: image.lm2:41582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41582) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2289b502962ece19).

  <a id="reading-method-capi_2289b502962ece19"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41577)

  **Call shape [`glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41577):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_normalized input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7561) · [LMX adapter: image.lm2:41560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41560) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_568e5a09698d2293).

  <a id="reading-method-capi_568e5a09698d2293"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9821)

  **Call shape [`glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9821):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexBindingDivisorEXT(input_vaobj input_bindingindex input_divisor)
  ```

  Source: [SDL_opengl_glext.h:7606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7606) · [LMX adapter: image.lm2:9807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9807) · [gl.xml:27258](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27258)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ca577d40080bce7).

  <a id="reading-method-capi_7ca577d40080bce7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41044)

  **Call shape [`glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41044):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7552) · [LMX adapter: image.lm2:41000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41000) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d32b59f482bb2636).

  <a id="reading-method-capi_d32b59f482bb2636"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-vertices-attributes"></a>
### Vertex attribute values

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Vertex-attribute index. |
| `x` | Attribute components or component array; the method name specifies the component count. |
| `points`, `size`, `stride`, `order`, `u1`, `u2`, `v1`, `v2`, `uorder`, `vorder`, `ustride`, `vstride` | Evaluator control points: component count, strides in elements, control-point counts and parameter-domain bounds. |

- [`image.gpu\glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40374)

  **Call shape [`glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40374):**

  ```lm2
  image.gpu\sdl\glMapVertexAttrib1dAPPLE(input_index input_size input_u1 input_u2 input_stride input_order input_points)
  ```

  Source: [SDL_opengl_glext.h:6309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6309) · [LMX adapter: image.lm2:40360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40360) · [gl.xml:17678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17678)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b0e9bfa885ea6d6).

  <a id="reading-method-capi_4b0e9bfa885ea6d6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40920)

  **Call shape [`glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40920):**

  ```lm2
  image.gpu\sdl\glMapVertexAttrib1fAPPLE(input_index input_size input_u1 input_u2 input_stride input_order input_points)
  ```

  Source: [SDL_opengl_glext.h:6310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6310) · [LMX adapter: image.lm2:40906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40906) · [gl.xml:17688](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17688)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0431be5d4e1ed243).

  <a id="reading-method-capi_0431be5d4e1ed243"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40355)

  **Call shape [`glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40355):**

  ```lm2
  image.gpu\sdl\glMapVertexAttrib2dAPPLE(input_index input_size input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Source: [SDL_opengl_glext.h:6311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6311) · [LMX adapter: image.lm2:40335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40335) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8246809d500473ea).

  <a id="reading-method-capi_8246809d500473ea"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40901)

  **Call shape [`glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40901):**

  ```lm2
  image.gpu\sdl\glMapVertexAttrib2fAPPLE(input_index input_size input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Source: [SDL_opengl_glext.h:6312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6312) · [LMX adapter: image.lm2:40881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40881) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9f7a0b2c953581e).

  <a id="reading-method-capi_c9f7a0b2c953581e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexAttrib1d`](../../docs/core_catalog/bindings/image.lm2#L30184)

  **Call shape [`glVertexAttrib1d`](../../docs/core_catalog/bindings/image.lm2#L30184):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1d(input_index input_x)
  ```

  <a id="worked-capi_8f71de77518eccec"></a>
  **LMX example · `glVertexAttrib1d`**

  Count calls to `glVertexAttrib1d` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glVertexAttrib1d(index x)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1096) · [LMX adapter: image.lm2:30177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30177) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f71de77518eccec).

  <a id="reading-method-capi_8f71de77518eccec"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexAttrib1dARB`](../../docs/core_catalog/bindings/image.lm2#L30190)

  **Call shape [`glVertexAttrib1dARB`](../../docs/core_catalog/bindings/image.lm2#L30190):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1dARB(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:5116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5116) · [LMX adapter: image.lm2:30177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30177) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0dbfeaeecd02ffe8).

  <a id="reading-method-capi_0dbfeaeecd02ffe8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertexAttrib1dNV`](../../docs/core_catalog/bindings/image.lm2#L30196)

  **Call shape [`glVertexAttrib1dNV`](../../docs/core_catalog/bindings/image.lm2#L30196):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1dNV(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:12107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12107) · [LMX adapter: image.lm2:30177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30177) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c20178680d80c71).

  <a id="reading-method-capi_1c20178680d80c71"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-vertices-vertex"></a>
### Vertex coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Vertex coordinates as components or an array; w is the homogeneous coordinate. |
| `stream` | Extension vertex-stream index. |
| `nx`, `ny`, `nz`, `r`, `g`, `b`, `a`, `rc`, `c` | Normal and color in combined vertex-submission methods. |
| `mode`, `n` | Primitive mode, value count/type and vertex-blending parameters; weight is a blending weight. |

- [`image.gpu\glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/image.lm2#L6077)

  **Call shape [`glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/image.lm2#L6077):**

  ```lm2
  image.gpu\sdl\glClientActiveVertexStreamATI(input_stream)
  ```

  Source: [SDL_opengl_glext.h:6761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6761) · [LMX adapter: image.lm2:6072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6072) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_accf8bf85d2ce529).

  <a id="reading-method-capi_accf8bf85d2ce529"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7065)

  **Call shape [`glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7065):**

  ```lm2
  image.gpu\sdl\glColor3fVertex3fSUN(input_r input_g input_b input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13159) · [LMX adapter: image.lm2:7055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7055) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f9811abacd0ee505).

  <a id="reading-method-capi_f9811abacd0ee505"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47297)

  **Call shape [`glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47297):**

  ```lm2
  image.gpu\sdl\glColor3fVertex3fvSUN(input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13160) · [LMX adapter: image.lm2:47291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47291) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bfb3303d2c52023).

  <a id="reading-method-capi_1bfb3303d2c52023"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6984)

  **Call shape [`glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6984):**

  ```lm2
  image.gpu\sdl\glColor4fNormal3fVertex3fSUN(input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13163) · [LMX adapter: image.lm2:6970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6970) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_adaf3d799809e93a).

  <a id="reading-method-capi_adaf3d799809e93a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47273)

  **Call shape [`glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47273):**

  ```lm2
  image.gpu\sdl\glColor4fNormal3fVertex3fvSUN(input_c input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13164) · [LMX adapter: image.lm2:47266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47266) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7d6c8b07cd630d6).

  <a id="reading-method-capi_a7d6c8b07cd630d6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/image.lm2#L29874)

  **Call shape [`glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/image.lm2#L29874):**

  ```lm2
  image.gpu\sdl\glColor4ubVertex2fSUN(input_r input_g input_b input_a input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:13155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13155) · [LMX adapter: image.lm2:29863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29863) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_447bf5bab5af81ab).

  <a id="reading-method-capi_447bf5bab5af81ab"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45736)

  **Call shape [`glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45736):**

  ```lm2
  image.gpu\sdl\glColor4ubVertex2fvSUN(input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13156) · [LMX adapter: image.lm2:45729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45729) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5789595ac38beecd).

  <a id="reading-method-capi_5789595ac38beecd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L29891)

  **Call shape [`glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L29891):**

  ```lm2
  image.gpu\sdl\glColor4ubVertex3fSUN(input_r input_g input_b input_a input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13157) · [LMX adapter: image.lm2:29879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29879) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fdcbce86a23175e3).

  <a id="reading-method-capi_fdcbce86a23175e3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45742)

  **Call shape [`glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45742):**

  ```lm2
  image.gpu\sdl\glColor4ubVertex3fvSUN(input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13158) · [LMX adapter: image.lm2:45729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45729) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36559bd2096a4a7d).

  <a id="reading-method-capi_36559bd2096a4a7d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6966)

  **Call shape [`glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6966):**

  ```lm2
  image.gpu\sdl\glNormal3fVertex3fSUN(input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13161) · [LMX adapter: image.lm2:6956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6956)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b5fca7b7ee654cdd).

  <a id="reading-method-capi_b5fca7b7ee654cdd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47339)

  **Call shape [`glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47339):**

  ```lm2
  image.gpu\sdl\glNormal3fVertex3fvSUN(input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13162) · [LMX adapter: image.lm2:47333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47333) · [gl.xml:19738](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9ff74c8dc6dcdbe).

  <a id="reading-method-capi_c9ff74c8dc6dcdbe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProvokingVertex`](../../docs/core_catalog/bindings/image.lm2#L5768)

  **Call shape [`glProvokingVertex`](../../docs/core_catalog/bindings/image.lm2#L5768):**

  ```lm2
  image.gpu\sdl\glProvokingVertex(input_mode)
  ```

  Source: [SDL_opengl_glext.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1773) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5727) · [glProvokingVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProvokingVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_736b37e5097d07ac).

  <a id="reading-method-capi_736b37e5097d07ac"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProvokingVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L5773)

  **Call shape [`glProvokingVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L5773):**

  ```lm2
  image.gpu\sdl\glProvokingVertexEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:8307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8307) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5727) · [glProvokingVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProvokingVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c504707a6d72753a).

  <a id="reading-method-capi_c504707a6d72753a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35242)

  **Call shape [`glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35242):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor3fVertex3fSUN(input_rc input_r input_g input_b input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13183) · [LMX adapter: image.lm2:35230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35230) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc3cf8186bfdcd73).

  <a id="reading-method-capi_fc3cf8186bfdcd73"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45785)

  **Call shape [`glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45785):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor3fVertex3fvSUN(input_rc input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13184) · [LMX adapter: image.lm2:45777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45777) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b900ad2f5b808287).

  <a id="reading-method-capi_b900ad2f5b808287"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35286)

  **Call shape [`glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35286):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor4fNormal3fVertex3fSUN(input_rc input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13187) · [LMX adapter: image.lm2:35270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35270) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfeee3a1962ee87e).

  <a id="reading-method-capi_bfeee3a1962ee87e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45838)

  **Call shape [`glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45838):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor4fNormal3fVertex3fvSUN(input_rc input_c input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13188) · [LMX adapter: image.lm2:45829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45829) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c3c6028eb58308d).

  <a id="reading-method-capi_6c3c6028eb58308d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L40138)

  **Call shape [`glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L40138):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor4ubVertex3fSUN(input_rc input_r input_g input_b input_a input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13181) · [LMX adapter: image.lm2:40124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40124) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b7111bc26a07bd4).

  <a id="reading-method-capi_6b7111bc26a07bd4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45865)

  **Call shape [`glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45865):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor4ubVertex3fvSUN(input_rc input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13182) · [LMX adapter: image.lm2:45856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45856) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4525aff478449b37).

  <a id="reading-method-capi_4525aff478449b37"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35226)

  **Call shape [`glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35226):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiNormal3fVertex3fSUN(input_rc input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13185) · [LMX adapter: image.lm2:35214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35214) · [gl.xml:22676](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22676)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb3789c39555ece9).

  <a id="reading-method-capi_cb3789c39555ece9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45797)

  **Call shape [`glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45797):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiNormal3fVertex3fvSUN(input_rc input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13186) · [LMX adapter: image.lm2:45789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45789) · [gl.xml:22686](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22686)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c93efc599aed336c).

  <a id="reading-method-capi_c93efc599aed336c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35111)

  **Call shape [`glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35111):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiVertex3fSUN(input_rc input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13179) · [LMX adapter: image.lm2:35102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35102) · [gl.xml:22754](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22754)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c40dfe387f115ea1).

  <a id="reading-method-capi_c40dfe387f115ea1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45772)

  **Call shape [`glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45772):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiVertex3fvSUN(input_rc input_v)
  ```

  Source: [SDL_opengl_glext.h:13180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13180) · [LMX adapter: image.lm2:45765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45765) · [gl.xml:22761](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22761)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7da00dccb0b96fa7).

  <a id="reading-method-capi_7da00dccb0b96fa7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2bOES`](../../docs/core_catalog/bindings/image.lm2#L4972)

  **Call shape [`glVertex2bOES`](../../docs/core_catalog/bindings/image.lm2#L4972):**

  ```lm2
  image.gpu\sdl\glVertex2bOES(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5394) · [LMX adapter: image.lm2:4966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4966)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ea58ae82cb352ca).

  <a id="reading-method-capi_1ea58ae82cb352ca"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2bvOES`](../../docs/core_catalog/bindings/image.lm2#L46810)

  **Call shape [`glVertex2bvOES`](../../docs/core_catalog/bindings/image.lm2#L46810):**

  ```lm2
  image.gpu\sdl\glVertex2bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5395) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46784) · [gl.xml:26825](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26825)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdc44ed6b504b285).

  <a id="reading-method-capi_cdc44ed6b504b285"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2d`](../../docs/core_catalog/bindings/image.lm2#L5359)

  **Call shape [`glVertex2d`](../../docs/core_catalog/bindings/image.lm2#L5359):**

  ```lm2
  image.gpu\sdl\glVertex2d(input_x input_y)
  ```

  Source: [SDL_opengl.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-973) · [LMX adapter: image.lm2:5345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5345) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86eee33f29c9ab74).

  <a id="reading-method-capi_86eee33f29c9ab74"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2dv`](../../docs/core_catalog/bindings/image.lm2#L47105)

  **Call shape [`glVertex2dv`](../../docs/core_catalog/bindings/image.lm2#L47105):**

  ```lm2
  image.gpu\sdl\glVertex2dv(input_v)
  ```

  Source: [SDL_opengl.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-988) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47039) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17570399836d4525).

  <a id="reading-method-capi_17570399836d4525"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2f`](../../docs/core_catalog/bindings/image.lm2#L7377)

  **Call shape [`glVertex2f`](../../docs/core_catalog/bindings/image.lm2#L7377):**

  ```lm2
  image.gpu\sdl\glVertex2f(input_x input_y)
  ```

  Source: [SDL_opengl.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-974) · [LMX adapter: image.lm2:7363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7363) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d779d0c41bfed72f).

  <a id="reading-method-capi_d779d0c41bfed72f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2fv`](../../docs/core_catalog/bindings/image.lm2#L47558)

  **Call shape [`glVertex2fv`](../../docs/core_catalog/bindings/image.lm2#L47558):**

  ```lm2
  image.gpu\sdl\glVertex2fv(input_v)
  ```

  Source: [SDL_opengl.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-989) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47492) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50006defa337b7d6).

  <a id="reading-method-capi_50006defa337b7d6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2hNV`](../../docs/core_catalog/bindings/image.lm2#L7585)

  **Call shape [`glVertex2hNV`](../../docs/core_catalog/bindings/image.lm2#L7585):**

  ```lm2
  image.gpu\sdl\glVertex2hNV(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:10585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10585) · [LMX adapter: image.lm2:7579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7579)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e956dfb262302351).

  <a id="reading-method-capi_e956dfb262302351"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2hvNV`](../../docs/core_catalog/bindings/image.lm2#L47638)

  **Call shape [`glVertex2hvNV`](../../docs/core_catalog/bindings/image.lm2#L47638):**

  ```lm2
  image.gpu\sdl\glVertex2hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10586) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2780e4509ef81b7).

  <a id="reading-method-capi_c2780e4509ef81b7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2i`](../../docs/core_catalog/bindings/image.lm2#L8030)

  **Call shape [`glVertex2i`](../../docs/core_catalog/bindings/image.lm2#L8030):**

  ```lm2
  image.gpu\sdl\glVertex2i(input_x input_y)
  ```

  Source: [SDL_opengl.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-975) · [LMX adapter: image.lm2:8016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8016) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a14aeeb9f79d1e66).

  <a id="reading-method-capi_a14aeeb9f79d1e66"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2iv`](../../docs/core_catalog/bindings/image.lm2#L47813)

  **Call shape [`glVertex2iv`](../../docs/core_catalog/bindings/image.lm2#L47813):**

  ```lm2
  image.gpu\sdl\glVertex2iv(input_v)
  ```

  Source: [SDL_opengl.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-990) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47747) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38d636274f5094c9).

  <a id="reading-method-capi_38d636274f5094c9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2s`](../../docs/core_catalog/bindings/image.lm2#L8330)

  **Call shape [`glVertex2s`](../../docs/core_catalog/bindings/image.lm2#L8330):**

  ```lm2
  image.gpu\sdl\glVertex2s(input_x input_y)
  ```

  Source: [SDL_opengl.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-976) · [LMX adapter: image.lm2:8316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8316) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b4bbcee0de94207).

  <a id="reading-method-capi_1b4bbcee0de94207"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2sv`](../../docs/core_catalog/bindings/image.lm2#L47981)

  **Call shape [`glVertex2sv`](../../docs/core_catalog/bindings/image.lm2#L47981):**

  ```lm2
  image.gpu\sdl\glVertex2sv(input_v)
  ```

  Source: [SDL_opengl.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-991) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47915) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b7ecfcd769239d6).

  <a id="reading-method-capi_2b7ecfcd769239d6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2xOES`](../../docs/core_catalog/bindings/image.lm2#L6635)

  **Call shape [`glVertex2xOES`](../../docs/core_catalog/bindings/image.lm2#L6635):**

  ```lm2
  image.gpu\sdl\glVertex2xOES(input_x)
  ```

  <a id="worked-capi_8621fba28d09bb72"></a>
  **LMX example · `glVertex2xOES`**

  Count calls to `glVertex2xOES` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glVertex2xOES(x)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:5622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5622) · [LMX adapter: image.lm2:6630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6630)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8621fba28d09bb72).

  <a id="reading-method-capi_8621fba28d09bb72"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47205)

  **Call shape [`glVertex2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47205):**

  ```lm2
  image.gpu\sdl\glVertex2xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5623) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47145) · [gl.xml:26888](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26888)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a8fbf9d4a432792).

  <a id="reading-method-capi_1a8fbf9d4a432792"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3bOES`](../../docs/core_catalog/bindings/image.lm2#L4983)

  **Call shape [`glVertex3bOES`](../../docs/core_catalog/bindings/image.lm2#L4983):**

  ```lm2
  image.gpu\sdl\glVertex3bOES(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5396) · [LMX adapter: image.lm2:4976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4976)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c2328c9c967c483).

  <a id="reading-method-capi_9c2328c9c967c483"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3bvOES`](../../docs/core_catalog/bindings/image.lm2#L46816)

  **Call shape [`glVertex3bvOES`](../../docs/core_catalog/bindings/image.lm2#L46816):**

  ```lm2
  image.gpu\sdl\glVertex3bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5397) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46784) · [gl.xml:26898](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_686c9c41dd616a83).

  <a id="reading-method-capi_686c9c41dd616a83"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3d`](../../docs/core_catalog/bindings/image.lm2#L5419)

  **Call shape [`glVertex3d`](../../docs/core_catalog/bindings/image.lm2#L5419):**

  ```lm2
  image.gpu\sdl\glVertex3d(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-978) · [LMX adapter: image.lm2:5388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5388) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8023d23b9689d67).

  <a id="reading-method-capi_e8023d23b9689d67"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3dv`](../../docs/core_catalog/bindings/image.lm2#L47111)

  **Call shape [`glVertex3dv`](../../docs/core_catalog/bindings/image.lm2#L47111):**

  ```lm2
  image.gpu\sdl\glVertex3dv(input_v)
  ```

  Source: [SDL_opengl.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-993) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47039) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c527b2539feb3891).

  <a id="reading-method-capi_c527b2539feb3891"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3f`](../../docs/core_catalog/bindings/image.lm2#L7437)

  **Call shape [`glVertex3f`](../../docs/core_catalog/bindings/image.lm2#L7437):**

  ```lm2
  image.gpu\sdl\glVertex3f(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-979) · [LMX adapter: image.lm2:7406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7406) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a7b2f6a1ca5740a).

  <a id="reading-method-capi_0a7b2f6a1ca5740a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3fv`](../../docs/core_catalog/bindings/image.lm2#L47564)

  **Call shape [`glVertex3fv`](../../docs/core_catalog/bindings/image.lm2#L47564):**

  ```lm2
  image.gpu\sdl\glVertex3fv(input_v)
  ```

  Source: [SDL_opengl.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-994) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47492) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90dbd1affde6f853).

  <a id="reading-method-capi_90dbd1affde6f853"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3hNV`](../../docs/core_catalog/bindings/image.lm2#L7596)

  **Call shape [`glVertex3hNV`](../../docs/core_catalog/bindings/image.lm2#L7596):**

  ```lm2
  image.gpu\sdl\glVertex3hNV(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:10587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10587) · [LMX adapter: image.lm2:7589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7589)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6517e786b7304864).

  <a id="reading-method-capi_6517e786b7304864"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47643)

  **Call shape [`glVertex3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47643):**

  ```lm2
  image.gpu\sdl\glVertex3hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10588) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04ff770ec9051240).

  <a id="reading-method-capi_04ff770ec9051240"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3i`](../../docs/core_catalog/bindings/image.lm2#L8076)

  **Call shape [`glVertex3i`](../../docs/core_catalog/bindings/image.lm2#L8076):**

  ```lm2
  image.gpu\sdl\glVertex3i(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-980) · [LMX adapter: image.lm2:8059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8059) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e6afe6aaf885d91).

  <a id="reading-method-capi_6e6afe6aaf885d91"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3iv`](../../docs/core_catalog/bindings/image.lm2#L47819)

  **Call shape [`glVertex3iv`](../../docs/core_catalog/bindings/image.lm2#L47819):**

  ```lm2
  image.gpu\sdl\glVertex3iv(input_v)
  ```

  Source: [SDL_opengl.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-995) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47747) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_575523ba2ee8eb8c).

  <a id="reading-method-capi_575523ba2ee8eb8c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3s`](../../docs/core_catalog/bindings/image.lm2#L8376)

  **Call shape [`glVertex3s`](../../docs/core_catalog/bindings/image.lm2#L8376):**

  ```lm2
  image.gpu\sdl\glVertex3s(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-981) · [LMX adapter: image.lm2:8359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8359) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c48454505699824).

  <a id="reading-method-capi_0c48454505699824"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3sv`](../../docs/core_catalog/bindings/image.lm2#L47987)

  **Call shape [`glVertex3sv`](../../docs/core_catalog/bindings/image.lm2#L47987):**

  ```lm2
  image.gpu\sdl\glVertex3sv(input_v)
  ```

  Source: [SDL_opengl.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-996) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47915) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f587a7c3fd20854d).

  <a id="reading-method-capi_f587a7c3fd20854d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3xOES`](../../docs/core_catalog/bindings/image.lm2#L6661)

  **Call shape [`glVertex3xOES`](../../docs/core_catalog/bindings/image.lm2#L6661):**

  ```lm2
  image.gpu\sdl\glVertex3xOES(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5624) · [LMX adapter: image.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6649)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9db4c6ef481af5c5).

  <a id="reading-method-capi_9db4c6ef481af5c5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47211)

  **Call shape [`glVertex3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47211):**

  ```lm2
  image.gpu\sdl\glVertex3xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5625) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47145) · [gl.xml:26967](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26967)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_765f992981e53ddc).

  <a id="reading-method-capi_765f992981e53ddc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4bOES`](../../docs/core_catalog/bindings/image.lm2#L4995)

  **Call shape [`glVertex4bOES`](../../docs/core_catalog/bindings/image.lm2#L4995):**

  ```lm2
  image.gpu\sdl\glVertex4bOES(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5398) · [LMX adapter: image.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_460b2218c3e824e4).

  <a id="reading-method-capi_460b2218c3e824e4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4bvOES`](../../docs/core_catalog/bindings/image.lm2#L46822)

  **Call shape [`glVertex4bvOES`](../../docs/core_catalog/bindings/image.lm2#L46822):**

  ```lm2
  image.gpu\sdl\glVertex4bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5399) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46784) · [gl.xml:26978](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26978)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_18ada81599f7df24).

  <a id="reading-method-capi_18ada81599f7df24"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4d`](../../docs/core_catalog/bindings/image.lm2#L5455)

  **Call shape [`glVertex4d`](../../docs/core_catalog/bindings/image.lm2#L5455):**

  ```lm2
  image.gpu\sdl\glVertex4d(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-983) · [LMX adapter: image.lm2:5435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5435) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_354d7b773bdec625).

  <a id="reading-method-capi_354d7b773bdec625"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4dv`](../../docs/core_catalog/bindings/image.lm2#L47117)

  **Call shape [`glVertex4dv`](../../docs/core_catalog/bindings/image.lm2#L47117):**

  ```lm2
  image.gpu\sdl\glVertex4dv(input_v)
  ```

  Source: [SDL_opengl.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-998) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47039) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bd97d294e68e940).

  <a id="reading-method-capi_6bd97d294e68e940"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4f`](../../docs/core_catalog/bindings/image.lm2#L7473)

  **Call shape [`glVertex4f`](../../docs/core_catalog/bindings/image.lm2#L7473):**

  ```lm2
  image.gpu\sdl\glVertex4f(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-984) · [LMX adapter: image.lm2:7453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7453) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d148d56a7dd87859).

  <a id="reading-method-capi_d148d56a7dd87859"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4fv`](../../docs/core_catalog/bindings/image.lm2#L47570)

  **Call shape [`glVertex4fv`](../../docs/core_catalog/bindings/image.lm2#L47570):**

  ```lm2
  image.gpu\sdl\glVertex4fv(input_v)
  ```

  Source: [SDL_opengl.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-999) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47492) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1b1677e1abede90).

  <a id="reading-method-capi_d1b1677e1abede90"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4hNV`](../../docs/core_catalog/bindings/image.lm2#L7608)

  **Call shape [`glVertex4hNV`](../../docs/core_catalog/bindings/image.lm2#L7608):**

  ```lm2
  image.gpu\sdl\glVertex4hNV(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10589) · [LMX adapter: image.lm2:7600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7600)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de65cd3219ce1a3c).

  <a id="reading-method-capi_de65cd3219ce1a3c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47648)

  **Call shape [`glVertex4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47648):**

  ```lm2
  image.gpu\sdl\glVertex4hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10590) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c91aa1d4d0bfdec).

  <a id="reading-method-capi_5c91aa1d4d0bfdec"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4i`](../../docs/core_catalog/bindings/image.lm2#L8112)

  **Call shape [`glVertex4i`](../../docs/core_catalog/bindings/image.lm2#L8112):**

  ```lm2
  image.gpu\sdl\glVertex4i(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-985) · [LMX adapter: image.lm2:8092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8092) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3fad7b4f4e49712).

  <a id="reading-method-capi_b3fad7b4f4e49712"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4iv`](../../docs/core_catalog/bindings/image.lm2#L47825)

  **Call shape [`glVertex4iv`](../../docs/core_catalog/bindings/image.lm2#L47825):**

  ```lm2
  image.gpu\sdl\glVertex4iv(input_v)
  ```

  Source: [SDL_opengl.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1000) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47747) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46ad88673a0b9a21).

  <a id="reading-method-capi_46ad88673a0b9a21"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4s`](../../docs/core_catalog/bindings/image.lm2#L8412)

  **Call shape [`glVertex4s`](../../docs/core_catalog/bindings/image.lm2#L8412):**

  ```lm2
  image.gpu\sdl\glVertex4s(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-986) · [LMX adapter: image.lm2:8392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8392) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84b03d064834acf3).

  <a id="reading-method-capi_84b03d064834acf3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4sv`](../../docs/core_catalog/bindings/image.lm2#L47993)

  **Call shape [`glVertex4sv`](../../docs/core_catalog/bindings/image.lm2#L47993):**

  ```lm2
  image.gpu\sdl\glVertex4sv(input_v)
  ```

  Source: [SDL_opengl.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1001) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47915) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e2254eba757fbd0).

  <a id="reading-method-capi_4e2254eba757fbd0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4xOES`](../../docs/core_catalog/bindings/image.lm2#L6693)

  **Call shape [`glVertex4xOES`](../../docs/core_catalog/bindings/image.lm2#L6693):**

  ```lm2
  image.gpu\sdl\glVertex4xOES(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5626) · [LMX adapter: image.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6665)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de10bff65ea26cc1).

  <a id="reading-method-capi_de10bff65ea26cc1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glVertex4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47217)

  **Call shape [`glVertex4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47217):**

  ```lm2
  image.gpu\sdl\glVertex4xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5627) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47145) · [gl.xml:27053](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27053)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9affc282caf0530).

  <a id="reading-method-capi_c9affc282caf0530"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-vertices-directions"></a>
### Normals and binormals

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `nx`, `ny`, `nz`, `bx`, `by`, `bz`, `v`, `coords` | Normal/binormal components or a three-component array. |
| `stream`, `type` | Vertex-stream index and component representation. |

- [`image.gpu\glBinormal3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4844)

  **Call shape [`glBinormal3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4844):**

  ```lm2
  image.gpu\sdl\glBinormal3bEXT(input_bx input_by input_bz)
  ```

  Source: [SDL_opengl_glext.h:7012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7012) · [LMX adapter: image.lm2:4837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4837)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfb5a4dcaef1e103).

  <a id="reading-method-capi_bfb5a4dcaef1e103"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBinormal3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L46831)

  **Call shape [`glBinormal3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L46831):**

  ```lm2
  image.gpu\sdl\glBinormal3bvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7013) · [LMX adapter: image.lm2:46826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46826)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_050570eb1e1e0652).

  <a id="reading-method-capi_050570eb1e1e0652"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBinormal3dEXT`](../../docs/core_catalog/bindings/image.lm2#L5096)

  **Call shape [`glBinormal3dEXT`](../../docs/core_catalog/bindings/image.lm2#L5096):**

  ```lm2
  image.gpu\sdl\glBinormal3dEXT(input_bx input_by input_bz)
  ```

  Source: [SDL_opengl_glext.h:7014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7014) · [LMX adapter: image.lm2:5089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5089) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0cb2ea0d2d0564a7).

  <a id="reading-method-capi_0cb2ea0d2d0564a7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBinormal3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L46979)

  **Call shape [`glBinormal3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L46979):**

  ```lm2
  image.gpu\sdl\glBinormal3dvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7015) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46974) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9585e37e08a7e254).

  <a id="reading-method-capi_9585e37e08a7e254"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBinormal3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6729)

  **Call shape [`glBinormal3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6729):**

  ```lm2
  image.gpu\sdl\glBinormal3fEXT(input_bx input_by input_bz)
  ```

  Source: [SDL_opengl_glext.h:7016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7016) · [LMX adapter: image.lm2:6722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6722) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d142182b9db01f7c).

  <a id="reading-method-capi_d142182b9db01f7c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBinormal3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47432)

  **Call shape [`glBinormal3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47432):**

  ```lm2
  image.gpu\sdl\glBinormal3fvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7017) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47427) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79fb38593a1a23d8).

  <a id="reading-method-capi_79fb38593a1a23d8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBinormal3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7678)

  **Call shape [`glBinormal3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7678):**

  ```lm2
  image.gpu\sdl\glBinormal3iEXT(input_bx input_by input_bz)
  ```

  Source: [SDL_opengl_glext.h:7018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7018) · [LMX adapter: image.lm2:7671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7671)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8232872c0504ec4e).

  <a id="reading-method-capi_8232872c0504ec4e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBinormal3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L47687)

  **Call shape [`glBinormal3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L47687):**

  ```lm2
  image.gpu\sdl\glBinormal3ivEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7019) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47682)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ea4a3e518f033ea).

  <a id="reading-method-capi_7ea4a3e518f033ea"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBinormal3sEXT`](../../docs/core_catalog/bindings/image.lm2#L8140)

  **Call shape [`glBinormal3sEXT`](../../docs/core_catalog/bindings/image.lm2#L8140):**

  ```lm2
  image.gpu\sdl\glBinormal3sEXT(input_bx input_by input_bz)
  ```

  Source: [SDL_opengl_glext.h:7020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7020) · [LMX adapter: image.lm2:8133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_000fd408fafc5464).

  <a id="reading-method-capi_000fd408fafc5464"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBinormal3svEXT`](../../docs/core_catalog/bindings/image.lm2#L47855)

  **Call shape [`glBinormal3svEXT`](../../docs/core_catalog/bindings/image.lm2#L47855):**

  ```lm2
  image.gpu\sdl\glBinormal3svEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7021) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47850)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1fc20f993138be84).

  <a id="reading-method-capi_1fc20f993138be84"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3b`](../../docs/core_catalog/bindings/image.lm2#L4867)

  **Call shape [`glNormal3b`](../../docs/core_catalog/bindings/image.lm2#L4867):**

  ```lm2
  image.gpu\sdl\glNormal3b(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1004) · [LMX adapter: image.lm2:4857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4857) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a719012aa2d85eec).

  <a id="reading-method-capi_a719012aa2d85eec"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3bv`](../../docs/core_catalog/bindings/image.lm2#L46868)

  **Call shape [`glNormal3bv`](../../docs/core_catalog/bindings/image.lm2#L46868):**

  ```lm2
  image.gpu\sdl\glNormal3bv(input_v)
  ```

  <a id="worked-capi_96a767b6a14e4d42"></a>
  **LMX example · `glNormal3bv`**

  Count calls to `glNormal3bv` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glNormal3bv(v)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1010) · [LMX adapter: image.lm2:46850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46850) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96a767b6a14e4d42).

  <a id="reading-method-capi_96a767b6a14e4d42"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3d`](../../docs/core_catalog/bindings/image.lm2#L5180)

  **Call shape [`glNormal3d`](../../docs/core_catalog/bindings/image.lm2#L5180):**

  ```lm2
  image.gpu\sdl\glNormal3d(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1005) · [LMX adapter: image.lm2:5170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5170) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_524e981e4912cc96).

  <a id="reading-method-capi_524e981e4912cc96"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3dv`](../../docs/core_catalog/bindings/image.lm2#L47057)

  **Call shape [`glNormal3dv`](../../docs/core_catalog/bindings/image.lm2#L47057):**

  ```lm2
  image.gpu\sdl\glNormal3dv(input_v)
  ```

  Source: [SDL_opengl.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1011) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47039) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c925ec49b34bfec2).

  <a id="reading-method-capi_c925ec49b34bfec2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3f`](../../docs/core_catalog/bindings/image.lm2#L6952)

  **Call shape [`glNormal3f`](../../docs/core_catalog/bindings/image.lm2#L6952):**

  ```lm2
  image.gpu\sdl\glNormal3f(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1006) · [LMX adapter: image.lm2:6942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6942) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c7ec99452e26bc1).

  <a id="reading-method-capi_3c7ec99452e26bc1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3fv`](../../docs/core_catalog/bindings/image.lm2#L47510)

  **Call shape [`glNormal3fv`](../../docs/core_catalog/bindings/image.lm2#L47510):**

  ```lm2
  image.gpu\sdl\glNormal3fv(input_v)
  ```

  Source: [SDL_opengl.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1012) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47492) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3fc28f037e078ba).

  <a id="reading-method-capi_b3fc28f037e078ba"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3hNV`](../../docs/core_catalog/bindings/image.lm2#L7494)

  **Call shape [`glNormal3hNV`](../../docs/core_catalog/bindings/image.lm2#L7494):**

  ```lm2
  image.gpu\sdl\glNormal3hNV(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:10591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10591) · [LMX adapter: image.lm2:7487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7487)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28a677d489720076).

  <a id="reading-method-capi_28a677d489720076"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47608)

  **Call shape [`glNormal3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47608):**

  ```lm2
  image.gpu\sdl\glNormal3hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10592) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_022b4a038fa01691).

  <a id="reading-method-capi_022b4a038fa01691"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3i`](../../docs/core_catalog/bindings/image.lm2#L7856)

  **Call shape [`glNormal3i`](../../docs/core_catalog/bindings/image.lm2#L7856):**

  ```lm2
  image.gpu\sdl\glNormal3i(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1007) · [LMX adapter: image.lm2:7846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7846) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_177ba768242f5baa).

  <a id="reading-method-capi_177ba768242f5baa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3iv`](../../docs/core_catalog/bindings/image.lm2#L47765)

  **Call shape [`glNormal3iv`](../../docs/core_catalog/bindings/image.lm2#L47765):**

  ```lm2
  image.gpu\sdl\glNormal3iv(input_v)
  ```

  Source: [SDL_opengl.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1013) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47747) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5de6e68fc8e1f2bc).

  <a id="reading-method-capi_5de6e68fc8e1f2bc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3s`](../../docs/core_catalog/bindings/image.lm2#L8173)

  **Call shape [`glNormal3s`](../../docs/core_catalog/bindings/image.lm2#L8173):**

  ```lm2
  image.gpu\sdl\glNormal3s(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1008) · [LMX adapter: image.lm2:8163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8163) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14cedbbd7bd731c1).

  <a id="reading-method-capi_14cedbbd7bd731c1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3sv`](../../docs/core_catalog/bindings/image.lm2#L47933)

  **Call shape [`glNormal3sv`](../../docs/core_catalog/bindings/image.lm2#L47933):**

  ```lm2
  image.gpu\sdl\glNormal3sv(input_v)
  ```

  Source: [SDL_opengl.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1014) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47915) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19ecdb7f2b32d2e5).

  <a id="reading-method-capi_19ecdb7f2b32d2e5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3xOES`](../../docs/core_catalog/bindings/image.lm2#L6467)

  **Call shape [`glNormal3xOES`](../../docs/core_catalog/bindings/image.lm2#L6467):**

  ```lm2
  image.gpu\sdl\glNormal3xOES(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5548) · [LMX adapter: image.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6460)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c77ad4339452bb23).

  <a id="reading-method-capi_c77ad4339452bb23"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormal3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47161)

  **Call shape [`glNormal3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47161):**

  ```lm2
  image.gpu\sdl\glNormal3xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5597) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47145) · [gl.xml:19796](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19796)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ad7a4df8ec23368).

  <a id="reading-method-capi_6ad7a4df8ec23368"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalP3ui`](../../docs/core_catalog/bindings/image.lm2#L22574)

  **Call shape [`glNormalP3ui`](../../docs/core_catalog/bindings/image.lm2#L22574):**

  ```lm2
  image.gpu\sdl\glNormalP3ui(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1918) · [LMX adapter: image.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22567) · [gl.xml:19805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_064ddce4212ed897).

  <a id="reading-method-capi_064ddce4212ed897"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25946)

  **Call shape [`glNormalP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25946):**

  ```lm2
  image.gpu\sdl\glNormalP3uiv(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1919) · [LMX adapter: image.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25939) · [gl.xml:19810](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_314dd3e8d700a6ed).

  <a id="reading-method-capi_314dd3e8d700a6ed"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalStream3bATI`](../../docs/core_catalog/bindings/image.lm2#L12349)

  **Call shape [`glNormalStream3bATI`](../../docs/core_catalog/bindings/image.lm2#L12349):**

  ```lm2
  image.gpu\sdl\glNormalStream3bATI(input_stream input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:6751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6751) · [LMX adapter: image.lm2:12340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12340) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1de302b658ad537e).

  <a id="reading-method-capi_1de302b658ad537e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalStream3bvATI`](../../docs/core_catalog/bindings/image.lm2#L24882)

  **Call shape [`glNormalStream3bvATI`](../../docs/core_catalog/bindings/image.lm2#L24882):**

  ```lm2
  image.gpu\sdl\glNormalStream3bvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6752) · [LMX adapter: image.lm2:24875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24875) · [gl.xml:19847](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19847)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d697390d08db013d).

  <a id="reading-method-capi_d697390d08db013d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L12524)

  **Call shape [`glNormalStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L12524):**

  ```lm2
  image.gpu\sdl\glNormalStream3dATI(input_stream input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:6759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6759) · [LMX adapter: image.lm2:12515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12515) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab3821812e871146).

  <a id="reading-method-capi_ab3821812e871146"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L24977)

  **Call shape [`glNormalStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L24977):**

  ```lm2
  image.gpu\sdl\glNormalStream3dvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6760) · [LMX adapter: image.lm2:24970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24970) · [gl.xml:19859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_663e8a8790ab528d).

  <a id="reading-method-capi_663e8a8790ab528d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L17830)

  **Call shape [`glNormalStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L17830):**

  ```lm2
  image.gpu\sdl\glNormalStream3fATI(input_stream input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:6757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6757) · [LMX adapter: image.lm2:17821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17821) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81250e48ab042c21).

  <a id="reading-method-capi_81250e48ab042c21"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L25345)

  **Call shape [`glNormalStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L25345):**

  ```lm2
  image.gpu\sdl\glNormalStream3fvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6758) · [LMX adapter: image.lm2:25338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25338) · [gl.xml:19871](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19871)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0284ef9d9e692e7b).

  <a id="reading-method-capi_0284ef9d9e692e7b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L18971)

  **Call shape [`glNormalStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L18971):**

  ```lm2
  image.gpu\sdl\glNormalStream3iATI(input_stream input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:6755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6755) · [LMX adapter: image.lm2:18962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18962) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f14c4b1b20f72aae).

  <a id="reading-method-capi_f14c4b1b20f72aae"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L25564)

  **Call shape [`glNormalStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L25564):**

  ```lm2
  image.gpu\sdl\glNormalStream3ivATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6756) · [LMX adapter: image.lm2:25557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25557) · [gl.xml:19883](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19883)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c9d5bc5954c5cf3).

  <a id="reading-method-capi_6c9d5bc5954c5cf3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L20580)

  **Call shape [`glNormalStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L20580):**

  ```lm2
  image.gpu\sdl\glNormalStream3sATI(input_stream input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:6753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6753) · [LMX adapter: image.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20571) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dbbe327538d5a5f).

  <a id="reading-method-capi_1dbbe327538d5a5f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNormalStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L25720)

  **Call shape [`glNormalStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L25720):**

  ```lm2
  image.gpu\sdl\glNormalStream3svATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6754) · [LMX adapter: image.lm2:25713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25713) · [gl.xml:19895](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19895)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2715053ffa13a2d).

  <a id="reading-method-capi_b2715053ffa13a2d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-vertices-indices"></a>
### Color indices

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c` | Current vertex color index. |
| `component`, `face`, `func`, `mask`, `mode`, `ref` | Component/face selector, index comparison function, mask and reference value. |

- [`image.gpu\glIndexFuncEXT`](../../docs/core_catalog/bindings/image.lm2#L12389)

  **Call shape [`glIndexFuncEXT`](../../docs/core_catalog/bindings/image.lm2#L12389):**

  ```lm2
  image.gpu\sdl\glIndexFuncEXT(input_func input_ref)
  ```

  Source: [SDL_opengl_glext.h:8001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8001) · [LMX adapter: image.lm2:12382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12382) · [gl.xml:16678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16678)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e73f05391a5a46d8).

  <a id="reading-method-capi_e73f05391a5a46d8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexMask`](../../docs/core_catalog/bindings/image.lm2#L9232)

  **Call shape [`glIndexMask`](../../docs/core_catalog/bindings/image.lm2#L9232):**

  ```lm2
  image.gpu\sdl\glIndexMask(input_mask)
  ```

  Source: [SDL_opengl.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-793) · [LMX adapter: image.lm2:9226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9226) · [glIndexMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndexMask.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fdfc921b88f3583).

  <a id="reading-method-capi_9fdfc921b88f3583"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L5546)

  **Call shape [`glIndexMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L5546):**

  ```lm2
  image.gpu\sdl\glIndexMaterialEXT(input_face input_mode)
  ```

  Source: [SDL_opengl_glext.h:8012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8012) · [LMX adapter: image.lm2:5534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5534) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d58142d4a37fefe0).

  <a id="reading-method-capi_d58142d4a37fefe0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexd`](../../docs/core_catalog/bindings/image.lm2#L5106)

  **Call shape [`glIndexd`](../../docs/core_catalog/bindings/image.lm2#L5106):**

  ```lm2
  image.gpu\sdl\glIndexd(input_c)
  ```

  Source: [SDL_opengl.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1017) · [LMX adapter: image.lm2:5100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5100) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f5b3fae20fd3b04).

  <a id="reading-method-capi_2f5b3fae20fd3b04"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexdv`](../../docs/core_catalog/bindings/image.lm2#L46889)

  **Call shape [`glIndexdv`](../../docs/core_catalog/bindings/image.lm2#L46889):**

  ```lm2
  image.gpu\sdl\glIndexdv(input_c)
  ```

  Source: [SDL_opengl.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1023) · [LMX adapter: image.lm2:46883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46883) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3281bb22f0bb9d86).

  <a id="reading-method-capi_3281bb22f0bb9d86"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexf`](../../docs/core_catalog/bindings/image.lm2#L6745)

  **Call shape [`glIndexf`](../../docs/core_catalog/bindings/image.lm2#L6745):**

  ```lm2
  image.gpu\sdl\glIndexf(input_c)
  ```

  Source: [SDL_opengl.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1018) · [LMX adapter: image.lm2:6733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6733) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b850335654305d22).

  <a id="reading-method-capi_b850335654305d22"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexfv`](../../docs/core_catalog/bindings/image.lm2#L47262)

  **Call shape [`glIndexfv`](../../docs/core_catalog/bindings/image.lm2#L47262):**

  ```lm2
  image.gpu\sdl\glIndexfv(input_c)
  ```

  Source: [SDL_opengl.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1024) · [LMX adapter: image.lm2:47256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47256) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ef03411a379211e).

  <a id="reading-method-capi_7ef03411a379211e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexi`](../../docs/core_catalog/bindings/image.lm2#L7687)

  **Call shape [`glIndexi`](../../docs/core_catalog/bindings/image.lm2#L7687):**

  ```lm2
  image.gpu\sdl\glIndexi(input_c)
  ```

  Source: [SDL_opengl.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1019) · [LMX adapter: image.lm2:7682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7682) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecb1bbd873de2380).

  <a id="reading-method-capi_ecb1bbd873de2380"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexiv`](../../docs/core_catalog/bindings/image.lm2#L47668)

  **Call shape [`glIndexiv`](../../docs/core_catalog/bindings/image.lm2#L47668):**

  ```lm2
  image.gpu\sdl\glIndexiv(input_c)
  ```

  Source: [SDL_opengl.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1025) · [LMX adapter: image.lm2:47662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47662) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_733c3326f1446e65).

  <a id="reading-method-capi_733c3326f1446e65"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexs`](../../docs/core_catalog/bindings/image.lm2#L8150)

  **Call shape [`glIndexs`](../../docs/core_catalog/bindings/image.lm2#L8150):**

  ```lm2
  image.gpu\sdl\glIndexs(input_c)
  ```

  Source: [SDL_opengl.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1020) · [LMX adapter: image.lm2:8144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8144) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_985a3c7838c6c83e).

  <a id="reading-method-capi_985a3c7838c6c83e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexsv`](../../docs/core_catalog/bindings/image.lm2#L47836)

  **Call shape [`glIndexsv`](../../docs/core_catalog/bindings/image.lm2#L47836):**

  ```lm2
  image.gpu\sdl\glIndexsv(input_c)
  ```

  Source: [SDL_opengl.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1026) · [LMX adapter: image.lm2:47830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47830) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b140cd54b4f394ad).

  <a id="reading-method-capi_b140cd54b4f394ad"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexub`](../../docs/core_catalog/bindings/image.lm2#L8494)

  1.1

  **Call shape [`glIndexub`](../../docs/core_catalog/bindings/image.lm2#L8494):**

  ```lm2
  image.gpu\sdl\glIndexub(input_c)
  ```

  <a id="worked-capi_83d6a596eb68b2f8"></a>
  **LMX example · `glIndexub`**

  Count calls to `glIndexub` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glIndexub(c)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1021) · [LMX adapter: image.lm2:8487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8487) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83d6a596eb68b2f8).

  <a id="reading-method-capi_83d6a596eb68b2f8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexubv`](../../docs/core_catalog/bindings/image.lm2#L48005)

  1.1

  **Call shape [`glIndexubv`](../../docs/core_catalog/bindings/image.lm2#L48005):**

  ```lm2
  image.gpu\sdl\glIndexubv(input_c)
  ```

  Source: [SDL_opengl.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1027) · [LMX adapter: image.lm2:47998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47998) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a41174ee4442cf97).

  <a id="reading-method-capi_a41174ee4442cf97"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexxOES`](../../docs/core_catalog/bindings/image.lm2#L6403)

  **Call shape [`glIndexxOES`](../../docs/core_catalog/bindings/image.lm2#L6403):**

  ```lm2
  image.gpu\sdl\glIndexxOES(input_component)
  ```

  Source: [SDL_opengl_glext.h:5582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5582) · [LMX adapter: image.lm2:6398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6398) · [gl.xml:16763](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd0849eaeaffa038).

  <a id="reading-method-capi_bd0849eaeaffa038"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIndexxvOES`](../../docs/core_catalog/bindings/image.lm2#L47127)

  **Call shape [`glIndexxvOES`](../../docs/core_catalog/bindings/image.lm2#L47127):**

  ```lm2
  image.gpu\sdl\glIndexxvOES(input_component)
  ```

  Source: [SDL_opengl_glext.h:5583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5583) · [LMX adapter: image.lm2:47122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47122) · [gl.xml:16767](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16767)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfc76f3a8cc45323).

  <a id="reading-method-capi_bfc76f3a8cc45323"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-vertices-primitive"></a>
### Primitive bounds and restart

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Index value separating primitives with primitive restart. |
| `flag`, `code` | Edge-boundary flag or cull-hint bit code. |
| `minX`, `minY`, `minZ`, `minW`, `maxX`, `maxY`, `maxZ`, `maxW` | Lower and upper primitive-volume bounds in homogeneous coordinates. |

- [`image.gpu\glEdgeFlag`](../../docs/core_catalog/bindings/image.lm2#L4786)

  **Call shape [`glEdgeFlag`](../../docs/core_catalog/bindings/image.lm2#L4786):**

  ```lm2
  image.gpu\sdl\glEdgeFlag(input_flag)
  ```

  <a id="worked-capi_80764261bf4716e8"></a>
  **LMX example · `glEdgeFlag`**

  Count calls to `glEdgeFlag` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glEdgeFlag(flag)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-821) · [LMX adapter: image.lm2:4774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4774) · [glEdgeFlag.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlag.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80764261bf4716e8).

  <a id="reading-method-capi_80764261bf4716e8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEdgeFlagv`](../../docs/core_catalog/bindings/image.lm2#L46779)

  **Call shape [`glEdgeFlagv`](../../docs/core_catalog/bindings/image.lm2#L46779):**

  ```lm2
  image.gpu\sdl\glEdgeFlagv(input_flag)
  ```

  Source: [SDL_opengl.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-823) · [LMX adapter: image.lm2:46773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46773) · [glEdgeFlag.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlag.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b78c99b8ce8315e).

  <a id="reading-method-capi_4b78c99b8ce8315e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/image.lm2#L6884)

  **Call shape [`glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/image.lm2#L6884):**

  ```lm2
  image.gpu\sdl\glPrimitiveBoundingBoxARB(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Source: [SDL_opengl_glext.h:3193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3193) · [LMX adapter: image.lm2:6864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6864) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2bf502a0631b4c5).

  <a id="reading-method-capi_c2bf502a0631b4c5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/image.lm2#L6908)

  **Call shape [`glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/image.lm2#L6908):**

  ```lm2
  image.gpu\sdl\glPrimitiveBoundingBoxEXT(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Source: [SDL_opengles2_gl2ext.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1712) · [LMX adapter: image.lm2:6888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6888) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a30d5b6ff0ff17cf).

  <a id="reading-method-capi_a30d5b6ff0ff17cf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/image.lm2#L6928)

  **Call shape [`glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/image.lm2#L6928):**

  ```lm2
  image.gpu\sdl\glPrimitiveBoundingBoxOES(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Source: [SDL_opengles2_gl2ext.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-445) · [LMX adapter: image.lm2:6888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6888) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09d39216e729b4a8).

  <a id="reading-method-capi_09d39216e729b4a8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/image.lm2#L9062)

  **Call shape [`glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/image.lm2#L9062):**

  ```lm2
  image.gpu\sdl\glPrimitiveRestartIndex(input_index)
  ```

  Source: [SDL_opengl_glext.h:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1668) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9037) · [glPrimitiveRestartIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPrimitiveRestartIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e18656d09f23a5ee).

  <a id="reading-method-capi_e18656d09f23a5ee"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/image.lm2#L9067)

  **Call shape [`glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/image.lm2#L9067):**

  ```lm2
  image.gpu\sdl\glPrimitiveRestartIndexNV(input_index)
  ```

  Source: [SDL_opengl_glext.h:11179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11179) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9037) · [gl.xml:20630](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20630)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52693cc02d8d8ac6).

  <a id="reading-method-capi_52693cc02d8d8ac6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPrimitiveRestartNV`](../../docs/core_catalog/bindings/image.lm2#L46131)

  **Call shape [`glPrimitiveRestartNV`](../../docs/core_catalog/bindings/image.lm2#L46131):**

  ```lm2
  image.gpu\sdl\glPrimitiveRestartNV()
  ```

  Source: [SDL_opengl_glext.h:11178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11178) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4baf1757b3242be8).

  <a id="reading-method-capi_4baf1757b3242be8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeubSUN`](../../docs/core_catalog/bindings/image.lm2#L8503)

  **Call shape [`glReplacementCodeubSUN`](../../docs/core_catalog/bindings/image.lm2#L8503):**

  ```lm2
  image.gpu\sdl\glReplacementCodeubSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13104) · [LMX adapter: image.lm2:8498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8498) · [gl.xml:22614](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eddd93aaefdce2f7).

  <a id="reading-method-capi_eddd93aaefdce2f7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/image.lm2#L48014)

  **Call shape [`glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/image.lm2#L48014):**

  ```lm2
  image.gpu\sdl\glReplacementCodeubvSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13107) · [LMX adapter: image.lm2:48009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48009) · [gl.xml:22618](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22618)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a30397f7483ad09c).

  <a id="reading-method-capi_a30397f7483ad09c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/image.lm2#L48064)

  **Call shape [`glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/image.lm2#L48064):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuivSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13105) · [LMX adapter: image.lm2:48059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48059) · [gl.xml:22766](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22766)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e20f950b7c79234b).

  <a id="reading-method-capi_e20f950b7c79234b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeusSUN`](../../docs/core_catalog/bindings/image.lm2#L9917)

  **Call shape [`glReplacementCodeusSUN`](../../docs/core_catalog/bindings/image.lm2#L9917):**

  ```lm2
  image.gpu\sdl\glReplacementCodeusSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13103) · [LMX adapter: image.lm2:9912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9912) · [gl.xml:22770](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22770)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94260e836963ae35).

  <a id="reading-method-capi_94260e836963ae35"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/image.lm2#L48104)

  **Call shape [`glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/image.lm2#L48104):**

  ```lm2
  image.gpu\sdl\glReplacementCodeusvSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13106) · [LMX adapter: image.lm2:48099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48099) · [gl.xml:22774](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22774)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c97963a5d05325f).

  <a id="reading-method-capi_7c97963a5d05325f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-vertices-saved-state"></a>
### Saving and restoring attributes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mask` | Mask of state groups to push. Pop restores the latest entry without arguments. |

- [`image.gpu\glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L4714)

  **Call shape [`glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L4714):**

  ```lm2
  image.gpu\sdl\glClientAttribDefaultEXT(input_mask)
  ```

  Source: [SDL_opengl_glext.h:7370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7370) · [LMX adapter: image.lm2:4709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4709) · [gl.xml:8714](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8714)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1fd76a95fbeeea0).

  <a id="reading-method-capi_c1fd76a95fbeeea0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPopAttrib`](../../docs/core_catalog/bindings/image.lm2#L46224)

  **Call shape [`glPopAttrib`](../../docs/core_catalog/bindings/image.lm2#L46224):**

  ```lm2
  image.gpu\sdl\glPopAttrib()
  ```

  Source: [SDL_opengl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-858) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95a74a9e6d4bbfd5).

  <a id="reading-method-capi_95a74a9e6d4bbfd5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPopClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L46230)

  1.1

  **Call shape [`glPopClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L46230):**

  ```lm2
  image.gpu\sdl\glPopClientAttrib()
  ```

  Source: [SDL_opengl.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-863) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_823e3fc557dc5ac5).

  <a id="reading-method-capi_823e3fc557dc5ac5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPushAttrib`](../../docs/core_catalog/bindings/image.lm2#L4754)

  **Call shape [`glPushAttrib`](../../docs/core_catalog/bindings/image.lm2#L4754):**

  ```lm2
  image.gpu\sdl\glPushAttrib(input_mask)
  ```

  Source: [SDL_opengl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-856) · [LMX adapter: image.lm2:4743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4743) · [glPushAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6667c1d214ff446f).

  <a id="reading-method-capi_6667c1d214ff446f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPushClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L4760)

  1.1

  **Call shape [`glPushClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L4760):**

  ```lm2
  image.gpu\sdl\glPushClientAttrib(input_mask)
  ```

  <a id="worked-capi_f030682d4ceed64e"></a>
  **LMX example · `glPushClientAttrib`**

  Count calls to `glPushClientAttrib` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glPushClientAttrib(mask)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-861) · [LMX adapter: image.lm2:4743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4743) · [glPushClientAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushClientAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f030682d4ceed64e).

  <a id="reading-method-capi_f030682d4ceed64e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L4729)

  **Call shape [`glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L4729):**

  ```lm2
  image.gpu\sdl\glPushClientAttribDefaultEXT(input_mask)
  ```

  Source: [SDL_opengl_glext.h:7371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7371) · [LMX adapter: image.lm2:4709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4709) · [gl.xml:22094](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22094)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e7a535b425f489f).

  <a id="reading-method-capi_4e7a535b425f489f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-vertices-immediate"></a>
### Vertices with colors and texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z` | Vertex position. |
| `u`, `v` | Texture coordinates. |
| `r`, `g`, `b`, `a`, `rgba` | Color components or packed RGBA. |

- [`image.gpu\sgl_v2f`](../../docs/core_catalog/bindings/image.lm2#L54394)

  **Call shape [`sgl_v2f`](../../docs/core_catalog/bindings/image.lm2#L54394):**

  ```lm2
  image.gpu\sokol\sgl_v2f(input_x input_y)
  ```

  <a id="worked-capi_ee0973f9dfade5ca"></a>
  **LMX example · `sgl_v2f`**

  Count calls to `sgl_v2f` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sokol\sgl_v2f(x y)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gl.h:4160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4160) · [LMX adapter: image.lm2:54376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54376)

  Source: [sokol_gl.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-913) · [LMX adapter: image.lm2:54376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54376) · [sokol_gl.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-913) · [LMX adapter: image.lm2:54376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54376)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ee0973f9dfade5ca).

  <a id="reading-method-capi_ee0973f9dfade5ca"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54902)

  **Call shape [`sgl_v2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54902):**

  ```lm2
  image.gpu\sokol\sgl_v2f_c1i(input_x input_y input_rgba)
  ```

  **Implementation in header:** [sokol_gl.h:4216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4216) · [LMX adapter: image.lm2:54895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54895)

  Source: [sokol_gl.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-921) · [LMX adapter: image.lm2:54895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54895) · [sokol_gl.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-921) · [LMX adapter: image.lm2:54895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54895)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ee9cf01bcb40fc07).

  <a id="reading-method-capi_ee9cf01bcb40fc07"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54916)

  **Call shape [`sgl_v2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54916):**

  ```lm2
  image.gpu\sokol\sgl_v2f_c3b(input_x input_y input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4195) · [LMX adapter: image.lm2:54907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54907)

  Source: [sokol_gl.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-918) · [LMX adapter: image.lm2:54907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54907) · [sokol_gl.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-918) · [LMX adapter: image.lm2:54907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54907)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7b3d96c9ab68e995).

  <a id="reading-method-capi_7b3d96c9ab68e995"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54406)

  **Call shape [`sgl_v2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54406):**

  ```lm2
  image.gpu\sokol\sgl_v2f_c3f(input_x input_y input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4188) · [LMX adapter: image.lm2:54398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54398)

  Source: [sokol_gl.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-917) · [LMX adapter: image.lm2:54398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54398) · [sokol_gl.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-917) · [LMX adapter: image.lm2:54398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54398)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8d045a13c4692322).

  <a id="reading-method-capi_8d045a13c4692322"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54931)

  **Call shape [`sgl_v2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54931):**

  ```lm2
  image.gpu\sokol\sgl_v2f_c4b(input_x input_y input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4209) · [LMX adapter: image.lm2:54921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54921)

  Source: [sokol_gl.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-920) · [LMX adapter: image.lm2:54921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54921) · [sokol_gl.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-920) · [LMX adapter: image.lm2:54921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54921)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ab8d458d16e9d1bc).

  <a id="reading-method-capi_ab8d458d16e9d1bc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54419)

  **Call shape [`sgl_v2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54419):**

  ```lm2
  image.gpu\sokol\sgl_v2f_c4f(input_x input_y input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4202) · [LMX adapter: image.lm2:54410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54410)

  Source: [sokol_gl.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-919) · [LMX adapter: image.lm2:54410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54410) · [sokol_gl.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-919) · [LMX adapter: image.lm2:54410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54410)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_abea34de80cda221).

  <a id="reading-method-capi_abea34de80cda221"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v2f_t2f`](../../docs/core_catalog/bindings/image.lm2#L54430)

  **Call shape [`sgl_v2f_t2f`](../../docs/core_catalog/bindings/image.lm2#L54430):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f(input_x input_y input_u input_v)
  ```

  **Implementation in header:** [sokol_gl.h:4174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4174) · [LMX adapter: image.lm2:54423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54423)

  Source: [sokol_gl.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-915) · [LMX adapter: image.lm2:54423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54423) · [sokol_gl.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-915) · [LMX adapter: image.lm2:54423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54423)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b479e1e61293f51f).

  <a id="reading-method-capi_b479e1e61293f51f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54813)

  **Call shape [`sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54813):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f_c1i(input_x input_y input_u input_v input_rgba)
  ```

  **Implementation in header:** [sokol_gl.h:4286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4286) · [LMX adapter: image.lm2:54804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54804)

  Source: [sokol_gl.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-931) · [LMX adapter: image.lm2:54804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54804) · [sokol_gl.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-931) · [LMX adapter: image.lm2:54804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54804)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_11d2ce12ede08557).

  <a id="reading-method-capi_11d2ce12ede08557"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54829)

  **Call shape [`sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54829):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f_c3b(input_x input_y input_u input_v input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4265) · [LMX adapter: image.lm2:54818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54818)

  Source: [sokol_gl.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-928) · [LMX adapter: image.lm2:54818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54818) · [sokol_gl.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-928) · [LMX adapter: image.lm2:54818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54818)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2fbd110cbb945a0b).

  <a id="reading-method-capi_2fbd110cbb945a0b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54444)

  **Call shape [`sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54444):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f_c3f(input_x input_y input_u input_v input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4258) · [LMX adapter: image.lm2:54434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54434)

  Source: [sokol_gl.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-927) · [LMX adapter: image.lm2:54434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54434) · [sokol_gl.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-927) · [LMX adapter: image.lm2:54434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54434)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_583e272cf9f70dba).

  <a id="reading-method-capi_583e272cf9f70dba"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54846)

  **Call shape [`sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54846):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f_c4b(input_x input_y input_u input_v input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4279) · [LMX adapter: image.lm2:54834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54834)

  Source: [sokol_gl.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-930) · [LMX adapter: image.lm2:54834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54834) · [sokol_gl.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-930) · [LMX adapter: image.lm2:54834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54834)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_78cb902f46d32a3c).

  <a id="reading-method-capi_78cb902f46d32a3c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54459)

  **Call shape [`sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54459):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f_c4f(input_x input_y input_u input_v input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4272) · [LMX adapter: image.lm2:54448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54448)

  Source: [sokol_gl.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-929) · [LMX adapter: image.lm2:54448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54448) · [sokol_gl.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-929) · [LMX adapter: image.lm2:54448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54448)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d331c9a0e1f74b92).

  <a id="reading-method-capi_d331c9a0e1f74b92"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f`](../../docs/core_catalog/bindings/image.lm2#L54483)

  **Call shape [`sgl_v3f`](../../docs/core_catalog/bindings/image.lm2#L54483):**

  ```lm2
  image.gpu\sokol\sgl_v3f(input_x input_y input_z)
  ```

  **Implementation in header:** [sokol_gl.h:4167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4167) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54463)

  Source: [sokol_gl.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-914) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54463) · [sokol_gl.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-914) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54463)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_df8294107bc0a349).

  <a id="reading-method-capi_df8294107bc0a349"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54859)

  **Call shape [`sgl_v3f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54859):**

  ```lm2
  image.gpu\sokol\sgl_v3f_c1i(input_x input_y input_z input_rgba)
  ```

  **Implementation in header:** [sokol_gl.h:4251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4251) · [LMX adapter: image.lm2:54851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54851)

  Source: [sokol_gl.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-926) · [LMX adapter: image.lm2:54851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54851) · [sokol_gl.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-926) · [LMX adapter: image.lm2:54851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54851)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7c328b4e009137b6).

  <a id="reading-method-capi_7c328b4e009137b6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54874)

  **Call shape [`sgl_v3f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54874):**

  ```lm2
  image.gpu\sokol\sgl_v3f_c3b(input_x input_y input_z input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4230) · [LMX adapter: image.lm2:54864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54864)

  Source: [sokol_gl.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-923) · [LMX adapter: image.lm2:54864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54864) · [sokol_gl.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-923) · [LMX adapter: image.lm2:54864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54864)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9151ab5016ca9ec6).

  <a id="reading-method-capi_9151ab5016ca9ec6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54496)

  **Call shape [`sgl_v3f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54496):**

  ```lm2
  image.gpu\sokol\sgl_v3f_c3f(input_x input_y input_z input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4223) · [LMX adapter: image.lm2:54487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54487)

  Source: [sokol_gl.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-922) · [LMX adapter: image.lm2:54487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54487) · [sokol_gl.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-922) · [LMX adapter: image.lm2:54487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54487)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e23b7a6f6bb414dc).

  <a id="reading-method-capi_e23b7a6f6bb414dc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54890)

  **Call shape [`sgl_v3f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54890):**

  ```lm2
  image.gpu\sokol\sgl_v3f_c4b(input_x input_y input_z input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4244) · [LMX adapter: image.lm2:54879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54879)

  Source: [sokol_gl.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-925) · [LMX adapter: image.lm2:54879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54879) · [sokol_gl.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-925) · [LMX adapter: image.lm2:54879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54879)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4502c67976148b31).

  <a id="reading-method-capi_4502c67976148b31"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54510)

  **Call shape [`sgl_v3f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54510):**

  ```lm2
  image.gpu\sokol\sgl_v3f_c4f(input_x input_y input_z input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4237) · [LMX adapter: image.lm2:54500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54500)

  Source: [sokol_gl.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-924) · [LMX adapter: image.lm2:54500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54500) · [sokol_gl.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-924) · [LMX adapter: image.lm2:54500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54500)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_83a049ad7a835517).

  <a id="reading-method-capi_83a049ad7a835517"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f_t2f`](../../docs/core_catalog/bindings/image.lm2#L54522)

  **Call shape [`sgl_v3f_t2f`](../../docs/core_catalog/bindings/image.lm2#L54522):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f(input_x input_y input_z input_u input_v)
  ```

  **Implementation in header:** [sokol_gl.h:4181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4181) · [LMX adapter: image.lm2:54514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54514)

  Source: [sokol_gl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-916) · [LMX adapter: image.lm2:54514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54514) · [sokol_gl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-916) · [LMX adapter: image.lm2:54514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54514)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_afb5342e99a5276d).

  <a id="reading-method-capi_afb5342e99a5276d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54719)

  **Call shape [`sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54719):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f_c1i(input_x input_y input_z input_u input_v input_rgba)
  ```

  **Implementation in header:** [sokol_gl.h:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4321) · [LMX adapter: image.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54709)

  Source: [sokol_gl.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-936) · [LMX adapter: image.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54709) · [sokol_gl.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-936) · [LMX adapter: image.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54709)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a56160733d4fb787).

  <a id="reading-method-capi_a56160733d4fb787"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54736)

  **Call shape [`sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54736):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f_c3b(input_x input_y input_z input_u input_v input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4300) · [LMX adapter: image.lm2:54724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54724)

  Source: [sokol_gl.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-933) · [LMX adapter: image.lm2:54724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54724) · [sokol_gl.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-933) · [LMX adapter: image.lm2:54724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54724)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a103bb96d11440e5).

  <a id="reading-method-capi_a103bb96d11440e5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54537)

  **Call shape [`sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54537):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f_c3f(input_x input_y input_z input_u input_v input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4293) · [LMX adapter: image.lm2:54526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54526)

  Source: [sokol_gl.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-932) · [LMX adapter: image.lm2:54526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54526) · [sokol_gl.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-932) · [LMX adapter: image.lm2:54526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54526)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_91a8ec0d9f572b51).

  <a id="reading-method-capi_91a8ec0d9f572b51"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54754)

  **Call shape [`sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54754):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f_c4b(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4314) · [LMX adapter: image.lm2:54741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54741)

  Source: [sokol_gl.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-935) · [LMX adapter: image.lm2:54741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54741) · [sokol_gl.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-935) · [LMX adapter: image.lm2:54741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54741)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d101696a3288d0a9).

  <a id="reading-method-capi_d101696a3288d0a9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54553)

  **Call shape [`sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54553):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f_c4f(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4307) · [LMX adapter: image.lm2:54541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54541)

  Source: [sokol_gl.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-934) · [LMX adapter: image.lm2:54541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54541) · [sokol_gl.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-934) · [LMX adapter: image.lm2:54541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54541)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d6c4bdebb1fcffcc).

  <a id="reading-method-capi_d6c4bdebb1fcffcc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
