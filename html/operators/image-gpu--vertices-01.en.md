# Vertices and attributes — 1

Vertices and attributes — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54962) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2661) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-vertices"></a>
## Vertices and attributes

Attributes connect vertex data to shader inputs. An array specifies component count, type, stride and offset; an index buffer lets multiple primitives reuse the same vertex.

A triangle uses three vertices with two coordinates each. The attribute description connects each position pair to the corresponding shader input.

```lmx
Vertices:
    [3][2]float: position := [[-1.0 -1.0] [1.0 -1.0] [0.0 1.0]]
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

- [`image\gpu\DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44718)

  Draws data using bound graphics state with an index buffer and instancing enabled.

  **Call shape [`SDL_DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44718):**

  ```lm2
  image\gpu\sdl\DrawGPUIndexedPrimitives(input_render_pass input_num_indices input_num_instances input_first_index input_vertex_offset input_first_instance)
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

  Source: [SDL_gpu.h:3549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3549) · [LMX adapter: image.lm2:44705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44705) · [SDL_gpu.h:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3572) · [LMX adapter: image.lm2:44705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44705)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fde9cdf337cd570).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_DrawGPUIndexedPrimitives](https://wiki.libsdl.org/SDL3/SDL_DrawGPUIndexedPrimitives) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44852)

  Draws data using bound graphics state with an index buffer enabled and with draw parameters set from a buffer.

  **Call shape [`SDL_DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44852):**

  ```lm2
  image\gpu\sdl\DrawGPUIndexedPrimitivesIndirect(input_render_pass input_buffer input_offset input_draw_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The buffer must consist of tightly-packed draw parameter sets that each
  match the layout of SDL_GPUIndexedIndirectDrawCommand. You must not call
  this function before binding a graphics pipeline.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2405)

  Source: [SDL_gpu.h:3629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3629) · [LMX adapter: image.lm2:44842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44842) · [SDL_gpu.h:3645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3645) · [LMX adapter: image.lm2:44842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44842)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78503fda954f92f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_DrawGPUIndexedPrimitivesIndirect](https://wiki.libsdl.org/SDL3/SDL_DrawGPUIndexedPrimitivesIndirect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DrawGPUPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44733)

  Draws data using bound graphics state.

  **Call shape [`SDL_DrawGPUPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44733):**

  ```lm2
  image\gpu\sdl\DrawGPUPrimitives(input_render_pass input_num_vertices input_num_instances input_first_vertex input_first_instance)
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

  Source: [SDL_gpu.h:3580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3580) · [LMX adapter: image.lm2:44723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44723) · [SDL_gpu.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3600) · [LMX adapter: image.lm2:44723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44723)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f8c8d5186c1c9afb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_DrawGPUPrimitives](https://wiki.libsdl.org/SDL3/SDL_DrawGPUPrimitives) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44861)

  Draws data using bound graphics state and with draw parameters set from a buffer.

  **Call shape [`SDL_DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44861):**

  ```lm2
  image\gpu\sdl\DrawGPUPrimitivesIndirect(input_render_pass input_buffer input_offset input_draw_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The buffer must consist of tightly-packed draw parameter sets that each
  match the layout of SDL_GPUIndirectDrawCommand. You must not call this
  function before binding a graphics pipeline.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2377)

  Source: [SDL_gpu.h:3607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3607) · [LMX adapter: image.lm2:44842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44842) · [SDL_gpu.h:3623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3623) · [LMX adapter: image.lm2:44842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44842)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff7cf206f1c931ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_DrawGPUPrimitivesIndirect](https://wiki.libsdl.org/SDL3/SDL_DrawGPUPrimitivesIndirect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glArrayElement`](../../docs/core_catalog/bindings/image.lm2#L7086)

  **Call shape [`glArrayElement`](../../docs/core_catalog/bindings/image.lm2#L7086):**

  ```lm2
  image\gpu\sdl\glArrayElement(input_i)
  ```

  <a id="worked-capi_110b2948973701b4"></a>
  **LMX example · `glArrayElement`**

  Count calls to `glArrayElement` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glArrayElement(i)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1182) · [LMX adapter: image.lm2:7081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7081) · [glArrayElement.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glArrayElement.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_110b2948973701b4).

  **Further reading:** [DevDocs: glArrayElement](https://devdocs.io/opengl~2.1/glarrayelement.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glArrayElementEXT`](../../docs/core_catalog/bindings/image.lm2#L7077)

  **Call shape [`glArrayElementEXT`](../../docs/core_catalog/bindings/image.lm2#L7077):**

  ```lm2
  image\gpu\sdl\glArrayElementEXT(input_i)
  ```

  Source: [SDL_opengl_glext.h:9076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9076) · [LMX adapter: image.lm2:7072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7072) · [glArrayElement.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glArrayElement.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2461c3a73a33c842).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21662)

  **Call shape [`glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21662):**

  ```lm2
  image\gpu\sdl\glDrawElementsBaseVertex(input_mode input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengl_glext.h:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1769) · [LMX adapter: image.lm2:21649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21649) · [gl.xml:11351](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35625d803b774ee1).

  **Further reading:** [DevDocs: glDrawElementsBaseVertex](https://devdocs.io/opengl~4/gldrawelementsbasevertex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21679)

  **Call shape [`glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21679):**

  ```lm2
  image\gpu\sdl\glDrawElementsBaseVertexEXT(input_mode input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1381) · [LMX adapter: image.lm2:21666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21666) · [gl.xml:11359](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11359)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89810e6eb1ef3e9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21688)

  **Call shape [`glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21688):**

  ```lm2
  image\gpu\sdl\glDrawElementsBaseVertexOES(input_mode input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-336) · [LMX adapter: image.lm2:21666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21666) · [gl.xml:11368](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11368)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2d2e5bafc001790).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21798)

  **Call shape [`glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21798):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertex(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Source: [SDL_opengl_glext.h:1771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1771) · [LMX adapter: image.lm2:21783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21783) · [gl.xml:11428](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11428)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b35fd316d05cf0e5).

  **Further reading:** [DevDocs: glDrawElementsInstancedBaseVertex](https://devdocs.io/opengl~4/gldrawelementsinstancedbasevertex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L21849)

  **Call shape [`glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L21849):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexBaseInstance(input_mode input_count input_type input_indices input_instancecount input_basevertex input_baseinstance)
  ```

  Source: [SDL_opengl_glext.h:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2450) · [LMX adapter: image.lm2:21832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21832) · [gl.xml:11437](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0138ab2f5c58b4a1).

  **Further reading:** [DevDocs: glDrawElementsInstancedBaseVertexBaseInstance](https://devdocs.io/opengl~4/gldrawelementsinstancedbasevertexbaseinstance.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L21870)

  **Call shape [`glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L21870):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexBaseInstanceEXT(input_mode input_count input_type input_indices input_instancecount input_basevertex input_baseinstance)
  ```

  Source: [SDL_opengles2_gl2ext.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1116) · [LMX adapter: image.lm2:21853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21853) · [gl.xml:11447](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11447)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b2d10887552622c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21817)

  **Call shape [`glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21817):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexEXT(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1383) · [LMX adapter: image.lm2:21802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21802) · [gl.xml:11458](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11458)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bad275c916442db6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21827)

  **Call shape [`glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21827):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexOES(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-338) · [LMX adapter: image.lm2:21802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21802) · [gl.xml:11468](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11468)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb0f8c4385062c0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L24016)

  **Call shape [`glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L24016):**

  ```lm2
  image\gpu\sdl\glDrawRangeElementsBaseVertex(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengl_glext.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1770) · [LMX adapter: image.lm2:24000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24000) · [gl.xml:11556](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11556)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08001e031d9af623).

  **Further reading:** [DevDocs: glDrawRangeElementsBaseVertex](https://devdocs.io/opengl~4/gldrawrangeelementsbasevertex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L24036)

  **Call shape [`glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L24036):**

  ```lm2
  image\gpu\sdl\glDrawRangeElementsBaseVertexEXT(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1382) · [LMX adapter: image.lm2:24020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24020) · [gl.xml:11566](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11566)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71299f92a5ce12c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L24047)

  **Call shape [`glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L24047):**

  ```lm2
  image\gpu\sdl\glDrawRangeElementsBaseVertexOES(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-337) · [LMX adapter: image.lm2:24020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24020) · [gl.xml:11577](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11577)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b87d9d3a5e84ffb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L26374)

  **Call shape [`glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L26374):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsBaseVertex(input_mode input_count input_type input_indices input_drawcount input_basevertex)
  ```

  Source: [SDL_opengl_glext.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1772) · [LMX adapter: image.lm2:26355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26355) · [glMultiDrawElementsBaseVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsBaseVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b39112b4386252fd).

  **Further reading:** [DevDocs: glMultiDrawElementsBaseVertex](https://devdocs.io/opengl~4/glmultidrawelementsbasevertex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L26397)

  **Call shape [`glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L26397):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsBaseVertexEXT(input_mode input_count input_type input_indices input_drawcount input_basevertex)
  ```

  Source: [SDL_opengles2_gl2ext.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-339) · [LMX adapter: image.lm2:26378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26378) · [glMultiDrawElementsBaseVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsBaseVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3528436ce0ef79c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`image\gpu\glArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L19284)

  **Call shape [`glArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L19284):**

  ```lm2
  image\gpu\sdl\glArrayObjectATI(input_array input_size input_type input_stride input_buffer input_offset)
  ```

  Source: [SDL_opengl_glext.h:6640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6640) · [LMX adapter: image.lm2:19270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19270) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c07404587a5e892b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L42346)

  **Call shape [`glBindAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L42346):**

  ```lm2
  image\gpu\sdl\glBindAttribLocation(input_program input_index input_name)
  ```

  Source: [SDL_opengl_glext.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1046) · [LMX adapter: image.lm2:42337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42337) · [glBindAttribLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindAttribLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcfd31bab6a09f44).

  **Further reading:** [DevDocs: glBindAttribLocation](https://devdocs.io/opengl~4/glbindattriblocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26745)

  **Call shape [`glBindAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26745):**

  ```lm2
  image\gpu\sdl\glBindAttribLocationARB(input_programObj input_index input_name)
  ```

  Source: [SDL_opengl_glext.h:5175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5175) · [LMX adapter: image.lm2:26736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26736) · [gl.xml:7519](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7519)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25091e71a1051936).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8150)

  **Call shape [`glBindVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8150):**

  ```lm2
  image\gpu\sdl\glBindVertexArray(input_array)
  ```

  Source: [SDL_opengl_glext.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1582) · [LMX adapter: image.lm2:8145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8145) · [glBindVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbef5d04e4ddb355).

  **Further reading:** [DevDocs: glBindVertexArray](https://devdocs.io/opengl~4/glbindvertexarray.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8155)

  **Call shape [`glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8155):**

  ```lm2
  image\gpu\sdl\glBindVertexArrayAPPLE(input_array)
  ```

  Source: [SDL_opengl_glext.h:6262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6262) · [LMX adapter: image.lm2:8145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8145) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29af377fb1b35a38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8173)

  **Call shape [`glBindVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8173):**

  ```lm2
  image\gpu\sdl\glBindVertexArrayOES(input_array)
  ```

  Source: [SDL_opengles2_gl2ext.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-743) · [LMX adapter: image.lm2:8168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8168) · [glBindVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_125cd9d38aa8c0df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22184)

  **Call shape [`glBinormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22184):**

  ```lm2
  image\gpu\sdl\glBinormalPointerEXT(input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:7023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7023) · [LMX adapter: image.lm2:22175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22175) · [gl.xml:7912](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7912)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b81ebb3cd02d970).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorPointer`](../../docs/core_catalog/bindings/image.lm2#L27038)

  **Call shape [`glColorPointer`](../../docs/core_catalog/bindings/image.lm2#L27038):**

  ```lm2
  image\gpu\sdl\glColorPointer(input_size input_type input_stride input_ptr)
  ```

  Source: [SDL_opengl.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1169) · [LMX adapter: image.lm2:27023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27023) · [glColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a8a22b6bee52af0).

  **Further reading:** [DevDocs: glColorPointer](https://devdocs.io/opengl~2.1/glcolorpointer.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26944)

  **Call shape [`glColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26944):**

  ```lm2
  image\gpu\sdl\glColorPointerEXT(input_size input_type input_stride input_count input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9077) · [LMX adapter: image.lm2:26932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26932) · [gl.xml:9222](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7e678a12b4a7a18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26865)

  **Call shape [`glColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26865):**

  ```lm2
  image\gpu\sdl\glColorPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9520) · [LMX adapter: image.lm2:26852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26852) · [gl.xml:9230](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9230)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b56be6ef6bee7ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L27076)

  **Call shape [`glColorPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L27076):**

  ```lm2
  image\gpu\sdl\glColorPointervINTEL(input_size input_type input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9608) · [LMX adapter: image.lm2:27067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27067) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a35c6ae14cf5fb56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L29304)

  **Call shape [`glCreateVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L29304):**

  ```lm2
  image\gpu\sdl\glCreateVertexArrays(input_n input_arrays)
  ```

  Source: [SDL_opengl_glext.h:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3094) · [LMX adapter: image.lm2:29297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29297) · [glCreateVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a4391198e645b6d).

  **Further reading:** [DevDocs: glCreateVertexArrays](https://devdocs.io/opengl~4/glcreatevertexarrays.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L29776)

  **Call shape [`glDeleteVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L29776):**

  ```lm2
  image\gpu\sdl\glDeleteVertexArrays(input_n input_arrays)
  ```

  Source: [SDL_opengl_glext.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1583) · [LMX adapter: image.lm2:29768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29768) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13ed1e1d583b972d).

  **Further reading:** [DevDocs: glDeleteVertexArrays](https://devdocs.io/opengl~4/gldeletevertexarrays.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29783)

  **Call shape [`glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29783):**

  ```lm2
  image\gpu\sdl\glDeleteVertexArraysAPPLE(input_n input_arrays)
  ```

  Source: [SDL_opengl_glext.h:6263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6263) · [LMX adapter: image.lm2:29768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29768) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53eb23cfc5bca71f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L29795)

  **Call shape [`glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L29795):**

  ```lm2
  image\gpu\sdl\glDeleteVertexArraysOES(input_n input_arrays)
  ```

  Source: [SDL_opengles2_gl2ext.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-744) · [LMX adapter: image.lm2:29787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29787) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63e011fca6d6e9d7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9343)

  **Call shape [`glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9343):**

  ```lm2
  image\gpu\sdl\glDisableVertexArrayAttrib(input_vaobj input_index)
  ```

  Source: [SDL_opengl_glext.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3095) · [LMX adapter: image.lm2:9336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9336) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ce9976d7237c9e2).

  **Further reading:** [DevDocs: glDisableVertexArrayAttrib](https://devdocs.io/opengl~4/glenablevertexattribarray.xhtml#glDisableVertexArrayAttrib) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9349)

  **Call shape [`glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9349):**

  ```lm2
  image\gpu\sdl\glDisableVertexArrayAttribEXT(input_vaobj input_index)
  ```

  Source: [SDL_opengl_glext.h:7566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7566) · [LMX adapter: image.lm2:9336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9336) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95e81c389bcca92b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L31170)

  **Call shape [`glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L31170):**

  ```lm2
  image\gpu\sdl\glDisableVertexArrayEXT(input_vaobj input_array)
  ```

  Source: [SDL_opengl_glext.h:7564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7564) · [LMX adapter: image.lm2:31163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31163) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e95c30fe3e11d46d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31092)

  **Call shape [`glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31092):**

  ```lm2
  image\gpu\sdl\glDisableVertexAttribAPPLE(input_index input_pname)
  ```

  Source: [SDL_opengl_glext.h:6307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6307) · [LMX adapter: image.lm2:31085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31085)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0c38f66761bbe6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L8532)

  **Call shape [`glDisableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L8532):**

  ```lm2
  image\gpu\sdl\glDisableVertexAttribArray(input_index)
  ```

  Source: [SDL_opengl_glext.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1053) · [LMX adapter: image.lm2:8527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8527) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2dd35c434f1fa84c).

  **Further reading:** [DevDocs: glDisableVertexAttribArray](https://devdocs.io/opengl~4/glenablevertexattribarray.xhtml#glDisableVertexAttribArray) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L8537)

  **Call shape [`glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L8537):**

  ```lm2
  image\gpu\sdl\glDisableVertexAttribArrayARB(input_index)
  ```

  Source: [SDL_opengl_glext.h:5154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5154) · [LMX adapter: image.lm2:8527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8527) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ea76d7067f7c643).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/image.lm2#L7851)

  **Call shape [`glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/image.lm2#L7851):**

  ```lm2
  image\gpu\sdl\glEdgeFlagFormatNV(input_stride)
  ```

  Source: [SDL_opengl_glext.h:11923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11923) · [LMX adapter: image.lm2:7846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7846) · [gl.xml:11734](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11734)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8a888f11fcd8b44).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEdgeFlagPointer`](../../docs/core_catalog/bindings/image.lm2#L30250)

  **Call shape [`glEdgeFlagPointer`](../../docs/core_catalog/bindings/image.lm2#L30250):**

  ```lm2
  image\gpu\sdl\glEdgeFlagPointer(input_stride input_ptr)
  ```

  Source: [SDL_opengl.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1178) · [LMX adapter: image.lm2:30242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30242) · [glEdgeFlagPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlagPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_777972b82dbf4152).

  **Further reading:** [DevDocs: glEdgeFlagPointer](https://devdocs.io/opengl~2.1/gledgeflagpointer.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L29148)

  **Call shape [`glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L29148):**

  ```lm2
  image\gpu\sdl\glEdgeFlagPointerEXT(input_stride input_count input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9079) · [LMX adapter: image.lm2:29140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29140) · [gl.xml:11743](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11743)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_573cb3d3a8928ce4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L28853)

  **Call shape [`glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L28853):**

  ```lm2
  image\gpu\sdl\glEdgeFlagPointerListIBM(input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9522) · [LMX adapter: image.lm2:28844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28844) · [gl.xml:11749](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11749)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f48e822c93630c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glElementPointerAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24913)

  **Call shape [`glElementPointerAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24913):**

  ```lm2
  image\gpu\sdl\glElementPointerAPPLE(input_type input_pointer)
  ```

  Source: [SDL_opengl_glext.h:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6134) · [LMX adapter: image.lm2:24906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24906) · [gl.xml:11760](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11760)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fdd3cd17314e79a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glElementPointerATI`](../../docs/core_catalog/bindings/image.lm2#L24919)

  **Call shape [`glElementPointerATI`](../../docs/core_catalog/bindings/image.lm2#L24919):**

  ```lm2
  image\gpu\sdl\glElementPointerATI(input_type input_pointer)
  ```

  Source: [SDL_opengl_glext.h:6355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6355) · [LMX adapter: image.lm2:24906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24906) · [gl.xml:11765](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11765)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a05467813ffba44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9356)

  **Call shape [`glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9356):**

  ```lm2
  image\gpu\sdl\glEnableVertexArrayAttrib(input_vaobj input_index)
  ```

  Source: [SDL_opengl_glext.h:3096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3096) · [LMX adapter: image.lm2:9336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9336) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_050f1e54ce3cf0f4).

  **Further reading:** [DevDocs: glEnableVertexArrayAttrib](https://devdocs.io/opengl~4/glenablevertexattribarray.xhtml#glEnableVertexArrayAttrib) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9362)

  **Call shape [`glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9362):**

  ```lm2
  image\gpu\sdl\glEnableVertexArrayAttribEXT(input_vaobj input_index)
  ```

  Source: [SDL_opengl_glext.h:7565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7565) · [LMX adapter: image.lm2:9336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9336) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1185ee4daa5c5b92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L31176)

  **Call shape [`glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L31176):**

  ```lm2
  image\gpu\sdl\glEnableVertexArrayEXT(input_vaobj input_array)
  ```

  Source: [SDL_opengl_glext.h:7563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7563) · [LMX adapter: image.lm2:31163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31163) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31201c25cf7faaa1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31098)

  **Call shape [`glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31098):**

  ```lm2
  image\gpu\sdl\glEnableVertexAttribAPPLE(input_index input_pname)
  ```

  Source: [SDL_opengl_glext.h:6306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6306) · [LMX adapter: image.lm2:31085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31085)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ec75af52a5d4d76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L8542)

  **Call shape [`glEnableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L8542):**

  ```lm2
  image\gpu\sdl\glEnableVertexAttribArray(input_index)
  ```

  Source: [SDL_opengl_glext.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1054) · [LMX adapter: image.lm2:8527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8527) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee23b6af9e8db999).

  **Further reading:** [DevDocs: glEnableVertexAttribArray](https://devdocs.io/opengl~4/glenablevertexattribarray.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L8547)

  **Call shape [`glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L8547):**

  ```lm2
  image\gpu\sdl\glEnableVertexAttribArrayARB(input_index)
  ```

  Source: [SDL_opengl_glext.h:5153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5153) · [LMX adapter: image.lm2:8527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8527) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c21f012626a1c6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L22191)

  **Call shape [`glFogCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L22191):**

  ```lm2
  image\gpu\sdl\glFogCoordPointer(input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-724) · [LMX adapter: image.lm2:22175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22175) · [gl.xml:12237](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12237)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee609001c281af6e).

  **Further reading:** [DevDocs: glFogCoordPointer](https://devdocs.io/opengl~2.1/glfogcoordpointer.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22198)

  **Call shape [`glFogCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22198):**

  ```lm2
  image\gpu\sdl\glFogCoordPointerEXT(input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:7672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7672) · [LMX adapter: image.lm2:22175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22175) · [gl.xml:12243](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12243)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fff52be508d1f2a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20602)

  **Call shape [`glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20602):**

  ```lm2
  image\gpu\sdl\glFogCoordPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9523) · [LMX adapter: image.lm2:20591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20591) · [gl.xml:12250](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12250)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2c9dd0875609a3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L29310)

  **Call shape [`glGenVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L29310):**

  ```lm2
  image\gpu\sdl\glGenVertexArrays(input_n input_arrays)
  ```

  Source: [SDL_opengl_glext.h:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1584) · [LMX adapter: image.lm2:29297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29297) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1419fae2c065620d).

  **Further reading:** [DevDocs: glGenVertexArrays](https://devdocs.io/opengl~4/glgenvertexarrays.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29316)

  **Call shape [`glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29316):**

  ```lm2
  image\gpu\sdl\glGenVertexArraysAPPLE(input_n input_arrays)
  ```

  Source: [SDL_opengl_glext.h:6264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6264) · [LMX adapter: image.lm2:29297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29297) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_002644d7363bbb6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L29327)

  **Call shape [`glGenVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L29327):**

  ```lm2
  image\gpu\sdl\glGenVertexArraysOES(input_n input_arrays)
  ```

  Source: [SDL_opengles2_gl2ext.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-745) · [LMX adapter: image.lm2:29320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29320) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_baf24475d6dcbe29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveAttrib`](../../docs/core_catalog/bindings/image.lm2#L41796)

  **Call shape [`glGetActiveAttrib`](../../docs/core_catalog/bindings/image.lm2#L41796):**

  ```lm2
  image\gpu\sdl\glGetActiveAttrib(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Source: [SDL_opengl_glext.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1055) · [LMX adapter: image.lm2:41778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41778) · [glGetActiveAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dad58de22e7b9329).

  **Further reading:** [DevDocs: glGetActiveAttrib](https://devdocs.io/opengl~4/glgetactiveattrib.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveAttribARB`](../../docs/core_catalog/bindings/image.lm2#L26720)

  **Call shape [`glGetActiveAttribARB`](../../docs/core_catalog/bindings/image.lm2#L26720):**

  ```lm2
  image\gpu\sdl\glGetActiveAttribARB(input_programObj input_index input_maxLength input_length input_size input_type input_name)
  ```

  Source: [SDL_opengl_glext.h:5176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5176) · [LMX adapter: image.lm2:26703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26703) · [gl.xml:13061](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13061)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2977b3ceefab4833).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L16507)

  **Call shape [`glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L16507):**

  ```lm2
  image\gpu\sdl\glGetArrayObjectfvATI(input_array input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6641) · [LMX adapter: image.lm2:16499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16499) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d201787d40e1412).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L16803)

  **Call shape [`glGetArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L16803):**

  ```lm2
  image\gpu\sdl\glGetArrayObjectivATI(input_array input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6642) · [LMX adapter: image.lm2:16795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16795) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1aa3aed67a7820b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L42544)

  **Call shape [`glGetAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L42544):**

  ```lm2
  image\gpu\sdl\glGetAttribLocation(input_program input_name)
  ```

  Source: [SDL_opengl_glext.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1058) · [LMX adapter: image.lm2:42536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42536) · [glGetAttribLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetAttribLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5cc9505a344fdaf8).

  **Further reading:** [DevDocs: glGetAttribLocation](https://devdocs.io/opengl~4/glgetattriblocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26757)

  **Call shape [`glGetAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26757):**

  ```lm2
  image\gpu\sdl\glGetAttribLocationARB(input_programObj input_name)
  ```

  Source: [SDL_opengl_glext.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5177) · [LMX adapter: image.lm2:26750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26750) · [gl.xml:13195](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bc35c794ac623d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L23286)

  **Call shape [`glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L23286):**

  ```lm2
  image\gpu\sdl\glGetMapAttribParameterfvNV(input_target input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10232) · [LMX adapter: image.lm2:23275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23275)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c07423964ced08a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L23340)

  **Call shape [`glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L23340):**

  ```lm2
  image\gpu\sdl\glGetMapAttribParameterivNV(input_target input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10231) · [LMX adapter: image.lm2:23329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23329)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d8e555ed431066b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24875)

  **Call shape [`glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24875):**

  ```lm2
  image\gpu\sdl\glGetPointerIndexedvEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:7433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7433) · [LMX adapter: image.lm2:24866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24866) · [gl.xml:14794](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14794)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7fa8966d63358d02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24862)

  **Call shape [`glGetPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24862):**

  ```lm2
  image\gpu\sdl\glGetPointeri_vEXT(input_pname input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7520) · [LMX adapter: image.lm2:24853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24853) · [gl.xml:14800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2ff920c09b1edcc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPointerv`](../../docs/core_catalog/bindings/image.lm2#L26545)

  **Call shape [`glGetPointerv`](../../docs/core_catalog/bindings/image.lm2#L26545):**

  ```lm2
  image\gpu\sdl\glGetPointerv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1180) · [LMX adapter: image.lm2:26537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26537) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8523f599721216d).

  **Further reading:** [DevDocs: glGetPointerv](https://devdocs.io/opengl~4/glgetpointerv.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L26509)

  **Call shape [`glGetPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L26509):**

  ```lm2
  image\gpu\sdl\glGetPointervEXT(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9080) · [LMX adapter: image.lm2:26501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26501) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9958c8ccb88018c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPointervKHR`](../../docs/core_catalog/bindings/image.lm2#L26521)

  **Call shape [`glGetPointervKHR`](../../docs/core_catalog/bindings/image.lm2#L26521):**

  ```lm2
  image\gpu\sdl\glGetPointervKHR(input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-134) · [LMX adapter: image.lm2:26513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26513) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a21d6680662cd71d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/image.lm2#L41210)

  **Call shape [`glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/image.lm2#L41210):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIndexed64iv(input_vaobj input_index input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3107) · [LMX adapter: image.lm2:41194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41194) · [glGetVertexArrayIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8911345573e76a3a).

  **Further reading:** [DevDocs: glGetVertexArrayIndexed64iv](https://devdocs.io/opengl~4/glgetvertexarrayindexed.xhtml#glGetVertexArrayIndexed64iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/image.lm2#L41153)

  **Call shape [`glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/image.lm2#L41153):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIndexediv(input_vaobj input_index input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3106) · [LMX adapter: image.lm2:41137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41137) · [glGetVertexArrayIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48339301eb0df9f4).

  **Further reading:** [DevDocs: glGetVertexArrayIndexediv](https://devdocs.io/opengl~4/glgetvertexarrayindexed.xhtml#glGetVertexArrayIndexediv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L41161)

  **Call shape [`glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L41161):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIntegeri_vEXT(input_vaobj input_index input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7569) · [LMX adapter: image.lm2:41137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41137) · [gl.xml:15976](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15976)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fce4243e08abbe08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34646)

  **Call shape [`glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34646):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIntegervEXT(input_vaobj input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7567) · [LMX adapter: image.lm2:34637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34637) · [gl.xml:15983](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73a84ef26145aace).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L41314)

  **Call shape [`glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L41314):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayPointeri_vEXT(input_vaobj input_index input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7570) · [LMX adapter: image.lm2:41304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41304) · [gl.xml:15989](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15989)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4614055ec825664d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L35460)

  **Call shape [`glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L35460):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayPointervEXT(input_vaobj input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7568) · [LMX adapter: image.lm2:35451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35451) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91bf98eb40edadc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayiv`](../../docs/core_catalog/bindings/image.lm2#L34653)

  **Call shape [`glGetVertexArrayiv`](../../docs/core_catalog/bindings/image.lm2#L34653):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayiv(input_vaobj input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3105) · [LMX adapter: image.lm2:34637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34637) · [glGetVertexArrayiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayiv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ae33da01d4fb767).

  **Further reading:** [DevDocs: glGetVertexArrayiv](https://devdocs.io/opengl~4/glgetvertexarrayiv.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L34081)

  **Call shape [`glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L34081):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribArrayObjectfvATI(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6656) · [LMX adapter: image.lm2:34072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34072) · [gl.xml:16008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16008)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c09ce6a47a17f81e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L34358)

  **Call shape [`glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L34358):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribArrayObjectivATI(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6657) · [LMX adapter: image.lm2:34349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34349) · [gl.xml:16014](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16014)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_039dd27251d8381d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribIiv`](../../docs/core_catalog/bindings/image.lm2#L34369)

  **Call shape [`glGetVertexAttribIiv`](../../docs/core_catalog/bindings/image.lm2#L34369):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIiv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1518) · [LMX adapter: image.lm2:34349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34349) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ee1856685332013).

  **Further reading:** [DevDocs: glGetVertexAttribIiv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribIiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/image.lm2#L34380)

  **Call shape [`glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/image.lm2#L34380):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIivEXT(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7937) · [LMX adapter: image.lm2:34349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34349) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41567e3c3f339d14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/image.lm2#L34845)

  **Call shape [`glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/image.lm2#L34845):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIuiv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1519) · [LMX adapter: image.lm2:34832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34832) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc5a74e2a635de7c).

  **Further reading:** [DevDocs: glGetVertexAttribIuiv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribIuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34856)

  **Call shape [`glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34856):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIuivEXT(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7938) · [LMX adapter: image.lm2:34832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34832) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b80c5292c4dce101).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribLdv`](../../docs/core_catalog/bindings/image.lm2#L33970)

  **Call shape [`glGetVertexAttribLdv`](../../docs/core_catalog/bindings/image.lm2#L33970):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLdv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2307) · [LMX adapter: image.lm2:33957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33957) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd445e47705fa621).

  **Further reading:** [DevDocs: glGetVertexAttribLdv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribLdv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33981)

  **Call shape [`glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33981):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLdvEXT(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9126) · [LMX adapter: image.lm2:33957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33957) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd9487fc1871a248).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/image.lm2#L34752)

  **Call shape [`glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/image.lm2#L34752):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLi64vNV(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11871) · [LMX adapter: image.lm2:34743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34743) · [gl.xml:16059](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16059)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80314c64c328520b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/image.lm2#L35001)

  **Call shape [`glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/image.lm2#L35001):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLui64vARB(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3245) · [LMX adapter: image.lm2:34992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34992) · [gl.xml:16065](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14c5c70dc5d32036).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35008)

  **Call shape [`glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35008):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLui64vNV(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11872) · [LMX adapter: image.lm2:34992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34992) · [gl.xml:16071](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16071)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8c335a9f14681ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/image.lm2#L35431)

  **Call shape [`glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/image.lm2#L35431):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribPointerv(input_index input_pname input_pointer)
  ```

  Source: [SDL_opengl_glext.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1070) · [LMX adapter: image.lm2:35421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35421) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09516eb85794688c).

  **Further reading:** [DevDocs: glGetVertexAttribPointerv](https://devdocs.io/opengl~4/glgetvertexattribpointerv.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/image.lm2#L35439)

  **Call shape [`glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/image.lm2#L35439):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribPointervARB(input_index input_pname input_pointer)
  ```

  Source: [SDL_opengl_glext.h:5158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5158) · [LMX adapter: image.lm2:35421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35421) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_534acaedfc18e241).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/image.lm2#L35447)

  **Call shape [`glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/image.lm2#L35447):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribPointervNV(input_index input_pname input_pointer)
  ```

  Source: [SDL_opengl_glext.h:12095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12095) · [LMX adapter: image.lm2:35421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35421) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e5a76fb4d79073e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribdv`](../../docs/core_catalog/bindings/image.lm2#L33992)

  **Call shape [`glGetVertexAttribdv`](../../docs/core_catalog/bindings/image.lm2#L33992):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribdv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1067) · [LMX adapter: image.lm2:33957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33957) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93f1fc430122f5b9).

  **Further reading:** [DevDocs: glGetVertexAttribdv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribdv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/image.lm2#L34003)

  **Call shape [`glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/image.lm2#L34003):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribdvARB(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5155) · [LMX adapter: image.lm2:33957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33957) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43068869f4319ce1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/image.lm2#L34014)

  **Call shape [`glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/image.lm2#L34014):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribdvNV(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12092) · [LMX adapter: image.lm2:33957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33957) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08d53c9b7204aebb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribfv`](../../docs/core_catalog/bindings/image.lm2#L34092)

  **Call shape [`glGetVertexAttribfv`](../../docs/core_catalog/bindings/image.lm2#L34092):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribfv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1068) · [LMX adapter: image.lm2:34072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34072) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4140388dd0efa2b6).

  **Further reading:** [DevDocs: glGetVertexAttribfv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/image.lm2#L34103)

  **Call shape [`glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/image.lm2#L34103):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribfvARB(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5156) · [LMX adapter: image.lm2:34072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34072) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_597d063b5a494442).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/image.lm2#L34114)

  **Call shape [`glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/image.lm2#L34114):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribfvNV(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12093) · [LMX adapter: image.lm2:34072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34072) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9bdcaaca602acee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribiv`](../../docs/core_catalog/bindings/image.lm2#L34391)

  **Call shape [`glGetVertexAttribiv`](../../docs/core_catalog/bindings/image.lm2#L34391):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribiv(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1069) · [LMX adapter: image.lm2:34349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34349) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e74e509493301d03).

  **Further reading:** [DevDocs: glGetVertexAttribiv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribivARB`](../../docs/core_catalog/bindings/image.lm2#L34402)

  **Call shape [`glGetVertexAttribivARB`](../../docs/core_catalog/bindings/image.lm2#L34402):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribivARB(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5157) · [LMX adapter: image.lm2:34349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34349) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f438a8387ba31c75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribivNV`](../../docs/core_catalog/bindings/image.lm2#L34413)

  **Call shape [`glGetVertexAttribivNV`](../../docs/core_catalog/bindings/image.lm2#L34413):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribivNV(input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12094) · [LMX adapter: image.lm2:34349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34349) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6084730d1d72e0f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21189)

  **Call shape [`glIndexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21189):**

  ```lm2
  image\gpu\sdl\glIndexFormatNV(input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11921) · [LMX adapter: image.lm2:21176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21176) · [gl.xml:16673](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16673)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbf7e49f8fb21387).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexPointer`](../../docs/core_catalog/bindings/image.lm2#L22511)

  **Call shape [`glIndexPointer`](../../docs/core_catalog/bindings/image.lm2#L22511):**

  ```lm2
  image\gpu\sdl\glIndexPointer(input_type input_stride input_ptr)
  ```

  Source: [SDL_opengl.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1172) · [LMX adapter: image.lm2:22500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22500) · [glIndexPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndexPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_147e797f58c93fd5).

  **Further reading:** [DevDocs: glIndexPointer](https://devdocs.io/opengl~2.1/glindexpointer.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22142)

  **Call shape [`glIndexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22142):**

  ```lm2
  image\gpu\sdl\glIndexPointerEXT(input_type input_stride input_count input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9081) · [LMX adapter: image.lm2:22132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22132) · [gl.xml:16699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16699)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a912b8a63db4a48a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20610)

  **Call shape [`glIndexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20610):**

  ```lm2
  image\gpu\sdl\glIndexPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9524) · [LMX adapter: image.lm2:20591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20591) · [gl.xml:16706](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16706)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e03666a5efafeab0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInterleavedArrays`](../../docs/core_catalog/bindings/image.lm2#L22496)

  **Call shape [`glInterleavedArrays`](../../docs/core_catalog/bindings/image.lm2#L22496):**

  ```lm2
  image\gpu\sdl\glInterleavedArrays(input_format input_stride input_pointer)
  ```

  Source: [SDL_opengl.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1189) · [LMX adapter: image.lm2:22485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22485) · [glInterleavedArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glInterleavedArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd3b0b4e23121d6f).

  **Further reading:** [DevDocs: glInterleavedArrays](https://devdocs.io/opengl~2.1/glinterleavedarrays.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8136)

  **Call shape [`glIsVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8136):**

  ```lm2
  image\gpu\sdl\glIsVertexArray(input_array)
  ```

  <a id="worked-capi_41c0ae96e38e6b12"></a>
  **LMX example · `glIsVertexArray`**

  Collect the inputs of `glIsVertexArray` in one method description.

  ```lm2
  ReadGlIsVertexArray:
      image\gpu\sdl\GLuint: array
      return: image\gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image\gpu\sdl\glIsVertexArray(array)
  ```

  Calling `run` yields a `GLAPI_GLboolean_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1585) · [LMX adapter: image.lm2:8131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8131) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41c0ae96e38e6b12).

  **Further reading:** [DevDocs: glIsVertexArray](https://devdocs.io/opengl~4/glisvertexarray.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8141)

  **Call shape [`glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8141):**

  ```lm2
  image\gpu\sdl\glIsVertexArrayAPPLE(input_array)
  ```

  Source: [SDL_opengl_glext.h:6265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6265) · [LMX adapter: image.lm2:8131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8131) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edca50ed76da2138).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8164)

  **Call shape [`glIsVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8164):**

  ```lm2
  image\gpu\sdl\glIsVertexArrayOES(input_array)
  ```

  Source: [SDL_opengles2_gl2ext.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-746) · [LMX adapter: image.lm2:8159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8159) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d73ce5ca47ac802).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31081)

  **Call shape [`glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31081):**

  ```lm2
  image\gpu\sdl\glIsVertexAttribEnabledAPPLE(input_index input_pname)
  ```

  Source: [SDL_opengl_glext.h:6308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6308) · [LMX adapter: image.lm2:31074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31074)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6baf8795d20effc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L27643)

  **Call shape [`glLockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L27643):**

  ```lm2
  image\gpu\sdl\glLockArraysEXT(input_first input_count)
  ```

  Source: [SDL_opengl_glext.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6906) · [LMX adapter: image.lm2:27636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27636) · [gl.xml:17405](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17405)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_992b99ae4bb9f57b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/image.lm2#L26978)

  **Call shape [`glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/image.lm2#L26978):**

  ```lm2
  image\gpu\sdl\glMatrixIndexPointerARB(input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:3984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3984) · [LMX adapter: image.lm2:26967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26967) · [gl.xml:17788](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17788)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1337f3ecdd5ba7d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21195)

  **Call shape [`glNormalFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21195):**

  ```lm2
  image\gpu\sdl\glNormalFormatNV(input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11919) · [LMX adapter: image.lm2:21176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21176) · [gl.xml:19800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88811f0a3bf36f24).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalPointer`](../../docs/core_catalog/bindings/image.lm2#L22521)

  **Call shape [`glNormalPointer`](../../docs/core_catalog/bindings/image.lm2#L22521):**

  ```lm2
  image\gpu\sdl\glNormalPointer(input_type input_stride input_ptr)
  ```

  Source: [SDL_opengl.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1166) · [LMX adapter: image.lm2:22500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22500) · [glNormalPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormalPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26762b4d988fddd6).

  **Further reading:** [DevDocs: glNormalPointer](https://devdocs.io/opengl~2.1/glnormalpointer.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22150)

  **Call shape [`glNormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22150):**

  ```lm2
  image\gpu\sdl\glNormalPointerEXT(input_type input_stride input_count input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9082) · [LMX adapter: image.lm2:22132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22132) · [gl.xml:19821](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19821)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81634215e578e724).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20618)

  **Call shape [`glNormalPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20618):**

  ```lm2
  image\gpu\sdl\glNormalPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9525) · [LMX adapter: image.lm2:20591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20591) · [gl.xml:19828](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19828)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f64d81578e84bb09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L25076)

  **Call shape [`glNormalPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L25076):**

  ```lm2
  image\gpu\sdl\glNormalPointervINTEL(input_type input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9607) · [LMX adapter: image.lm2:25069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25069) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_506137fac60ccb52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/image.lm2#L22219)

  **Call shape [`glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/image.lm2#L22219):**

  ```lm2
  image\gpu\sdl\glReplacementCodePointerSUN(input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:13108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13108) · [LMX adapter: image.lm2:22210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22210) · [gl.xml:22608](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22608)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8794bdbc4f2e19bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/image.lm2#L8280)

  **Call shape [`glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/image.lm2#L8280):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13102) · [LMX adapter: image.lm2:8275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8275) · [gl.xml:22692](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22692)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ec91e0446a4087e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorPointer`](../../docs/core_catalog/bindings/image.lm2#L26990)

  **Call shape [`glSecondaryColorPointer`](../../docs/core_catalog/bindings/image.lm2#L26990):**

  ```lm2
  image\gpu\sdl\glSecondaryColorPointer(input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-741) · [LMX adapter: image.lm2:26967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26967) · [glSecondaryColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColorPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_314423dc95e8251f).

  **Further reading:** [DevDocs: glSecondaryColorPointer](https://devdocs.io/opengl~2.1/glsecondarycolorpointer.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L27002)

  **Call shape [`glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L27002):**

  ```lm2
  image\gpu\sdl\glSecondaryColorPointerEXT(input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:8373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8373) · [LMX adapter: image.lm2:26967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26967) · [glSecondaryColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColorPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bee7a3a049af0028).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26874)

  **Call shape [`glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26874):**

  ```lm2
  image\gpu\sdl\glSecondaryColorPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9521) · [LMX adapter: image.lm2:26852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26852) · [gl.xml:23342](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23342)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26e6b29104a375a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4140)

  **Call shape [`glTangent3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4140):**

  ```lm2
  image\gpu\sdl\glTangent3bEXT(input_tx input_ty input_tz)
  ```

  Source: [SDL_opengl_glext.h:7002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7002) · [LMX adapter: image.lm2:4133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4133) · [gl.xml:23772](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23772)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd040758ebbe4613).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L47332)

  **Call shape [`glTangent3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L47332):**

  ```lm2
  image\gpu\sdl\glTangent3bvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7003) · [LMX adapter: image.lm2:47312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47312) · [gl.xml:23779](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23779)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43b5e09f4dac1238).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4523)

  **Call shape [`glTangent3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4523):**

  ```lm2
  image\gpu\sdl\glTangent3dEXT(input_tx input_ty input_tz)
  ```

  Source: [SDL_opengl_glext.h:7004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7004) · [LMX adapter: image.lm2:4516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4516) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e73fae24ec17d913).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L47480)

  **Call shape [`glTangent3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L47480):**

  ```lm2
  image\gpu\sdl\glTangent3dvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7005) · [LMX adapter: image.lm2:47460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47460) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_898e9ed68a86bd81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6549)

  **Call shape [`glTangent3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6549):**

  ```lm2
  image\gpu\sdl\glTangent3fEXT(input_tx input_ty input_tz)
  ```

  Source: [SDL_opengl_glext.h:7006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7006) · [LMX adapter: image.lm2:6542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6542) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4bd04c99cb076b24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47933)

  **Call shape [`glTangent3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47933):**

  ```lm2
  image\gpu\sdl\glTangent3fvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7007) · [LMX adapter: image.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47913) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1abec843f5235aed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7336)

  **Call shape [`glTangent3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7336):**

  ```lm2
  image\gpu\sdl\glTangent3iEXT(input_tx input_ty input_tz)
  ```

  Source: [SDL_opengl_glext.h:7008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7008) · [LMX adapter: image.lm2:7329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7329) · [gl.xml:23805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_091fe49baded62d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L48188)

  **Call shape [`glTangent3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L48188):**

  ```lm2
  image\gpu\sdl\glTangent3ivEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7009) · [LMX adapter: image.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48168) · [gl.xml:23812](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23812)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0ecaa80131ad0d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7672)

  **Call shape [`glTangent3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7672):**

  ```lm2
  image\gpu\sdl\glTangent3sEXT(input_tx input_ty input_tz)
  ```

  Source: [SDL_opengl_glext.h:7010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7010) · [LMX adapter: image.lm2:7665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7665) · [gl.xml:23816](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23816)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86faefecb7628446).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3svEXT`](../../docs/core_catalog/bindings/image.lm2#L48356)

  **Call shape [`glTangent3svEXT`](../../docs/core_catalog/bindings/image.lm2#L48356):**

  ```lm2
  image\gpu\sdl\glTangent3svEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7011) · [LMX adapter: image.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48336) · [gl.xml:23823](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23823)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85b60b52085e9f64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangentPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22205)

  **Call shape [`glTangentPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22205):**

  ```lm2
  image\gpu\sdl\glTangentPointerEXT(input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:7022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7022) · [LMX adapter: image.lm2:22175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22175) · [gl.xml:23827](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23827)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f3407664357eb1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUnlockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L46667)

  **Call shape [`glUnlockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L46667):**

  ```lm2
  image\gpu\sdl\glUnlockArraysEXT()
  ```

  Source: [SDL_opengl_glext.h:6907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6907) · [LMX adapter: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46482)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1c45948c20b1b55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L9286)

  **Call shape [`glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L9286):**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribBinding(input_vaobj input_attribindex input_bindingindex)
  ```

  Source: [SDL_opengl_glext.h:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3100) · [LMX adapter: image.lm2:9278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9278) · [glVertexAttribBinding.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribBinding.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e24088ee2899d6d9).

  **Further reading:** [DevDocs: glVertexArrayAttribBinding](https://devdocs.io/opengl~4/glvertexattribbinding.xhtml#glVertexArrayAttribBinding) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L41471)

  **Call shape [`glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L41471):**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribFormat(input_vaobj input_attribindex input_size input_type input_normalized input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3101) · [LMX adapter: image.lm2:41454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41454) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fea6f8831e627e6b).

  **Further reading:** [DevDocs: glVertexArrayAttribFormat](https://devdocs.io/opengl~4/glvertexattribformat.xhtml#glVertexArrayAttribFormat) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L41548)

  **Call shape [`glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L41548):**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribIFormat(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:3102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3102) · [LMX adapter: image.lm2:41535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41535) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fa61031125043eb).

  **Further reading:** [DevDocs: glVertexArrayAttribIFormat](https://devdocs.io/opengl~4/glvertexattribformat.xhtml#glVertexArrayAttribIFormat) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L41558)

  **Call shape [`glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L41558):**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribLFormat(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3103) · [LMX adapter: image.lm2:41535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41535) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc0ca970f0adad39).

  **Further reading:** [DevDocs: glVertexArrayAttribLFormat](https://devdocs.io/opengl~4/glvertexattribformat.xhtml#glVertexArrayAttribLFormat) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L9304)

  **Call shape [`glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L9304):**

  ```lm2
  image\gpu\sdl\glVertexArrayBindingDivisor(input_vaobj input_bindingindex input_divisor)
  ```

  Source: [SDL_opengl_glext.h:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3104) · [LMX adapter: image.lm2:9297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9297) · [glVertexBindingDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexBindingDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1a1a3eb2011fb04).

  **Further reading:** [DevDocs: glVertexArrayBindingDivisor](https://devdocs.io/opengl~4/glvertexbindingdivisor.xhtml#glVertexArrayBindingDivisor) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41500)

  **Call shape [`glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41500):**

  ```lm2
  image\gpu\sdl\glVertexArrayColorOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7553) · [LMX adapter: image.lm2:41486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41486) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79b75d7fac88dfff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41702)

  **Call shape [`glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41702):**

  ```lm2
  image\gpu\sdl\glVertexArrayEdgeFlagOffsetEXT(input_vaobj input_buffer input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7554) · [LMX adapter: image.lm2:41692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41692) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d56cfc18a68e6e22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41027)

  **Call shape [`glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41027):**

  ```lm2
  image\gpu\sdl\glVertexArrayFogCoordOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7559) · [LMX adapter: image.lm2:41015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41015) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_193ffc2fca927a36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41036)

  **Call shape [`glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41036):**

  ```lm2
  image\gpu\sdl\glVertexArrayIndexOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7555) · [LMX adapter: image.lm2:41015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41015) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5aea8fb928ddbe1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41045)

  **Call shape [`glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41045):**

  ```lm2
  image\gpu\sdl\glVertexArrayNormalOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7556) · [LMX adapter: image.lm2:41015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41015) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_840a0718b91b970c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18650)

  **Call shape [`glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18650):**

  ```lm2
  image\gpu\sdl\glVertexArrayParameteriAPPLE(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6282) · [LMX adapter: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a25bebd1c8676577).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29228)

  **Call shape [`glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29228):**

  ```lm2
  image\gpu\sdl\glVertexArrayRangeAPPLE(input_length input_pointer)
  ```

  Source: [SDL_opengl_glext.h:6280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6280) · [LMX adapter: image.lm2:29215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29215) · [gl.xml:27162](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27162)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2395091a3bb60e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L29196)

  **Call shape [`glVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L29196):**

  ```lm2
  image\gpu\sdl\glVertexArrayRangeNV(input_length input_pointer)
  ```

  Source: [SDL_opengl_glext.h:11824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11824) · [LMX adapter: image.lm2:29189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29189) · [gl.xml:27167](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27167)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3f135eeca126325).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41510)

  **Call shape [`glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41510):**

  ```lm2
  image\gpu\sdl\glVertexArraySecondaryColorOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7560) · [LMX adapter: image.lm2:41486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41486) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_464de3e6431a5026).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/image.lm2#L9293)

  **Call shape [`glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/image.lm2#L9293):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribBindingEXT(input_vaobj input_attribindex input_bindingindex)
  ```

  Source: [SDL_opengl_glext.h:7605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7605) · [LMX adapter: image.lm2:9278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9278) · [gl.xml:27190](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27190)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07838133c312bdb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9332)

  **Call shape [`glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9332):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribDivisorEXT(input_vaobj input_index input_divisor)
  ```

  Source: [SDL_opengl_glext.h:7609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7609) · [LMX adapter: image.lm2:9325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9325) · [gl.xml:27196](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27196)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3fbbe09c96ab96a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41481)

  **Call shape [`glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41481):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribFormatEXT(input_vaobj input_attribindex input_size input_type input_normalized input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:7602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7602) · [LMX adapter: image.lm2:41454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41454) · [gl.xml:27202](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27202)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1baa6405ba5c309b).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41567)

  **Call shape [`glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41567):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribIFormatEXT(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:7603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7603) · [LMX adapter: image.lm2:41535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41535) · [gl.xml:27211](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27211)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c6fd254329acbaf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42083)

  **Call shape [`glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42083):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribIOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7562) · [LMX adapter: image.lm2:42068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42068) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9ce814eebc5bc48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41576)

  **Call shape [`glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41576):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribLFormatEXT(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:7604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7604) · [LMX adapter: image.lm2:41535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41535) · [gl.xml:27229](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27229)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dacfda274968cd24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42094)

  **Call shape [`glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42094):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribLOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7607) · [LMX adapter: image.lm2:42068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42068) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2289b502962ece19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42063)

  **Call shape [`glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42063):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_normalized input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7561) · [LMX adapter: image.lm2:42046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42046) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_568e5a09698d2293).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9311)

  **Call shape [`glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9311):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexBindingDivisorEXT(input_vaobj input_bindingindex input_divisor)
  ```

  Source: [SDL_opengl_glext.h:7606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7606) · [LMX adapter: image.lm2:9297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9297) · [gl.xml:27258](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27258)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ca577d40080bce7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41530)

  **Call shape [`glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41530):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7552) · [LMX adapter: image.lm2:41486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41486) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d32b59f482bb2636).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-attributes"></a>
### Vertex attribute values

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Vertex-attribute index. |
| `x` | Attribute components or component array; the method name specifies the component count. |
| `points`, `size`, `stride`, `order`, `u1`, `u2`, `v1`, `v2`, `uorder`, `vorder`, `ustride`, `vstride` | Evaluator control points: component count, strides in elements, control-point counts and parameter-domain bounds. |

- [`image\gpu\glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40860)

  **Call shape [`glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40860):**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib1dAPPLE(input_index input_size input_u1 input_u2 input_stride input_order input_points)
  ```

  Source: [SDL_opengl_glext.h:6309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6309) · [LMX adapter: image.lm2:40846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40846) · [gl.xml:17678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17678)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b0e9bfa885ea6d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L41406)

  **Call shape [`glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L41406):**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib1fAPPLE(input_index input_size input_u1 input_u2 input_stride input_order input_points)
  ```

  Source: [SDL_opengl_glext.h:6310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6310) · [LMX adapter: image.lm2:41392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41392) · [gl.xml:17688](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17688)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0431be5d4e1ed243).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40841)

  **Call shape [`glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40841):**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib2dAPPLE(input_index input_size input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Source: [SDL_opengl_glext.h:6311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6311) · [LMX adapter: image.lm2:40821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40821) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8246809d500473ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L41387)

  **Call shape [`glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L41387):**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib2fAPPLE(input_index input_size input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Source: [SDL_opengl_glext.h:6312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6312) · [LMX adapter: image.lm2:41367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41367) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9f7a0b2c953581e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1d`](../../docs/core_catalog/bindings/image.lm2#L30670)

  **Call shape [`glVertexAttrib1d`](../../docs/core_catalog/bindings/image.lm2#L30670):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1d(input_index input_x)
  ```

  <a id="worked-capi_8f71de77518eccec"></a>
  **LMX example · `glVertexAttrib1d`**

  Count calls to `glVertexAttrib1d` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glVertexAttrib1d(index x)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1096) · [LMX adapter: image.lm2:30663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30663) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f71de77518eccec).

  **Further reading:** [DevDocs: glVertexAttrib1d](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib1d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1dARB`](../../docs/core_catalog/bindings/image.lm2#L30676)

  **Call shape [`glVertexAttrib1dARB`](../../docs/core_catalog/bindings/image.lm2#L30676):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dARB(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:5116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5116) · [LMX adapter: image.lm2:30663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30663) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0dbfeaeecd02ffe8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1dNV`](../../docs/core_catalog/bindings/image.lm2#L30682)

  **Call shape [`glVertexAttrib1dNV`](../../docs/core_catalog/bindings/image.lm2#L30682):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dNV(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:12107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12107) · [LMX adapter: image.lm2:30663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30663) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c20178680d80c71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-vertex"></a>
### Vertex coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Vertex coordinates as components or an array; w is the homogeneous coordinate. |
| `stream` | Extension vertex-stream index. |
| `nx`, `ny`, `nz`, `r`, `g`, `b`, `a`, `rc`, `c` | Normal and color in combined vertex-submission methods. |
| `mode`, `n` | Primitive mode, value count/type and vertex-blending parameters; weight is a blending weight. |

- [`image\gpu\glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/image.lm2#L5351)

  **Call shape [`glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/image.lm2#L5351):**

  ```lm2
  image\gpu\sdl\glClientActiveVertexStreamATI(input_stream)
  ```

  Source: [SDL_opengl_glext.h:6761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6761) · [LMX adapter: image.lm2:5346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5346) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_accf8bf85d2ce529).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6363)

  **Call shape [`glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6363):**

  ```lm2
  image\gpu\sdl\glColor3fVertex3fSUN(input_r input_g input_b input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13159) · [LMX adapter: image.lm2:6353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6353) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f9811abacd0ee505).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47783)

  **Call shape [`glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47783):**

  ```lm2
  image\gpu\sdl\glColor3fVertex3fvSUN(input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13160) · [LMX adapter: image.lm2:47777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47777) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bfb3303d2c52023).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6282)

  **Call shape [`glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6282):**

  ```lm2
  image\gpu\sdl\glColor4fNormal3fVertex3fSUN(input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13163) · [LMX adapter: image.lm2:6268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6268) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_adaf3d799809e93a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47759)

  **Call shape [`glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47759):**

  ```lm2
  image\gpu\sdl\glColor4fNormal3fVertex3fvSUN(input_c input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13164) · [LMX adapter: image.lm2:47752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47752) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7d6c8b07cd630d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/image.lm2#L30360)

  **Call shape [`glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/image.lm2#L30360):**

  ```lm2
  image\gpu\sdl\glColor4ubVertex2fSUN(input_r input_g input_b input_a input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:13155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13155) · [LMX adapter: image.lm2:30349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30349) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_447bf5bab5af81ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46222)

  **Call shape [`glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46222):**

  ```lm2
  image\gpu\sdl\glColor4ubVertex2fvSUN(input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13156) · [LMX adapter: image.lm2:46215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46215) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5789595ac38beecd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L30377)

  **Call shape [`glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L30377):**

  ```lm2
  image\gpu\sdl\glColor4ubVertex3fSUN(input_r input_g input_b input_a input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13157) · [LMX adapter: image.lm2:30365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30365) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fdcbce86a23175e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46228)

  **Call shape [`glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46228):**

  ```lm2
  image\gpu\sdl\glColor4ubVertex3fvSUN(input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13158) · [LMX adapter: image.lm2:46215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46215) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36559bd2096a4a7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6264)

  **Call shape [`glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6264):**

  ```lm2
  image\gpu\sdl\glNormal3fVertex3fSUN(input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13161) · [LMX adapter: image.lm2:6254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b5fca7b7ee654cdd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47825)

  **Call shape [`glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47825):**

  ```lm2
  image\gpu\sdl\glNormal3fVertex3fvSUN(input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13162) · [LMX adapter: image.lm2:47819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47819) · [gl.xml:19738](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9ff74c8dc6dcdbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProvokingVertex`](../../docs/core_catalog/bindings/image.lm2#L5042)

  **Call shape [`glProvokingVertex`](../../docs/core_catalog/bindings/image.lm2#L5042):**

  ```lm2
  image\gpu\sdl\glProvokingVertex(input_mode)
  ```

  Source: [SDL_opengl_glext.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1773) · [LMX adapter: image.lm2:5001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5001) · [glProvokingVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProvokingVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_736b37e5097d07ac).

  **Further reading:** [DevDocs: glProvokingVertex](https://devdocs.io/opengl~4/glprovokingvertex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProvokingVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L5047)

  **Call shape [`glProvokingVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L5047):**

  ```lm2
  image\gpu\sdl\glProvokingVertexEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:8307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8307) · [LMX adapter: image.lm2:5001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5001) · [glProvokingVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProvokingVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c504707a6d72753a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35728)

  **Call shape [`glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35728):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor3fVertex3fSUN(input_rc input_r input_g input_b input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13183) · [LMX adapter: image.lm2:35716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35716) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc3cf8186bfdcd73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46271)

  **Call shape [`glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46271):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor3fVertex3fvSUN(input_rc input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13184) · [LMX adapter: image.lm2:46263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46263) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b900ad2f5b808287).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35772)

  **Call shape [`glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35772):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4fNormal3fVertex3fSUN(input_rc input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13187) · [LMX adapter: image.lm2:35756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35756) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfeee3a1962ee87e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46324)

  **Call shape [`glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46324):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4fNormal3fVertex3fvSUN(input_rc input_c input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13188) · [LMX adapter: image.lm2:46315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46315) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c3c6028eb58308d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L40624)

  **Call shape [`glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L40624):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4ubVertex3fSUN(input_rc input_r input_g input_b input_a input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13181) · [LMX adapter: image.lm2:40610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40610) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b7111bc26a07bd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46351)

  **Call shape [`glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46351):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4ubVertex3fvSUN(input_rc input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13182) · [LMX adapter: image.lm2:46342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46342) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4525aff478449b37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35712)

  **Call shape [`glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35712):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiNormal3fVertex3fSUN(input_rc input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13185) · [LMX adapter: image.lm2:35700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35700) · [gl.xml:22676](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22676)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb3789c39555ece9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46283)

  **Call shape [`glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46283):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiNormal3fVertex3fvSUN(input_rc input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13186) · [LMX adapter: image.lm2:46275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46275) · [gl.xml:22686](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22686)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c93efc599aed336c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35597)

  **Call shape [`glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35597):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiVertex3fSUN(input_rc input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13179) · [LMX adapter: image.lm2:35588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35588) · [gl.xml:22754](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22754)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c40dfe387f115ea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46258)

  **Call shape [`glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L46258):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiVertex3fvSUN(input_rc input_v)
  ```

  Source: [SDL_opengl_glext.h:13180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13180) · [LMX adapter: image.lm2:46251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46251) · [gl.xml:22761](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22761)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7da00dccb0b96fa7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2bOES`](../../docs/core_catalog/bindings/image.lm2#L4150)

  **Call shape [`glVertex2bOES`](../../docs/core_catalog/bindings/image.lm2#L4150):**

  ```lm2
  image\gpu\sdl\glVertex2bOES(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5394) · [LMX adapter: image.lm2:4144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ea58ae82cb352ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2bvOES`](../../docs/core_catalog/bindings/image.lm2#L47296)

  **Call shape [`glVertex2bvOES`](../../docs/core_catalog/bindings/image.lm2#L47296):**

  ```lm2
  image\gpu\sdl\glVertex2bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5395) · [LMX adapter: image.lm2:47270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47270) · [gl.xml:26825](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26825)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdc44ed6b504b285).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2d`](../../docs/core_catalog/bindings/image.lm2#L4597)

  **Call shape [`glVertex2d`](../../docs/core_catalog/bindings/image.lm2#L4597):**

  ```lm2
  image\gpu\sdl\glVertex2d(input_x input_y)
  ```

  Source: [SDL_opengl.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-973) · [LMX adapter: image.lm2:4583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4583) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86eee33f29c9ab74).

  **Further reading:** [DevDocs: glVertex2d](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2dv`](../../docs/core_catalog/bindings/image.lm2#L47591)

  **Call shape [`glVertex2dv`](../../docs/core_catalog/bindings/image.lm2#L47591):**

  ```lm2
  image\gpu\sdl\glVertex2dv(input_v)
  ```

  Source: [SDL_opengl.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-988) · [LMX adapter: image.lm2:47525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47525) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17570399836d4525).

  **Further reading:** [DevDocs: glVertex2dv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2f`](../../docs/core_catalog/bindings/image.lm2#L6675)

  **Call shape [`glVertex2f`](../../docs/core_catalog/bindings/image.lm2#L6675):**

  ```lm2
  image\gpu\sdl\glVertex2f(input_x input_y)
  ```

  Source: [SDL_opengl.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-974) · [LMX adapter: image.lm2:6661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6661) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d779d0c41bfed72f).

  **Further reading:** [DevDocs: glVertex2f](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2fv`](../../docs/core_catalog/bindings/image.lm2#L48044)

  **Call shape [`glVertex2fv`](../../docs/core_catalog/bindings/image.lm2#L48044):**

  ```lm2
  image\gpu\sdl\glVertex2fv(input_v)
  ```

  Source: [SDL_opengl.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-989) · [LMX adapter: image.lm2:47978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47978) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50006defa337b7d6).

  **Further reading:** [DevDocs: glVertex2fv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2hNV`](../../docs/core_catalog/bindings/image.lm2#L6895)

  **Call shape [`glVertex2hNV`](../../docs/core_catalog/bindings/image.lm2#L6895):**

  ```lm2
  image\gpu\sdl\glVertex2hNV(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:10585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10585) · [LMX adapter: image.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6889)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e956dfb262302351).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2hvNV`](../../docs/core_catalog/bindings/image.lm2#L48124)

  **Call shape [`glVertex2hvNV`](../../docs/core_catalog/bindings/image.lm2#L48124):**

  ```lm2
  image\gpu\sdl\glVertex2hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10586) · [LMX adapter: image.lm2:48079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48079)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2780e4509ef81b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2i`](../../docs/core_catalog/bindings/image.lm2#L7388)

  **Call shape [`glVertex2i`](../../docs/core_catalog/bindings/image.lm2#L7388):**

  ```lm2
  image\gpu\sdl\glVertex2i(input_x input_y)
  ```

  Source: [SDL_opengl.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-975) · [LMX adapter: image.lm2:7374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7374) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a14aeeb9f79d1e66).

  **Further reading:** [DevDocs: glVertex2i](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2iv`](../../docs/core_catalog/bindings/image.lm2#L48299)

  **Call shape [`glVertex2iv`](../../docs/core_catalog/bindings/image.lm2#L48299):**

  ```lm2
  image\gpu\sdl\glVertex2iv(input_v)
  ```

  Source: [SDL_opengl.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-990) · [LMX adapter: image.lm2:48233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48233) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38d636274f5094c9).

  **Further reading:** [DevDocs: glVertex2iv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2s`](../../docs/core_catalog/bindings/image.lm2#L7724)

  **Call shape [`glVertex2s`](../../docs/core_catalog/bindings/image.lm2#L7724):**

  ```lm2
  image\gpu\sdl\glVertex2s(input_x input_y)
  ```

  Source: [SDL_opengl.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-976) · [LMX adapter: image.lm2:7710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7710) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b4bbcee0de94207).

  **Further reading:** [DevDocs: glVertex2s](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2sv`](../../docs/core_catalog/bindings/image.lm2#L48467)

  **Call shape [`glVertex2sv`](../../docs/core_catalog/bindings/image.lm2#L48467):**

  ```lm2
  image\gpu\sdl\glVertex2sv(input_v)
  ```

  Source: [SDL_opengl.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-991) · [LMX adapter: image.lm2:48401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48401) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b7ecfcd769239d6).

  **Further reading:** [DevDocs: glVertex2sv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2xOES`](../../docs/core_catalog/bindings/image.lm2#L5921)

  **Call shape [`glVertex2xOES`](../../docs/core_catalog/bindings/image.lm2#L5921):**

  ```lm2
  image\gpu\sdl\glVertex2xOES(input_x)
  ```

  <a id="worked-capi_8621fba28d09bb72"></a>
  **LMX example · `glVertex2xOES`**

  Count calls to `glVertex2xOES` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glVertex2xOES(x)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:5622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5622) · [LMX adapter: image.lm2:5916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5916)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8621fba28d09bb72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47691)

  **Call shape [`glVertex2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47691):**

  ```lm2
  image\gpu\sdl\glVertex2xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5623) · [LMX adapter: image.lm2:47631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47631) · [gl.xml:26888](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26888)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a8fbf9d4a432792).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3bOES`](../../docs/core_catalog/bindings/image.lm2#L4161)

  **Call shape [`glVertex3bOES`](../../docs/core_catalog/bindings/image.lm2#L4161):**

  ```lm2
  image\gpu\sdl\glVertex3bOES(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5396) · [LMX adapter: image.lm2:4154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4154)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c2328c9c967c483).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3bvOES`](../../docs/core_catalog/bindings/image.lm2#L47302)

  **Call shape [`glVertex3bvOES`](../../docs/core_catalog/bindings/image.lm2#L47302):**

  ```lm2
  image\gpu\sdl\glVertex3bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5397) · [LMX adapter: image.lm2:47270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47270) · [gl.xml:26898](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_686c9c41dd616a83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3d`](../../docs/core_catalog/bindings/image.lm2#L4657)

  **Call shape [`glVertex3d`](../../docs/core_catalog/bindings/image.lm2#L4657):**

  ```lm2
  image\gpu\sdl\glVertex3d(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-978) · [LMX adapter: image.lm2:4626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4626) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8023d23b9689d67).

  **Further reading:** [DevDocs: glVertex3d](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3dv`](../../docs/core_catalog/bindings/image.lm2#L47597)

  **Call shape [`glVertex3dv`](../../docs/core_catalog/bindings/image.lm2#L47597):**

  ```lm2
  image\gpu\sdl\glVertex3dv(input_v)
  ```

  Source: [SDL_opengl.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-993) · [LMX adapter: image.lm2:47525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47525) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c527b2539feb3891).

  **Further reading:** [DevDocs: glVertex3dv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3f`](../../docs/core_catalog/bindings/image.lm2#L6735)

  **Call shape [`glVertex3f`](../../docs/core_catalog/bindings/image.lm2#L6735):**

  ```lm2
  image\gpu\sdl\glVertex3f(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-979) · [LMX adapter: image.lm2:6704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6704) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a7b2f6a1ca5740a).

  **Further reading:** [DevDocs: glVertex3f](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3fv`](../../docs/core_catalog/bindings/image.lm2#L48050)

  **Call shape [`glVertex3fv`](../../docs/core_catalog/bindings/image.lm2#L48050):**

  ```lm2
  image\gpu\sdl\glVertex3fv(input_v)
  ```

  Source: [SDL_opengl.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-994) · [LMX adapter: image.lm2:47978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47978) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90dbd1affde6f853).

  **Further reading:** [DevDocs: glVertex3fv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3hNV`](../../docs/core_catalog/bindings/image.lm2#L6906)

  **Call shape [`glVertex3hNV`](../../docs/core_catalog/bindings/image.lm2#L6906):**

  ```lm2
  image\gpu\sdl\glVertex3hNV(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:10587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10587) · [LMX adapter: image.lm2:6899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6899)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6517e786b7304864).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3hvNV`](../../docs/core_catalog/bindings/image.lm2#L48129)

  **Call shape [`glVertex3hvNV`](../../docs/core_catalog/bindings/image.lm2#L48129):**

  ```lm2
  image\gpu\sdl\glVertex3hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10588) · [LMX adapter: image.lm2:48079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48079)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04ff770ec9051240).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3i`](../../docs/core_catalog/bindings/image.lm2#L7434)

  **Call shape [`glVertex3i`](../../docs/core_catalog/bindings/image.lm2#L7434):**

  ```lm2
  image\gpu\sdl\glVertex3i(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-980) · [LMX adapter: image.lm2:7417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7417) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e6afe6aaf885d91).

  **Further reading:** [DevDocs: glVertex3i](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3iv`](../../docs/core_catalog/bindings/image.lm2#L48305)

  **Call shape [`glVertex3iv`](../../docs/core_catalog/bindings/image.lm2#L48305):**

  ```lm2
  image\gpu\sdl\glVertex3iv(input_v)
  ```

  Source: [SDL_opengl.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-995) · [LMX adapter: image.lm2:48233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48233) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_575523ba2ee8eb8c).

  **Further reading:** [DevDocs: glVertex3iv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3s`](../../docs/core_catalog/bindings/image.lm2#L7770)

  **Call shape [`glVertex3s`](../../docs/core_catalog/bindings/image.lm2#L7770):**

  ```lm2
  image\gpu\sdl\glVertex3s(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-981) · [LMX adapter: image.lm2:7753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7753) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c48454505699824).

  **Further reading:** [DevDocs: glVertex3s](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3sv`](../../docs/core_catalog/bindings/image.lm2#L48473)

  **Call shape [`glVertex3sv`](../../docs/core_catalog/bindings/image.lm2#L48473):**

  ```lm2
  image\gpu\sdl\glVertex3sv(input_v)
  ```

  Source: [SDL_opengl.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-996) · [LMX adapter: image.lm2:48401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48401) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f587a7c3fd20854d).

  **Further reading:** [DevDocs: glVertex3sv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3xOES`](../../docs/core_catalog/bindings/image.lm2#L5947)

  **Call shape [`glVertex3xOES`](../../docs/core_catalog/bindings/image.lm2#L5947):**

  ```lm2
  image\gpu\sdl\glVertex3xOES(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5624) · [LMX adapter: image.lm2:5935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5935)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9db4c6ef481af5c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47697)

  **Call shape [`glVertex3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47697):**

  ```lm2
  image\gpu\sdl\glVertex3xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5625) · [LMX adapter: image.lm2:47631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47631) · [gl.xml:26967](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26967)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_765f992981e53ddc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4bOES`](../../docs/core_catalog/bindings/image.lm2#L4173)

  **Call shape [`glVertex4bOES`](../../docs/core_catalog/bindings/image.lm2#L4173):**

  ```lm2
  image\gpu\sdl\glVertex4bOES(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5398) · [LMX adapter: image.lm2:4165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4165)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_460b2218c3e824e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4bvOES`](../../docs/core_catalog/bindings/image.lm2#L47308)

  **Call shape [`glVertex4bvOES`](../../docs/core_catalog/bindings/image.lm2#L47308):**

  ```lm2
  image\gpu\sdl\glVertex4bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5399) · [LMX adapter: image.lm2:47270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47270) · [gl.xml:26978](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26978)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_18ada81599f7df24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4d`](../../docs/core_catalog/bindings/image.lm2#L4693)

  **Call shape [`glVertex4d`](../../docs/core_catalog/bindings/image.lm2#L4693):**

  ```lm2
  image\gpu\sdl\glVertex4d(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-983) · [LMX adapter: image.lm2:4673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4673) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_354d7b773bdec625).

  **Further reading:** [DevDocs: glVertex4d](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4dv`](../../docs/core_catalog/bindings/image.lm2#L47603)

  **Call shape [`glVertex4dv`](../../docs/core_catalog/bindings/image.lm2#L47603):**

  ```lm2
  image\gpu\sdl\glVertex4dv(input_v)
  ```

  Source: [SDL_opengl.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-998) · [LMX adapter: image.lm2:47525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47525) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bd97d294e68e940).

  **Further reading:** [DevDocs: glVertex4dv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4f`](../../docs/core_catalog/bindings/image.lm2#L6771)

  **Call shape [`glVertex4f`](../../docs/core_catalog/bindings/image.lm2#L6771):**

  ```lm2
  image\gpu\sdl\glVertex4f(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-984) · [LMX adapter: image.lm2:6751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6751) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d148d56a7dd87859).

  **Further reading:** [DevDocs: glVertex4f](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4fv`](../../docs/core_catalog/bindings/image.lm2#L48056)

  **Call shape [`glVertex4fv`](../../docs/core_catalog/bindings/image.lm2#L48056):**

  ```lm2
  image\gpu\sdl\glVertex4fv(input_v)
  ```

  Source: [SDL_opengl.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-999) · [LMX adapter: image.lm2:47978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47978) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1b1677e1abede90).

  **Further reading:** [DevDocs: glVertex4fv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4hNV`](../../docs/core_catalog/bindings/image.lm2#L6918)

  **Call shape [`glVertex4hNV`](../../docs/core_catalog/bindings/image.lm2#L6918):**

  ```lm2
  image\gpu\sdl\glVertex4hNV(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10589) · [LMX adapter: image.lm2:6910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6910)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de65cd3219ce1a3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4hvNV`](../../docs/core_catalog/bindings/image.lm2#L48134)

  **Call shape [`glVertex4hvNV`](../../docs/core_catalog/bindings/image.lm2#L48134):**

  ```lm2
  image\gpu\sdl\glVertex4hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10590) · [LMX adapter: image.lm2:48079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48079)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c91aa1d4d0bfdec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4i`](../../docs/core_catalog/bindings/image.lm2#L7470)

  **Call shape [`glVertex4i`](../../docs/core_catalog/bindings/image.lm2#L7470):**

  ```lm2
  image\gpu\sdl\glVertex4i(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-985) · [LMX adapter: image.lm2:7450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7450) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3fad7b4f4e49712).

  **Further reading:** [DevDocs: glVertex4i](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4iv`](../../docs/core_catalog/bindings/image.lm2#L48311)

  **Call shape [`glVertex4iv`](../../docs/core_catalog/bindings/image.lm2#L48311):**

  ```lm2
  image\gpu\sdl\glVertex4iv(input_v)
  ```

  Source: [SDL_opengl.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1000) · [LMX adapter: image.lm2:48233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48233) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46ad88673a0b9a21).

  **Further reading:** [DevDocs: glVertex4iv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4s`](../../docs/core_catalog/bindings/image.lm2#L7806)

  **Call shape [`glVertex4s`](../../docs/core_catalog/bindings/image.lm2#L7806):**

  ```lm2
  image\gpu\sdl\glVertex4s(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-986) · [LMX adapter: image.lm2:7786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7786) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84b03d064834acf3).

  **Further reading:** [DevDocs: glVertex4s](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4sv`](../../docs/core_catalog/bindings/image.lm2#L48479)

  **Call shape [`glVertex4sv`](../../docs/core_catalog/bindings/image.lm2#L48479):**

  ```lm2
  image\gpu\sdl\glVertex4sv(input_v)
  ```

  Source: [SDL_opengl.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1001) · [LMX adapter: image.lm2:48401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48401) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e2254eba757fbd0).

  **Further reading:** [DevDocs: glVertex4sv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4xOES`](../../docs/core_catalog/bindings/image.lm2#L5979)

  **Call shape [`glVertex4xOES`](../../docs/core_catalog/bindings/image.lm2#L5979):**

  ```lm2
  image\gpu\sdl\glVertex4xOES(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5626) · [LMX adapter: image.lm2:5951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5951)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de10bff65ea26cc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47703)

  **Call shape [`glVertex4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47703):**

  ```lm2
  image\gpu\sdl\glVertex4xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5627) · [LMX adapter: image.lm2:47631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47631) · [gl.xml:27053](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27053)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9affc282caf0530).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-directions"></a>
### Normals and binormals

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `nx`, `ny`, `nz`, `bx`, `by`, `bz`, `v`, `coords` | Normal/binormal components or a three-component array. |
| `stream`, `type` | Vertex-stream index and component representation. |

- [`image\gpu\glBinormal3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4022)

  **Call shape [`glBinormal3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4022):**

  ```lm2
  image\gpu\sdl\glBinormal3bEXT(input_bx input_by input_bz)
  ```

  Source: [SDL_opengl_glext.h:7012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7012) · [LMX adapter: image.lm2:4015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4015)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfb5a4dcaef1e103).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L47317)

  **Call shape [`glBinormal3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L47317):**

  ```lm2
  image\gpu\sdl\glBinormal3bvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7013) · [LMX adapter: image.lm2:47312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47312)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_050570eb1e1e0652).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4334)

  **Call shape [`glBinormal3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4334):**

  ```lm2
  image\gpu\sdl\glBinormal3dEXT(input_bx input_by input_bz)
  ```

  Source: [SDL_opengl_glext.h:7014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7014) · [LMX adapter: image.lm2:4327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4327) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0cb2ea0d2d0564a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L47465)

  **Call shape [`glBinormal3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L47465):**

  ```lm2
  image\gpu\sdl\glBinormal3dvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7015) · [LMX adapter: image.lm2:47460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47460) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9585e37e08a7e254).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6027)

  **Call shape [`glBinormal3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6027):**

  ```lm2
  image\gpu\sdl\glBinormal3fEXT(input_bx input_by input_bz)
  ```

  Source: [SDL_opengl_glext.h:7016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7016) · [LMX adapter: image.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6020) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d142182b9db01f7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47918)

  **Call shape [`glBinormal3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47918):**

  ```lm2
  image\gpu\sdl\glBinormal3fvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7017) · [LMX adapter: image.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47913) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79fb38593a1a23d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7036)

  **Call shape [`glBinormal3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7036):**

  ```lm2
  image\gpu\sdl\glBinormal3iEXT(input_bx input_by input_bz)
  ```

  Source: [SDL_opengl_glext.h:7018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7018) · [LMX adapter: image.lm2:7029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7029)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8232872c0504ec4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L48173)

  **Call shape [`glBinormal3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L48173):**

  ```lm2
  image\gpu\sdl\glBinormal3ivEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7019) · [LMX adapter: image.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48168)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ea4a3e518f033ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7534)

  **Call shape [`glBinormal3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7534):**

  ```lm2
  image\gpu\sdl\glBinormal3sEXT(input_bx input_by input_bz)
  ```

  Source: [SDL_opengl_glext.h:7020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7020) · [LMX adapter: image.lm2:7527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_000fd408fafc5464).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3svEXT`](../../docs/core_catalog/bindings/image.lm2#L48341)

  **Call shape [`glBinormal3svEXT`](../../docs/core_catalog/bindings/image.lm2#L48341):**

  ```lm2
  image\gpu\sdl\glBinormal3svEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:7021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7021) · [LMX adapter: image.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1fc20f993138be84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3b`](../../docs/core_catalog/bindings/image.lm2#L4045)

  **Call shape [`glNormal3b`](../../docs/core_catalog/bindings/image.lm2#L4045):**

  ```lm2
  image\gpu\sdl\glNormal3b(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1004) · [LMX adapter: image.lm2:4035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4035) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a719012aa2d85eec).

  **Further reading:** [DevDocs: glNormal3b](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3b) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3bv`](../../docs/core_catalog/bindings/image.lm2#L47354)

  **Call shape [`glNormal3bv`](../../docs/core_catalog/bindings/image.lm2#L47354):**

  ```lm2
  image\gpu\sdl\glNormal3bv(input_v)
  ```

  <a id="worked-capi_96a767b6a14e4d42"></a>
  **LMX example · `glNormal3bv`**

  Count calls to `glNormal3bv` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glNormal3bv(v)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1010) · [LMX adapter: image.lm2:47336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47336) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96a767b6a14e4d42).

  **Further reading:** [DevDocs: glNormal3bv](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3bv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3d`](../../docs/core_catalog/bindings/image.lm2#L4418)

  **Call shape [`glNormal3d`](../../docs/core_catalog/bindings/image.lm2#L4418):**

  ```lm2
  image\gpu\sdl\glNormal3d(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1005) · [LMX adapter: image.lm2:4408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4408) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_524e981e4912cc96).

  **Further reading:** [DevDocs: glNormal3d](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3dv`](../../docs/core_catalog/bindings/image.lm2#L47543)

  **Call shape [`glNormal3dv`](../../docs/core_catalog/bindings/image.lm2#L47543):**

  ```lm2
  image\gpu\sdl\glNormal3dv(input_v)
  ```

  Source: [SDL_opengl.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1011) · [LMX adapter: image.lm2:47525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47525) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c925ec49b34bfec2).

  **Further reading:** [DevDocs: glNormal3dv](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3f`](../../docs/core_catalog/bindings/image.lm2#L6250)

  **Call shape [`glNormal3f`](../../docs/core_catalog/bindings/image.lm2#L6250):**

  ```lm2
  image\gpu\sdl\glNormal3f(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1006) · [LMX adapter: image.lm2:6240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6240) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c7ec99452e26bc1).

  **Further reading:** [DevDocs: glNormal3f](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3fv`](../../docs/core_catalog/bindings/image.lm2#L47996)

  **Call shape [`glNormal3fv`](../../docs/core_catalog/bindings/image.lm2#L47996):**

  ```lm2
  image\gpu\sdl\glNormal3fv(input_v)
  ```

  Source: [SDL_opengl.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1012) · [LMX adapter: image.lm2:47978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47978) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3fc28f037e078ba).

  **Further reading:** [DevDocs: glNormal3fv](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3hNV`](../../docs/core_catalog/bindings/image.lm2#L6804)

  **Call shape [`glNormal3hNV`](../../docs/core_catalog/bindings/image.lm2#L6804):**

  ```lm2
  image\gpu\sdl\glNormal3hNV(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:10591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10591) · [LMX adapter: image.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6797)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28a677d489720076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3hvNV`](../../docs/core_catalog/bindings/image.lm2#L48094)

  **Call shape [`glNormal3hvNV`](../../docs/core_catalog/bindings/image.lm2#L48094):**

  ```lm2
  image\gpu\sdl\glNormal3hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10592) · [LMX adapter: image.lm2:48079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48079)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_022b4a038fa01691).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3i`](../../docs/core_catalog/bindings/image.lm2#L7214)

  **Call shape [`glNormal3i`](../../docs/core_catalog/bindings/image.lm2#L7214):**

  ```lm2
  image\gpu\sdl\glNormal3i(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1007) · [LMX adapter: image.lm2:7204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7204) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_177ba768242f5baa).

  **Further reading:** [DevDocs: glNormal3i](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3iv`](../../docs/core_catalog/bindings/image.lm2#L48251)

  **Call shape [`glNormal3iv`](../../docs/core_catalog/bindings/image.lm2#L48251):**

  ```lm2
  image\gpu\sdl\glNormal3iv(input_v)
  ```

  Source: [SDL_opengl.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1013) · [LMX adapter: image.lm2:48233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48233) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5de6e68fc8e1f2bc).

  **Further reading:** [DevDocs: glNormal3iv](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3s`](../../docs/core_catalog/bindings/image.lm2#L7567)

  **Call shape [`glNormal3s`](../../docs/core_catalog/bindings/image.lm2#L7567):**

  ```lm2
  image\gpu\sdl\glNormal3s(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1008) · [LMX adapter: image.lm2:7557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7557) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14cedbbd7bd731c1).

  **Further reading:** [DevDocs: glNormal3s](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3sv`](../../docs/core_catalog/bindings/image.lm2#L48419)

  **Call shape [`glNormal3sv`](../../docs/core_catalog/bindings/image.lm2#L48419):**

  ```lm2
  image\gpu\sdl\glNormal3sv(input_v)
  ```

  Source: [SDL_opengl.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1014) · [LMX adapter: image.lm2:48401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48401) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19ecdb7f2b32d2e5).

  **Further reading:** [DevDocs: glNormal3sv](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3xOES`](../../docs/core_catalog/bindings/image.lm2#L5753)

  **Call shape [`glNormal3xOES`](../../docs/core_catalog/bindings/image.lm2#L5753):**

  ```lm2
  image\gpu\sdl\glNormal3xOES(input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5548) · [LMX adapter: image.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5746)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c77ad4339452bb23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47647)

  **Call shape [`glNormal3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47647):**

  ```lm2
  image\gpu\sdl\glNormal3xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5597) · [LMX adapter: image.lm2:47631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47631) · [gl.xml:19796](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19796)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ad7a4df8ec23368).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalP3ui`](../../docs/core_catalog/bindings/image.lm2#L23060)

  **Call shape [`glNormalP3ui`](../../docs/core_catalog/bindings/image.lm2#L23060):**

  ```lm2
  image\gpu\sdl\glNormalP3ui(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1918) · [LMX adapter: image.lm2:23053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23053) · [gl.xml:19805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_064ddce4212ed897).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalP3uiv`](../../docs/core_catalog/bindings/image.lm2#L26432)

  **Call shape [`glNormalP3uiv`](../../docs/core_catalog/bindings/image.lm2#L26432):**

  ```lm2
  image\gpu\sdl\glNormalP3uiv(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1919) · [LMX adapter: image.lm2:26425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26425) · [gl.xml:19810](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_314dd3e8d700a6ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3bATI`](../../docs/core_catalog/bindings/image.lm2#L12835)

  **Call shape [`glNormalStream3bATI`](../../docs/core_catalog/bindings/image.lm2#L12835):**

  ```lm2
  image\gpu\sdl\glNormalStream3bATI(input_stream input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:6751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6751) · [LMX adapter: image.lm2:12826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12826) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1de302b658ad537e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3bvATI`](../../docs/core_catalog/bindings/image.lm2#L25368)

  **Call shape [`glNormalStream3bvATI`](../../docs/core_catalog/bindings/image.lm2#L25368):**

  ```lm2
  image\gpu\sdl\glNormalStream3bvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6752) · [LMX adapter: image.lm2:25361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25361) · [gl.xml:19847](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19847)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d697390d08db013d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L13010)

  **Call shape [`glNormalStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L13010):**

  ```lm2
  image\gpu\sdl\glNormalStream3dATI(input_stream input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:6759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6759) · [LMX adapter: image.lm2:13001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13001) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab3821812e871146).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L25463)

  **Call shape [`glNormalStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L25463):**

  ```lm2
  image\gpu\sdl\glNormalStream3dvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6760) · [LMX adapter: image.lm2:25456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25456) · [gl.xml:19859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_663e8a8790ab528d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L18316)

  **Call shape [`glNormalStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L18316):**

  ```lm2
  image\gpu\sdl\glNormalStream3fATI(input_stream input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:6757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6757) · [LMX adapter: image.lm2:18307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18307) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81250e48ab042c21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L25831)

  **Call shape [`glNormalStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L25831):**

  ```lm2
  image\gpu\sdl\glNormalStream3fvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6758) · [LMX adapter: image.lm2:25824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25824) · [gl.xml:19871](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19871)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0284ef9d9e692e7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L19457)

  **Call shape [`glNormalStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L19457):**

  ```lm2
  image\gpu\sdl\glNormalStream3iATI(input_stream input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:6755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6755) · [LMX adapter: image.lm2:19448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19448) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f14c4b1b20f72aae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L26050)

  **Call shape [`glNormalStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L26050):**

  ```lm2
  image\gpu\sdl\glNormalStream3ivATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6756) · [LMX adapter: image.lm2:26043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26043) · [gl.xml:19883](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19883)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c9d5bc5954c5cf3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L21066)

  **Call shape [`glNormalStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L21066):**

  ```lm2
  image\gpu\sdl\glNormalStream3sATI(input_stream input_nx input_ny input_nz)
  ```

  Source: [SDL_opengl_glext.h:6753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6753) · [LMX adapter: image.lm2:21057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21057) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dbbe327538d5a5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L26206)

  **Call shape [`glNormalStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L26206):**

  ```lm2
  image\gpu\sdl\glNormalStream3svATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6754) · [LMX adapter: image.lm2:26199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26199) · [gl.xml:19895](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19895)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2715053ffa13a2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-indices"></a>
### Color indices

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c` | Current vertex color index. |
| `component`, `face`, `func`, `mask`, `mode`, `ref` | Component/face selector, index comparison function, mask and reference value. |

- [`image\gpu\glIndexFuncEXT`](../../docs/core_catalog/bindings/image.lm2#L12875)

  **Call shape [`glIndexFuncEXT`](../../docs/core_catalog/bindings/image.lm2#L12875):**

  ```lm2
  image\gpu\sdl\glIndexFuncEXT(input_func input_ref)
  ```

  Source: [SDL_opengl_glext.h:8001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8001) · [LMX adapter: image.lm2:12868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12868) · [gl.xml:16678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16678)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e73f05391a5a46d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexMask`](../../docs/core_catalog/bindings/image.lm2#L8722)

  **Call shape [`glIndexMask`](../../docs/core_catalog/bindings/image.lm2#L8722):**

  ```lm2
  image\gpu\sdl\glIndexMask(input_mask)
  ```

  Source: [SDL_opengl.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-793) · [LMX adapter: image.lm2:8716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8716) · [glIndexMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndexMask.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fdfc921b88f3583).

  **Further reading:** [DevDocs: glIndexMask](https://devdocs.io/opengl~2.1/glindexmask.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L4820)

  **Call shape [`glIndexMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L4820):**

  ```lm2
  image\gpu\sdl\glIndexMaterialEXT(input_face input_mode)
  ```

  Source: [SDL_opengl_glext.h:8012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8012) · [LMX adapter: image.lm2:4808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4808) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d58142d4a37fefe0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexd`](../../docs/core_catalog/bindings/image.lm2#L4344)

  **Call shape [`glIndexd`](../../docs/core_catalog/bindings/image.lm2#L4344):**

  ```lm2
  image\gpu\sdl\glIndexd(input_c)
  ```

  Source: [SDL_opengl.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1017) · [LMX adapter: image.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4338) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f5b3fae20fd3b04).

  **Further reading:** [DevDocs: glIndexd](https://devdocs.io/opengl~2.1/glindex.xml#glIndexd) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexdv`](../../docs/core_catalog/bindings/image.lm2#L47375)

  **Call shape [`glIndexdv`](../../docs/core_catalog/bindings/image.lm2#L47375):**

  ```lm2
  image\gpu\sdl\glIndexdv(input_c)
  ```

  Source: [SDL_opengl.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1023) · [LMX adapter: image.lm2:47369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47369) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3281bb22f0bb9d86).

  **Further reading:** [DevDocs: glIndexdv](https://devdocs.io/opengl~2.1/glindex.xml#glIndexdv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexf`](../../docs/core_catalog/bindings/image.lm2#L6043)

  **Call shape [`glIndexf`](../../docs/core_catalog/bindings/image.lm2#L6043):**

  ```lm2
  image\gpu\sdl\glIndexf(input_c)
  ```

  Source: [SDL_opengl.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1018) · [LMX adapter: image.lm2:6031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6031) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b850335654305d22).

  **Further reading:** [DevDocs: glIndexf](https://devdocs.io/opengl~2.1/glindex.xml#glIndexf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexfv`](../../docs/core_catalog/bindings/image.lm2#L47748)

  **Call shape [`glIndexfv`](../../docs/core_catalog/bindings/image.lm2#L47748):**

  ```lm2
  image\gpu\sdl\glIndexfv(input_c)
  ```

  Source: [SDL_opengl.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1024) · [LMX adapter: image.lm2:47742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47742) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ef03411a379211e).

  **Further reading:** [DevDocs: glIndexfv](https://devdocs.io/opengl~2.1/glindex.xml#glIndexfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexi`](../../docs/core_catalog/bindings/image.lm2#L7045)

  **Call shape [`glIndexi`](../../docs/core_catalog/bindings/image.lm2#L7045):**

  ```lm2
  image\gpu\sdl\glIndexi(input_c)
  ```

  Source: [SDL_opengl.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1019) · [LMX adapter: image.lm2:7040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7040) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecb1bbd873de2380).

  **Further reading:** [DevDocs: glIndexi](https://devdocs.io/opengl~2.1/glindex.xml#glIndexi) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexiv`](../../docs/core_catalog/bindings/image.lm2#L48154)

  **Call shape [`glIndexiv`](../../docs/core_catalog/bindings/image.lm2#L48154):**

  ```lm2
  image\gpu\sdl\glIndexiv(input_c)
  ```

  Source: [SDL_opengl.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1025) · [LMX adapter: image.lm2:48148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48148) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_733c3326f1446e65).

  **Further reading:** [DevDocs: glIndexiv](https://devdocs.io/opengl~2.1/glindex.xml#glIndexiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexs`](../../docs/core_catalog/bindings/image.lm2#L7544)

  **Call shape [`glIndexs`](../../docs/core_catalog/bindings/image.lm2#L7544):**

  ```lm2
  image\gpu\sdl\glIndexs(input_c)
  ```

  Source: [SDL_opengl.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1020) · [LMX adapter: image.lm2:7538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7538) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_985a3c7838c6c83e).

  **Further reading:** [DevDocs: glIndexs](https://devdocs.io/opengl~2.1/glindex.xml#glIndexs) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexsv`](../../docs/core_catalog/bindings/image.lm2#L48322)

  **Call shape [`glIndexsv`](../../docs/core_catalog/bindings/image.lm2#L48322):**

  ```lm2
  image\gpu\sdl\glIndexsv(input_c)
  ```

  Source: [SDL_opengl.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1026) · [LMX adapter: image.lm2:48316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48316) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b140cd54b4f394ad).

  **Further reading:** [DevDocs: glIndexsv](https://devdocs.io/opengl~2.1/glindex.xml#glIndexsv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexub`](../../docs/core_catalog/bindings/image.lm2#L7948)

  1.1

  **Call shape [`glIndexub`](../../docs/core_catalog/bindings/image.lm2#L7948):**

  ```lm2
  image\gpu\sdl\glIndexub(input_c)
  ```

  <a id="worked-capi_83d6a596eb68b2f8"></a>
  **LMX example · `glIndexub`**

  Count calls to `glIndexub` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glIndexub(c)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1021) · [LMX adapter: image.lm2:7941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7941) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83d6a596eb68b2f8).

  **Further reading:** [DevDocs: glIndexub](https://devdocs.io/opengl~2.1/glindex.xml#glIndexub) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexubv`](../../docs/core_catalog/bindings/image.lm2#L48491)

  1.1

  **Call shape [`glIndexubv`](../../docs/core_catalog/bindings/image.lm2#L48491):**

  ```lm2
  image\gpu\sdl\glIndexubv(input_c)
  ```

  Source: [SDL_opengl.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1027) · [LMX adapter: image.lm2:48484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48484) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a41174ee4442cf97).

  **Further reading:** [DevDocs: glIndexubv](https://devdocs.io/opengl~2.1/glindex.xml#glIndexubv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexxOES`](../../docs/core_catalog/bindings/image.lm2#L5689)

  **Call shape [`glIndexxOES`](../../docs/core_catalog/bindings/image.lm2#L5689):**

  ```lm2
  image\gpu\sdl\glIndexxOES(input_component)
  ```

  Source: [SDL_opengl_glext.h:5582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5582) · [LMX adapter: image.lm2:5684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5684) · [gl.xml:16763](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd0849eaeaffa038).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexxvOES`](../../docs/core_catalog/bindings/image.lm2#L47613)

  **Call shape [`glIndexxvOES`](../../docs/core_catalog/bindings/image.lm2#L47613):**

  ```lm2
  image\gpu\sdl\glIndexxvOES(input_component)
  ```

  Source: [SDL_opengl_glext.h:5583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5583) · [LMX adapter: image.lm2:47608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47608) · [gl.xml:16767](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16767)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfc76f3a8cc45323).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-primitive"></a>
### Primitive bounds and restart

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Index value separating primitives with primitive restart. |
| `flag`, `code` | Edge-boundary flag or cull-hint bit code. |
| `minX`, `minY`, `minZ`, `minW`, `maxX`, `maxY`, `maxZ`, `maxW` | Lower and upper primitive-volume bounds in homogeneous coordinates. |

- [`image\gpu\glEdgeFlag`](../../docs/core_catalog/bindings/image.lm2#L3952)

  **Call shape [`glEdgeFlag`](../../docs/core_catalog/bindings/image.lm2#L3952):**

  ```lm2
  image\gpu\sdl\glEdgeFlag(input_flag)
  ```

  <a id="worked-capi_80764261bf4716e8"></a>
  **LMX example · `glEdgeFlag`**

  Count calls to `glEdgeFlag` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glEdgeFlag(flag)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-821) · [LMX adapter: image.lm2:3940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3940) · [glEdgeFlag.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlag.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80764261bf4716e8).

  **Further reading:** [DevDocs: glEdgeFlag](https://devdocs.io/opengl~2.1/gledgeflag.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEdgeFlagv`](../../docs/core_catalog/bindings/image.lm2#L47265)

  **Call shape [`glEdgeFlagv`](../../docs/core_catalog/bindings/image.lm2#L47265):**

  ```lm2
  image\gpu\sdl\glEdgeFlagv(input_flag)
  ```

  Source: [SDL_opengl.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-823) · [LMX adapter: image.lm2:47259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47259) · [glEdgeFlag.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlag.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b78c99b8ce8315e).

  **Further reading:** [DevDocs: glEdgeFlagv](https://devdocs.io/opengl~2.1/gledgeflag.xml#glEdgeFlagv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/image.lm2#L6182)

  **Call shape [`glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/image.lm2#L6182):**

  ```lm2
  image\gpu\sdl\glPrimitiveBoundingBoxARB(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Source: [SDL_opengl_glext.h:3193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3193) · [LMX adapter: image.lm2:6162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6162) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2bf502a0631b4c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/image.lm2#L6206)

  **Call shape [`glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/image.lm2#L6206):**

  ```lm2
  image\gpu\sdl\glPrimitiveBoundingBoxEXT(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Source: [SDL_opengles2_gl2ext.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1712) · [LMX adapter: image.lm2:6186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6186) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a30d5b6ff0ff17cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/image.lm2#L6226)

  **Call shape [`glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/image.lm2#L6226):**

  ```lm2
  image\gpu\sdl\glPrimitiveBoundingBoxOES(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Source: [SDL_opengles2_gl2ext.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-445) · [LMX adapter: image.lm2:6186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6186) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09d39216e729b4a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/image.lm2#L8552)

  **Call shape [`glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/image.lm2#L8552):**

  ```lm2
  image\gpu\sdl\glPrimitiveRestartIndex(input_index)
  ```

  Source: [SDL_opengl_glext.h:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1668) · [LMX adapter: image.lm2:8527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8527) · [glPrimitiveRestartIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPrimitiveRestartIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e18656d09f23a5ee).

  **Further reading:** [DevDocs: glPrimitiveRestartIndex](https://devdocs.io/opengl~4/glprimitiverestartindex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/image.lm2#L8557)

  **Call shape [`glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/image.lm2#L8557):**

  ```lm2
  image\gpu\sdl\glPrimitiveRestartIndexNV(input_index)
  ```

  Source: [SDL_opengl_glext.h:11179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11179) · [LMX adapter: image.lm2:8527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8527) · [gl.xml:20630](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20630)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52693cc02d8d8ac6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveRestartNV`](../../docs/core_catalog/bindings/image.lm2#L46617)

  **Call shape [`glPrimitiveRestartNV`](../../docs/core_catalog/bindings/image.lm2#L46617):**

  ```lm2
  image\gpu\sdl\glPrimitiveRestartNV()
  ```

  Source: [SDL_opengl_glext.h:11178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11178) · [LMX adapter: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46482)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4baf1757b3242be8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeubSUN`](../../docs/core_catalog/bindings/image.lm2#L7957)

  **Call shape [`glReplacementCodeubSUN`](../../docs/core_catalog/bindings/image.lm2#L7957):**

  ```lm2
  image\gpu\sdl\glReplacementCodeubSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13104) · [LMX adapter: image.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7952) · [gl.xml:22614](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eddd93aaefdce2f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/image.lm2#L48500)

  **Call shape [`glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/image.lm2#L48500):**

  ```lm2
  image\gpu\sdl\glReplacementCodeubvSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13107) · [LMX adapter: image.lm2:48495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48495) · [gl.xml:22618](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22618)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a30397f7483ad09c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/image.lm2#L48550)

  **Call shape [`glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/image.lm2#L48550):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuivSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13105) · [LMX adapter: image.lm2:48545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48545) · [gl.xml:22766](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22766)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e20f950b7c79234b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeusSUN`](../../docs/core_catalog/bindings/image.lm2#L9419)

  **Call shape [`glReplacementCodeusSUN`](../../docs/core_catalog/bindings/image.lm2#L9419):**

  ```lm2
  image\gpu\sdl\glReplacementCodeusSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13103) · [LMX adapter: image.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9414) · [gl.xml:22770](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22770)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94260e836963ae35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/image.lm2#L48590)

  **Call shape [`glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/image.lm2#L48590):**

  ```lm2
  image\gpu\sdl\glReplacementCodeusvSUN(input_code)
  ```

  Source: [SDL_opengl_glext.h:13106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13106) · [LMX adapter: image.lm2:48585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48585) · [gl.xml:22774](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22774)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c97963a5d05325f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-saved-state"></a>
### Saving and restoring attributes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mask` | Mask of state groups to push. Pop restores the latest entry without arguments. |

- [`image\gpu\glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L3868)

  **Call shape [`glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L3868):**

  ```lm2
  image\gpu\sdl\glClientAttribDefaultEXT(input_mask)
  ```

  Source: [SDL_opengl_glext.h:7370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7370) · [LMX adapter: image.lm2:3863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3863) · [gl.xml:8714](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8714)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1fd76a95fbeeea0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopAttrib`](../../docs/core_catalog/bindings/image.lm2#L46710)

  **Call shape [`glPopAttrib`](../../docs/core_catalog/bindings/image.lm2#L46710):**

  ```lm2
  image\gpu\sdl\glPopAttrib()
  ```

  Source: [SDL_opengl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-858) · [LMX adapter: image.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46675)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95a74a9e6d4bbfd5).

  **Further reading:** [DevDocs: glPopAttrib](https://devdocs.io/opengl~2.1/glpushattrib.xml#glPopAttrib) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L46716)

  1.1

  **Call shape [`glPopClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L46716):**

  ```lm2
  image\gpu\sdl\glPopClientAttrib()
  ```

  Source: [SDL_opengl.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-863) · [LMX adapter: image.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46675)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_823e3fc557dc5ac5).

  **Further reading:** [DevDocs: glPopClientAttrib](https://devdocs.io/opengl~2.1/glpopclientattrib.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushAttrib`](../../docs/core_catalog/bindings/image.lm2#L3908)

  **Call shape [`glPushAttrib`](../../docs/core_catalog/bindings/image.lm2#L3908):**

  ```lm2
  image\gpu\sdl\glPushAttrib(input_mask)
  ```

  Source: [SDL_opengl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-856) · [LMX adapter: image.lm2:3897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3897) · [glPushAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6667c1d214ff446f).

  **Further reading:** [DevDocs: glPushAttrib](https://devdocs.io/opengl~2.1/glpushattrib.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L3914)

  1.1

  **Call shape [`glPushClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L3914):**

  ```lm2
  image\gpu\sdl\glPushClientAttrib(input_mask)
  ```

  <a id="worked-capi_f030682d4ceed64e"></a>
  **LMX example · `glPushClientAttrib`**

  Count calls to `glPushClientAttrib` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glPushClientAttrib(mask)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-861) · [LMX adapter: image.lm2:3897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3897) · [glPushClientAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushClientAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f030682d4ceed64e).

  **Further reading:** [DevDocs: glPushClientAttrib](https://devdocs.io/opengl~2.1/glpushclientattrib.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L3883)

  **Call shape [`glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L3883):**

  ```lm2
  image\gpu\sdl\glPushClientAttribDefaultEXT(input_mask)
  ```

  Source: [SDL_opengl_glext.h:7371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7371) · [LMX adapter: image.lm2:3863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3863) · [gl.xml:22094](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22094)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e7a535b425f489f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-immediate"></a>
### Vertices with colors and texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z` | Vertex position. |
| `u`, `v` | Texture coordinates. |
| `r`, `g`, `b`, `a`, `rgba` | Color components or packed RGBA. |

- [`image\gpu\sgl_v2f`](../../docs/core_catalog/bindings/image.lm2#L55320)

  **Call shape [`sgl_v2f`](../../docs/core_catalog/bindings/image.lm2#L55320):**

  ```lm2
  image\gpu\sokol\sgl_v2f(input_x input_y)
  ```

  <a id="worked-capi_ee0973f9dfade5ca"></a>
  **LMX example · `sgl_v2f`**

  Count calls to `sgl_v2f` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sokol\sgl_v2f(x y)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gl.h:4160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4160) · [LMX adapter: image.lm2:55302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302)

  Source: [sokol_gl.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-913) · [LMX adapter: image.lm2:55302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302) · [sokol_gl.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-913) · [LMX adapter: image.lm2:55302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ee0973f9dfade5ca).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:913 (sokol: sgl_v2f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-913) · [LMX adapter: image.lm2:55302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302)

- [`image\gpu\sgl_v2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L55828)

  **Call shape [`sgl_v2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L55828):**

  ```lm2
  image\gpu\sokol\sgl_v2f_c1i(input_x input_y input_rgba)
  ```

  **Implementation in header:** [sokol_gl.h:4216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4216) · [LMX adapter: image.lm2:55821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55821)

  Source: [sokol_gl.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-921) · [LMX adapter: image.lm2:55821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55821) · [sokol_gl.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-921) · [LMX adapter: image.lm2:55821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55821)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ee9cf01bcb40fc07).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:921 (sokol: sgl_v2f_c1i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-921) · [LMX adapter: image.lm2:55821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55821)

- [`image\gpu\sgl_v2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L55842)

  **Call shape [`sgl_v2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L55842):**

  ```lm2
  image\gpu\sokol\sgl_v2f_c3b(input_x input_y input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4195) · [LMX adapter: image.lm2:55833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55833)

  Source: [sokol_gl.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-918) · [LMX adapter: image.lm2:55833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55833) · [sokol_gl.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-918) · [LMX adapter: image.lm2:55833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55833)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7b3d96c9ab68e995).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:918 (sokol: sgl_v2f_c3b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-918) · [LMX adapter: image.lm2:55833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55833)

- [`image\gpu\sgl_v2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L55332)

  **Call shape [`sgl_v2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L55332):**

  ```lm2
  image\gpu\sokol\sgl_v2f_c3f(input_x input_y input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4188) · [LMX adapter: image.lm2:55324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55324)

  Source: [sokol_gl.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-917) · [LMX adapter: image.lm2:55324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55324) · [sokol_gl.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-917) · [LMX adapter: image.lm2:55324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55324)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8d045a13c4692322).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:917 (sokol: sgl_v2f_c3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-917) · [LMX adapter: image.lm2:55324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55324)

- [`image\gpu\sgl_v2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L55857)

  **Call shape [`sgl_v2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L55857):**

  ```lm2
  image\gpu\sokol\sgl_v2f_c4b(input_x input_y input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4209) · [LMX adapter: image.lm2:55847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55847)

  Source: [sokol_gl.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-920) · [LMX adapter: image.lm2:55847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55847) · [sokol_gl.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-920) · [LMX adapter: image.lm2:55847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55847)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ab8d458d16e9d1bc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:920 (sokol: sgl_v2f_c4b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-920) · [LMX adapter: image.lm2:55847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55847)

- [`image\gpu\sgl_v2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L55345)

  **Call shape [`sgl_v2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L55345):**

  ```lm2
  image\gpu\sokol\sgl_v2f_c4f(input_x input_y input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4202) · [LMX adapter: image.lm2:55336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55336)

  Source: [sokol_gl.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-919) · [LMX adapter: image.lm2:55336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55336) · [sokol_gl.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-919) · [LMX adapter: image.lm2:55336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55336)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_abea34de80cda221).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:919 (sokol: sgl_v2f_c4f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-919) · [LMX adapter: image.lm2:55336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55336)

- [`image\gpu\sgl_v2f_t2f`](../../docs/core_catalog/bindings/image.lm2#L55356)

  **Call shape [`sgl_v2f_t2f`](../../docs/core_catalog/bindings/image.lm2#L55356):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f(input_x input_y input_u input_v)
  ```

  **Implementation in header:** [sokol_gl.h:4174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4174) · [LMX adapter: image.lm2:55349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55349)

  Source: [sokol_gl.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-915) · [LMX adapter: image.lm2:55349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55349) · [sokol_gl.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-915) · [LMX adapter: image.lm2:55349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55349)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b479e1e61293f51f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:915 (sokol: sgl_v2f_t2f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-915) · [LMX adapter: image.lm2:55349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55349)

- [`image\gpu\sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L55739)

  **Call shape [`sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L55739):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c1i(input_x input_y input_u input_v input_rgba)
  ```

  **Implementation in header:** [sokol_gl.h:4286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4286) · [LMX adapter: image.lm2:55730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55730)

  Source: [sokol_gl.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-931) · [LMX adapter: image.lm2:55730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55730) · [sokol_gl.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-931) · [LMX adapter: image.lm2:55730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55730)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_11d2ce12ede08557).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:931 (sokol: sgl_v2f_t2f_c1i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-931) · [LMX adapter: image.lm2:55730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55730)

- [`image\gpu\sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L55755)

  **Call shape [`sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L55755):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c3b(input_x input_y input_u input_v input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4265) · [LMX adapter: image.lm2:55744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55744)

  Source: [sokol_gl.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-928) · [LMX adapter: image.lm2:55744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55744) · [sokol_gl.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-928) · [LMX adapter: image.lm2:55744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55744)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2fbd110cbb945a0b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:928 (sokol: sgl_v2f_t2f_c3b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-928) · [LMX adapter: image.lm2:55744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55744)

- [`image\gpu\sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L55370)

  **Call shape [`sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L55370):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c3f(input_x input_y input_u input_v input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4258) · [LMX adapter: image.lm2:55360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55360)

  Source: [sokol_gl.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-927) · [LMX adapter: image.lm2:55360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55360) · [sokol_gl.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-927) · [LMX adapter: image.lm2:55360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55360)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_583e272cf9f70dba).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:927 (sokol: sgl_v2f_t2f_c3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-927) · [LMX adapter: image.lm2:55360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55360)

- [`image\gpu\sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L55772)

  **Call shape [`sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L55772):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c4b(input_x input_y input_u input_v input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4279) · [LMX adapter: image.lm2:55760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55760)

  Source: [sokol_gl.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-930) · [LMX adapter: image.lm2:55760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55760) · [sokol_gl.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-930) · [LMX adapter: image.lm2:55760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55760)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_78cb902f46d32a3c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:930 (sokol: sgl_v2f_t2f_c4b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-930) · [LMX adapter: image.lm2:55760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55760)

- [`image\gpu\sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L55385)

  **Call shape [`sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L55385):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c4f(input_x input_y input_u input_v input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4272) · [LMX adapter: image.lm2:55374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55374)

  Source: [sokol_gl.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-929) · [LMX adapter: image.lm2:55374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55374) · [sokol_gl.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-929) · [LMX adapter: image.lm2:55374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55374)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d331c9a0e1f74b92).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:929 (sokol: sgl_v2f_t2f_c4f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-929) · [LMX adapter: image.lm2:55374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55374)

- [`image\gpu\sgl_v3f`](../../docs/core_catalog/bindings/image.lm2#L55409)

  **Call shape [`sgl_v3f`](../../docs/core_catalog/bindings/image.lm2#L55409):**

  ```lm2
  image\gpu\sokol\sgl_v3f(input_x input_y input_z)
  ```

  **Implementation in header:** [sokol_gl.h:4167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4167) · [LMX adapter: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)

  Source: [sokol_gl.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-914) · [LMX adapter: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389) · [sokol_gl.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-914) · [LMX adapter: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_df8294107bc0a349).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:914 (sokol: sgl_v3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-914) · [LMX adapter: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)

- [`image\gpu\sgl_v3f_c1i`](../../docs/core_catalog/bindings/image.lm2#L55785)

  **Call shape [`sgl_v3f_c1i`](../../docs/core_catalog/bindings/image.lm2#L55785):**

  ```lm2
  image\gpu\sokol\sgl_v3f_c1i(input_x input_y input_z input_rgba)
  ```

  **Implementation in header:** [sokol_gl.h:4251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4251) · [LMX adapter: image.lm2:55777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55777)

  Source: [sokol_gl.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-926) · [LMX adapter: image.lm2:55777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55777) · [sokol_gl.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-926) · [LMX adapter: image.lm2:55777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55777)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7c328b4e009137b6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:926 (sokol: sgl_v3f_c1i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-926) · [LMX adapter: image.lm2:55777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55777)

- [`image\gpu\sgl_v3f_c3b`](../../docs/core_catalog/bindings/image.lm2#L55800)

  **Call shape [`sgl_v3f_c3b`](../../docs/core_catalog/bindings/image.lm2#L55800):**

  ```lm2
  image\gpu\sokol\sgl_v3f_c3b(input_x input_y input_z input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4230) · [LMX adapter: image.lm2:55790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55790)

  Source: [sokol_gl.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-923) · [LMX adapter: image.lm2:55790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55790) · [sokol_gl.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-923) · [LMX adapter: image.lm2:55790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55790)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9151ab5016ca9ec6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:923 (sokol: sgl_v3f_c3b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-923) · [LMX adapter: image.lm2:55790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55790)

- [`image\gpu\sgl_v3f_c3f`](../../docs/core_catalog/bindings/image.lm2#L55422)

  **Call shape [`sgl_v3f_c3f`](../../docs/core_catalog/bindings/image.lm2#L55422):**

  ```lm2
  image\gpu\sokol\sgl_v3f_c3f(input_x input_y input_z input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4223) · [LMX adapter: image.lm2:55413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55413)

  Source: [sokol_gl.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-922) · [LMX adapter: image.lm2:55413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55413) · [sokol_gl.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-922) · [LMX adapter: image.lm2:55413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55413)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e23b7a6f6bb414dc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:922 (sokol: sgl_v3f_c3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-922) · [LMX adapter: image.lm2:55413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55413)

- [`image\gpu\sgl_v3f_c4b`](../../docs/core_catalog/bindings/image.lm2#L55816)

  **Call shape [`sgl_v3f_c4b`](../../docs/core_catalog/bindings/image.lm2#L55816):**

  ```lm2
  image\gpu\sokol\sgl_v3f_c4b(input_x input_y input_z input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4244) · [LMX adapter: image.lm2:55805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55805)

  Source: [sokol_gl.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-925) · [LMX adapter: image.lm2:55805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55805) · [sokol_gl.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-925) · [LMX adapter: image.lm2:55805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55805)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4502c67976148b31).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:925 (sokol: sgl_v3f_c4b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-925) · [LMX adapter: image.lm2:55805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55805)

- [`image\gpu\sgl_v3f_c4f`](../../docs/core_catalog/bindings/image.lm2#L55436)

  **Call shape [`sgl_v3f_c4f`](../../docs/core_catalog/bindings/image.lm2#L55436):**

  ```lm2
  image\gpu\sokol\sgl_v3f_c4f(input_x input_y input_z input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4237) · [LMX adapter: image.lm2:55426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55426)

  Source: [sokol_gl.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-924) · [LMX adapter: image.lm2:55426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55426) · [sokol_gl.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-924) · [LMX adapter: image.lm2:55426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55426)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_83a049ad7a835517).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:924 (sokol: sgl_v3f_c4f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-924) · [LMX adapter: image.lm2:55426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55426)

- [`image\gpu\sgl_v3f_t2f`](../../docs/core_catalog/bindings/image.lm2#L55448)

  **Call shape [`sgl_v3f_t2f`](../../docs/core_catalog/bindings/image.lm2#L55448):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f(input_x input_y input_z input_u input_v)
  ```

  **Implementation in header:** [sokol_gl.h:4181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4181) · [LMX adapter: image.lm2:55440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55440)

  Source: [sokol_gl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-916) · [LMX adapter: image.lm2:55440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55440) · [sokol_gl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-916) · [LMX adapter: image.lm2:55440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55440)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_afb5342e99a5276d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:916 (sokol: sgl_v3f_t2f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-916) · [LMX adapter: image.lm2:55440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55440)

- [`image\gpu\sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L55645)

  **Call shape [`sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L55645):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c1i(input_x input_y input_z input_u input_v input_rgba)
  ```

  **Implementation in header:** [sokol_gl.h:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4321) · [LMX adapter: image.lm2:55635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55635)

  Source: [sokol_gl.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-936) · [LMX adapter: image.lm2:55635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55635) · [sokol_gl.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-936) · [LMX adapter: image.lm2:55635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55635)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a56160733d4fb787).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:936 (sokol: sgl_v3f_t2f_c1i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-936) · [LMX adapter: image.lm2:55635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55635)

- [`image\gpu\sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L55662)

  **Call shape [`sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L55662):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c3b(input_x input_y input_z input_u input_v input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4300) · [LMX adapter: image.lm2:55650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55650)

  Source: [sokol_gl.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-933) · [LMX adapter: image.lm2:55650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55650) · [sokol_gl.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-933) · [LMX adapter: image.lm2:55650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55650)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a103bb96d11440e5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:933 (sokol: sgl_v3f_t2f_c3b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-933) · [LMX adapter: image.lm2:55650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55650)

- [`image\gpu\sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L55463)

  **Call shape [`sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L55463):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c3f(input_x input_y input_z input_u input_v input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4293) · [LMX adapter: image.lm2:55452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55452)

  Source: [sokol_gl.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-932) · [LMX adapter: image.lm2:55452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55452) · [sokol_gl.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-932) · [LMX adapter: image.lm2:55452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55452)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_91a8ec0d9f572b51).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:932 (sokol: sgl_v3f_t2f_c3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-932) · [LMX adapter: image.lm2:55452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55452)

- [`image\gpu\sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L55680)

  **Call shape [`sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L55680):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c4b(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4314) · [LMX adapter: image.lm2:55667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55667)

  Source: [sokol_gl.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-935) · [LMX adapter: image.lm2:55667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55667) · [sokol_gl.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-935) · [LMX adapter: image.lm2:55667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55667)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d101696a3288d0a9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:935 (sokol: sgl_v3f_t2f_c4b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-935) · [LMX adapter: image.lm2:55667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55667)

- [`image\gpu\sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L55479)

  **Call shape [`sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L55479):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c4f(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4307) · [LMX adapter: image.lm2:55467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55467)

  Source: [sokol_gl.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-934) · [LMX adapter: image.lm2:55467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55467) · [sokol_gl.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-934) · [LMX adapter: image.lm2:55467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55467)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d6c4bdebb1fcffcc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:934 (sokol: sgl_v3f_t2f_c4f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-934) · [LMX adapter: image.lm2:55467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55467)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
