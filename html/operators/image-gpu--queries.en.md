# State and result queries

State and result queries — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54036) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2585) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-queries"></a>
## State and result queries

A query holds a GPU measurement, such as the number of passing samples. Begin and end delimit the measured work; availability checks let the caller retrieve it when ready. Sokol also provides separate resource-state queries.

For example, a visibility query can measure a simple bounding volume first. A result of 0 means that no samples passed; glBeginConditionalRender and glEndConditionalRender delimit conditional rendering of the associated geometry.

<a id="family-queries-conditional"></a>
### Conditional rendering

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id` | Query whose result allows or suppresses subsequent draw commands. |
| `mode` | Result-wait and interpretation mode. End closes the conditional region without arguments. |

- [`image\gpu\glBeginConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L30557)

  **Call shape [`glBeginConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L30557):**

  ```lm2
  image\gpu\sdl\glBeginConditionalRender(input_id input_mode)
  ```

  Source: [SDL_opengl_glext.h:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1515) · [LMX adapter: image.lm2:30550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30550) · [gl.xml:7437](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a352f64d285bbe22).

  **Further reading:** [DevDocs: glBeginConditionalRender](https://devdocs.io/opengl~4/glbeginconditionalrender.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L30563)

  **Call shape [`glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L30563):**

  ```lm2
  image\gpu\sdl\glBeginConditionalRenderNV(input_id input_mode)
  ```

  Source: [SDL_opengl_glext.h:10075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10075) · [LMX adapter: image.lm2:30550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30550) · [gl.xml:7442](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7442)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_584a734106b0236a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L8947)

  **Call shape [`glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L8947):**

  ```lm2
  image\gpu\sdl\glBeginConditionalRenderNVX(input_id)
  ```

  <a id="worked-capi_de699f34eff81c9e"></a>
  **LMX example · `glBeginConditionalRenderNVX`**

  Call `glBeginConditionalRenderNVX` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glBeginConditionalRenderNVX(id)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl_glext.h:9789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9789) · [LMX adapter: image.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8942) · [gl.xml:7449](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7449)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de699f34eff81c9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L46027)

  **Call shape [`glEndConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L46027):**

  ```lm2
  image\gpu\sdl\glEndConditionalRender()
  ```

  Source: [SDL_opengl_glext.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1516) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45997)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1477ea1b673c83ca).

  **Further reading:** [DevDocs: glEndConditionalRender](https://devdocs.io/opengl~4/glbeginconditionalrender.xhtml#glEndConditionalRender) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L46032)

  **Call shape [`glEndConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L46032):**

  ```lm2
  image\gpu\sdl\glEndConditionalRenderNV()
  ```

  Source: [SDL_opengl_glext.h:10076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10076) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45997)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1425cebcc27d767).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L46037)

  **Call shape [`glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L46037):**

  ```lm2
  image\gpu\sdl\glEndConditionalRenderNVX()
  ```

  Source: [SDL_opengl_glext.h:9790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9790) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45997)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9015068a910130a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-queries-timestamps"></a>
### Timestamps and frame boundaries

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `target` | Query and timestamp kind. Extension BeginFrame/EndFrame marks a frame without arguments. |

- [`image\gpu\glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L46092)

  **Call shape [`glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L46092):**

  ```lm2
  image\gpu\sdl\glFrameTerminatorGREMEDY()
  ```

  Source: [SDL_opengl_glext.h:9392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9392) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45997)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12bcdae4a7f90c5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glQueryCounter`](../../docs/core_catalog/bindings/image.lm2#L30574)

  **Call shape [`glQueryCounter`](../../docs/core_catalog/bindings/image.lm2#L30574):**

  ```lm2
  image\gpu\sdl\glQueryCounter(input_id input_target)
  ```

  <a id="worked-capi_09f62fe48ed27379"></a>
  **LMX example · `glQueryCounter`**

  Count calls to `glQueryCounter` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glQueryCounter(id target)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1884) · [LMX adapter: image.lm2:30567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30567) · [glQueryCounter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glQueryCounter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09f62fe48ed27379).

  **Further reading:** [DevDocs: glQueryCounter](https://devdocs.io/opengl~4/glquerycounter.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glQueryCounterEXT`](../../docs/core_catalog/bindings/image.lm2#L30585)

  **Call shape [`glQueryCounterEXT`](../../docs/core_catalog/bindings/image.lm2#L30585):**

  ```lm2
  image\gpu\sdl\glQueryCounterEXT(input_id input_target)
  ```

  Source: [SDL_opengles2_gl2ext.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1301) · [LMX adapter: image.lm2:30578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30578) · [glQueryCounter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glQueryCounter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_304eabcb064aff79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-queries-performance"></a>
### Performance counters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `monitor`, `monitors`, `queryId`, `queryHandle`, `group`, `groups`, `counter`, `counters`, `counterList` | Monitor/query, counter group and selected counters or arrays. |
| `n`, `numGroups`, `numCounters`, `noCounters`, `noInstances`, `counterSize`, `groupsSize`, `maxActiveCounters` | Object/counter counts, output-list capacities and maximum simultaneously active counters. |
| `enable`, `flags`, `capsMask` | Counter enable, read flags and supported-capability mask. |
| `data`, `dataSize`, `size`, `bytesWritten`, `bufSize`, `buffer` | Result buffer, byte capacity and number of bytes written. |
| `counterString`, `groupString`, `queryName`, `queryNameLength`, `length`, `nextQueryId` | Counter/group/query names and string capacity/length; nextQueryId returns the next query during enumeration. |
| `pname`, `marker`, `marker_p` | Counter property or event marker inserted into the measurement stream. |

- [`image\gpu\glBeginPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L9257)

  **Call shape [`glBeginPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L9257):**

  ```lm2
  image\gpu\sdl\glBeginPerfMonitorAMD(input_monitor)
  ```

  Source: [SDL_opengl_glext.h:5982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5982) · [LMX adapter: image.lm2:9252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9252) · [gl.xml:7460](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7460)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_958f3447fbe8f0fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9477)

  **Call shape [`glBeginPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9477):**

  ```lm2
  image\gpu\sdl\glBeginPerfQueryINTEL(input_queryHandle)
  ```

  Source: [SDL_opengl_glext.h:9646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9646) · [LMX adapter: image.lm2:9472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9472) · [gl.xml:7464](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7464)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4d1b1571e25271c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreatePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L41973)

  **Call shape [`glCreatePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L41973):**

  ```lm2
  image\gpu\sdl\glCreatePerfQueryINTEL(input_queryId input_queryHandle)
  ```

  Source: [SDL_opengl_glext.h:9647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9647) · [LMX adapter: image.lm2:41966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41966) · [gl.xml:10455](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10455)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3a90baf0ea30f21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeletePerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L28990)

  **Call shape [`glDeletePerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L28990):**

  ```lm2
  image\gpu\sdl\glDeletePerfMonitorsAMD(input_n input_monitors)
  ```

  Source: [SDL_opengl_glext.h:5980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5980) · [LMX adapter: image.lm2:28983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28983) · [gl.xml:10800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff0d63e3433312ba).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeletePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9482)

  **Call shape [`glDeletePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9482):**

  ```lm2
  image\gpu\sdl\glDeletePerfQueryINTEL(input_queryHandle)
  ```

  Source: [SDL_opengl_glext.h:9648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9648) · [LMX adapter: image.lm2:9472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9472) · [gl.xml:10805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30fe5e0352fcdce6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L9262)

  **Call shape [`glEndPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L9262):**

  ```lm2
  image\gpu\sdl\glEndPerfMonitorAMD(input_monitor)
  ```

  Source: [SDL_opengl_glext.h:5983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5983) · [LMX adapter: image.lm2:9252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9252) · [gl.xml:11882](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11882)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95c7859952e91c3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9487)

  **Call shape [`glEndPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9487):**

  ```lm2
  image\gpu\sdl\glEndPerfQueryINTEL(input_queryHandle)
  ```

  Source: [SDL_opengl_glext.h:9649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9649) · [LMX adapter: image.lm2:9472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9472) · [gl.xml:11886](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11886)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7a97a15fe50c956).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenPerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L28996)

  **Call shape [`glGenPerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L28996):**

  ```lm2
  image\gpu\sdl\glGenPerfMonitorsAMD(input_n input_monitors)
  ```

  Source: [SDL_opengl_glext.h:5979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5979) · [LMX adapter: image.lm2:28983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28983) · [gl.xml:12885](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12885)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0c15ff4a8da7b3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFirstPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L46367)

  **Call shape [`glGetFirstPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L46367):**

  ```lm2
  image\gpu\sdl\glGetFirstPerfQueryIdINTEL(input_queryId)
  ```

  Source: [SDL_opengl_glext.h:9650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9650) · [LMX adapter: image.lm2:46362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46362) · [gl.xml:13641](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13641)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_935e63e3cc349c40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L45981)

  **Call shape [`glGetInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L45981):**

  ```lm2
  image\gpu\sdl\glGetInstrumentsSGIX()
  ```

  Source: [SDL_opengl_glext.h:12755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12755) · [LMX adapter: image.lm2:45976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45976)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aefae7333b8ebd90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNextPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L41962)

  **Call shape [`glGetNextPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L41962):**

  ```lm2
  image\gpu\sdl\glGetNextPerfQueryIdINTEL(input_queryId input_nextQueryId)
  ```

  Source: [SDL_opengl_glext.h:9651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9651) · [LMX adapter: image.lm2:41955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41955) · [gl.xml:14487](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14487)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef73f6a6693ea3bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPerfMonitorCounterDataAMD`](../../docs/core_catalog/bindings/image.lm2#L32570)

  **Call shape [`glGetPerfMonitorCounterDataAMD`](../../docs/core_catalog/bindings/image.lm2#L32570):**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCounterDataAMD(input_monitor input_pname input_dataSize input_data input_bytesWritten)
  ```

  Source: [SDL_opengl_glext.h:5984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5984) · [LMX adapter: image.lm2:32557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32557) · [gl.xml:14676](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14676)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32a96cbc8481d654).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPerfMonitorCounterInfoAMD`](../../docs/core_catalog/bindings/image.lm2#L40575)

  **Call shape [`glGetPerfMonitorCounterInfoAMD`](../../docs/core_catalog/bindings/image.lm2#L40575):**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCounterInfoAMD(input_group input_counter input_pname input_data)
  ```

  <a id="worked-capi_8f9f968f3d1ffca3"></a>
  **LMX example · `glGetPerfMonitorCounterInfoAMD`**

  Count calls to `glGetPerfMonitorCounterInfoAMD` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glGetPerfMonitorCounterInfoAMD(group counter pname data)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:5978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5978) · [LMX adapter: image.lm2:40565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40565) · [gl.xml:14684](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14684)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f9f968f3d1ffca3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPerfMonitorCounterStringAMD`](../../docs/core_catalog/bindings/image.lm2#L41251)

  **Call shape [`glGetPerfMonitorCounterStringAMD`](../../docs/core_catalog/bindings/image.lm2#L41251):**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCounterStringAMD(input_group input_counter input_bufSize input_length input_counterString)
  ```

  Source: [SDL_opengl_glext.h:5977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5977) · [LMX adapter: image.lm2:41239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41239) · [gl.xml:14691](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14691)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bed1275f51ad0b59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L41938)

  **Call shape [`glGetPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L41938):**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCountersAMD(input_group input_numCounters input_maxActiveCounters input_counterSize input_counters)
  ```

  Source: [SDL_opengl_glext.h:5975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5975) · [LMX adapter: image.lm2:41926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41926) · [gl.xml:14699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14699)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f90c6da301f84e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPerfMonitorGroupStringAMD`](../../docs/core_catalog/bindings/image.lm2#L39204)

  **Call shape [`glGetPerfMonitorGroupStringAMD`](../../docs/core_catalog/bindings/image.lm2#L39204):**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorGroupStringAMD(input_group input_bufSize input_length input_groupString)
  ```

  Source: [SDL_opengl_glext.h:5976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5976) · [LMX adapter: image.lm2:39193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39193) · [gl.xml:14707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14707)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_986d8047a39f9d40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPerfMonitorGroupsAMD`](../../docs/core_catalog/bindings/image.lm2#L43335)

  **Call shape [`glGetPerfMonitorGroupsAMD`](../../docs/core_catalog/bindings/image.lm2#L43335):**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorGroupsAMD(input_numGroups input_groupsSize input_groups)
  ```

  Source: [SDL_opengl_glext.h:5974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5974) · [LMX adapter: image.lm2:43326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43326) · [gl.xml:14714](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14714)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c392084e0f059912).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPerfQueryDataINTEL`](../../docs/core_catalog/bindings/image.lm2#L41383)

  **Call shape [`glGetPerfQueryDataINTEL`](../../docs/core_catalog/bindings/image.lm2#L41383):**

  ```lm2
  image\gpu\sdl\glGetPerfQueryDataINTEL(input_queryHandle input_flags input_dataSize input_data input_bytesWritten)
  ```

  Source: [SDL_opengl_glext.h:9653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9653) · [LMX adapter: image.lm2:41371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41371) · [gl.xml:14720](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cb090e359336bd1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPerfQueryIdByNameINTEL`](../../docs/core_catalog/bindings/image.lm2#L43309)

  **Call shape [`glGetPerfQueryIdByNameINTEL`](../../docs/core_catalog/bindings/image.lm2#L43309):**

  ```lm2
  image\gpu\sdl\glGetPerfQueryIdByNameINTEL(input_queryName input_queryId)
  ```

  Source: [SDL_opengl_glext.h:9654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9654) · [LMX adapter: image.lm2:43302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43302) · [gl.xml:14728](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14728)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c44d64e9b80c53d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPerfQueryInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L41802)

  **Call shape [`glGetPerfQueryInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L41802):**

  ```lm2
  image\gpu\sdl\glGetPerfQueryInfoINTEL(input_queryId input_queryNameLength input_queryName input_dataSize input_noCounters input_noInstances input_capsMask)
  ```

  Source: [SDL_opengl_glext.h:9655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9655) · [LMX adapter: image.lm2:41789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41789) · [gl.xml:14733](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14733)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b8480f8ea87fd22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInstrumentsBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L28778)

  **Call shape [`glInstrumentsBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L28778):**

  ```lm2
  image\gpu\sdl\glInstrumentsBufferSGIX(input_size input_buffer)
  ```

  Source: [SDL_opengl_glext.h:12756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12756) · [LMX adapter: image.lm2:28771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28771) · [gl.xml:16786](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16786)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_283de22d6ecfa44f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPollInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L46333)

  **Call shape [`glPollInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L46333):**

  ```lm2
  image\gpu\sdl\glPollInstrumentsSGIX(input_marker_p)
  ```

  Source: [SDL_opengl_glext.h:12757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12757) · [LMX adapter: image.lm2:46328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46328) · [gl.xml:20465](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20465)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff8a0b11f0b57220).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L7838)

  **Call shape [`glReadInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L7838):**

  ```lm2
  image\gpu\sdl\glReadInstrumentsSGIX(input_marker)
  ```

  Source: [SDL_opengl_glext.h:12758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12758) · [LMX adapter: image.lm2:7833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7833) · [gl.xml:22355](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22355)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ba09f717640c72a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSelectPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L30173)

  **Call shape [`glSelectPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L30173):**

  ```lm2
  image\gpu\sdl\glSelectPerfMonitorCountersAMD(input_monitor input_enable input_group input_numCounters input_counterList)
  ```

  Source: [SDL_opengl_glext.h:5981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5981) · [LMX adapter: image.lm2:30160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30160) · [gl.xml:23356](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23356)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e5fcf5080dfdc21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStartInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L46162)

  **Call shape [`glStartInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L46162):**

  ```lm2
  image\gpu\sdl\glStartInstrumentsSGIX()
  ```

  Source: [SDL_opengl_glext.h:12759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12759) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45997)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ed05ac4bc0ddbf9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStopInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L7843)

  **Call shape [`glStopInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L7843):**

  ```lm2
  image\gpu\sdl\glStopInstrumentsSGIX(input_marker)
  ```

  Source: [SDL_opengl_glext.h:12760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12760) · [LMX adapter: image.lm2:7833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7833) · [gl.xml:23740](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23740)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04c4c03042e24d42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-queries-lifetime"></a>
### Query creation and deletion

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Measurement kind assigned to a created query. |
| `n`, `ids`, `id`, `tagIds` | Query/tag count and ID array. Creation fills the array; deletion reads it. |

- [`image\gpu\glCreateQueries`](../../docs/core_catalog/bindings/image.lm2#L21789)

  **Call shape [`glCreateQueries`](../../docs/core_catalog/bindings/image.lm2#L21789):**

  ```lm2
  image\gpu\sdl\glCreateQueries(input_target input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:3110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3110) · [LMX adapter: image.lm2:21780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21780) · [glCreateQueries.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateQueries.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a676b15b6ec0b4c).

  **Further reading:** [DevDocs: glCreateQueries](https://devdocs.io/opengl~4/glcreatequeries.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L29372)

  **Call shape [`glDeleteOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L29372):**

  ```lm2
  image\gpu\sdl\glDeleteOcclusionQueriesNV(input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10780) · [LMX adapter: image.lm2:29365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29365) · [gl.xml:10790](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10790)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf59d4ee6a641a2d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteQueries`](../../docs/core_catalog/bindings/image.lm2#L29378)

  **Call shape [`glDeleteQueries`](../../docs/core_catalog/bindings/image.lm2#L29378):**

  ```lm2
  image\gpu\sdl\glDeleteQueries(input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-838) · [LMX adapter: image.lm2:29365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29365) · [glDeleteQueries.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteQueries.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d23ebc0c56e703b).

  **Further reading:** [DevDocs: glDeleteQueries](https://devdocs.io/opengl~4/gldeletequeries.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L29384)

  **Call shape [`glDeleteQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L29384):**

  ```lm2
  image\gpu\sdl\glDeleteQueriesARB(input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:4139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4139) · [LMX adapter: image.lm2:29365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29365) · [glDeleteQueries.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteQueries.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67a646feb2528985).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L29407)

  **Call shape [`glDeleteQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L29407):**

  ```lm2
  image\gpu\sdl\glDeleteQueriesEXT(input_n input_ids)
  ```

  Source: [SDL_opengles2_gl2ext.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1297) · [LMX adapter: image.lm2:29400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29400) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ffcff5d31d5ba69).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L29235)

  **Call shape [`glDeleteQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L29235):**

  ```lm2
  image\gpu\sdl\glDeleteQueryResourceTagNV(input_n input_tagIds)
  ```

  Source: [SDL_opengl_glext.h:11210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11210) · [LMX adapter: image.lm2:29228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29228) · [gl.xml:10854](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10854)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d4f8edf4f880db8e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L28922)

  **Call shape [`glGenOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L28922):**

  ```lm2
  image\gpu\sdl\glGenOcclusionQueriesNV(input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:10779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10779) · [LMX adapter: image.lm2:28909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28909) · [gl.xml:12876](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12876)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a8d09652805b820).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenQueries`](../../docs/core_catalog/bindings/image.lm2#L28928)

  **Call shape [`glGenQueries`](../../docs/core_catalog/bindings/image.lm2#L28928):**

  ```lm2
  image\gpu\sdl\glGenQueries(input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-837) · [LMX adapter: image.lm2:28909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28909) · [glGenQueries.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenQueries.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d43725530f00454).

  **Further reading:** [DevDocs: glGenQueries](https://devdocs.io/opengl~4/glgenqueries.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L28934)

  **Call shape [`glGenQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L28934):**

  ```lm2
  image\gpu\sdl\glGenQueriesARB(input_n input_ids)
  ```

  Source: [SDL_opengl_glext.h:4138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4138) · [LMX adapter: image.lm2:28909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28909) · [glGenQueries.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenQueries.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf6e8caf375e8163).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L28957)

  **Call shape [`glGenQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L28957):**

  ```lm2
  image\gpu\sdl\glGenQueriesEXT(input_n input_ids)
  ```

  Source: [SDL_opengles2_gl2ext.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1296) · [LMX adapter: image.lm2:28950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28950) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b6afe8164aed4bc6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L28767)

  **Call shape [`glGenQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L28767):**

  ```lm2
  image\gpu\sdl\glGenQueryResourceTagNV(input_n input_tagIds)
  ```

  Source: [SDL_opengl_glext.h:11209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11209) · [LMX adapter: image.lm2:28760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28760) · [gl.xml:12930](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12930)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c970dc5ba08b6a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L8913)

  **Call shape [`glIsOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L8913):**

  ```lm2
  image\gpu\sdl\glIsOcclusionQueryNV(input_id)
  ```

  Source: [SDL_opengl_glext.h:10781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10781) · [LMX adapter: image.lm2:8908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8908) · [gl.xml:16978](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16978)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a56e5728184fdf27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsQuery`](../../docs/core_catalog/bindings/image.lm2#L8923)

  **Call shape [`glIsQuery`](../../docs/core_catalog/bindings/image.lm2#L8923):**

  ```lm2
  image\gpu\sdl\glIsQuery(input_id)
  ```

  <a id="worked-capi_ef89ccb8e442f1e3"></a>
  **LMX example · `glIsQuery`**

  Collect the inputs of `glIsQuery` in one method description.

  ```lm2
  ReadGlIsQuery:
      id :image\gpu\sdl\GLuint
      return: image\gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image\gpu\sdl\glIsQuery(id)
  ```

  Calling `run` yields a `GLAPI_GLboolean_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-839) · [LMX adapter: image.lm2:8908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8908) · [glIsQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsQuery.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef89ccb8e442f1e3).

  **Further reading:** [DevDocs: glIsQuery](https://devdocs.io/opengl~4/glisquery.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsQueryARB`](../../docs/core_catalog/bindings/image.lm2#L8928)

  **Call shape [`glIsQueryARB`](../../docs/core_catalog/bindings/image.lm2#L8928):**

  ```lm2
  image\gpu\sdl\glIsQueryARB(input_id)
  ```

  Source: [SDL_opengl_glext.h:4140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4140) · [LMX adapter: image.lm2:8908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8908) · [glIsQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsQuery.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee39751ed2cc461a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L8991)

  **Call shape [`glIsQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L8991):**

  ```lm2
  image\gpu\sdl\glIsQueryEXT(input_id)
  ```

  Source: [SDL_opengles2_gl2ext.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1298) · [LMX adapter: image.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8986) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0291fc5a3a036e6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-queries-measurement"></a>
### Beginning and ending a measurement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target`, `id`, `index` | Measurement kind, result query and stream index for indexed measurements. End closes the active measurement of that kind. |

- [`image\gpu\glBeginOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L8952)

  **Call shape [`glBeginOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L8952):**

  ```lm2
  image\gpu\sdl\glBeginOcclusionQueryNV(input_id)
  ```

  Source: [SDL_opengl_glext.h:10782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10782) · [LMX adapter: image.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8942) · [gl.xml:7456](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7456)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69b239b27bdfd442).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginQuery`](../../docs/core_catalog/bindings/image.lm2#L22315)

  **Call shape [`glBeginQuery`](../../docs/core_catalog/bindings/image.lm2#L22315):**

  ```lm2
  image\gpu\sdl\glBeginQuery(input_target input_id)
  ```

  Source: [SDL_opengl_glext.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-840) · [LMX adapter: image.lm2:22307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22307) · [glBeginQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glBeginQuery.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2946a3754956e79d).

  **Further reading:** [DevDocs: glBeginQuery](https://devdocs.io/opengl~4/glbeginquery.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginQueryARB`](../../docs/core_catalog/bindings/image.lm2#L22322)

  **Call shape [`glBeginQueryARB`](../../docs/core_catalog/bindings/image.lm2#L22322):**

  ```lm2
  image\gpu\sdl\glBeginQueryARB(input_target input_id)
  ```

  Source: [SDL_opengl_glext.h:4141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4141) · [LMX adapter: image.lm2:22307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22307) · [glBeginQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glBeginQuery.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb0d13e81ddd6472).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L22352)

  **Call shape [`glBeginQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L22352):**

  ```lm2
  image\gpu\sdl\glBeginQueryEXT(input_target input_id)
  ```

  Source: [SDL_opengles2_gl2ext.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1299) · [LMX adapter: image.lm2:22345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22345) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80130c6187c27098).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L23337)

  **Call shape [`glBeginQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L23337):**

  ```lm2
  image\gpu\sdl\glBeginQueryIndexed(input_target input_index input_id)
  ```

  Source: [SDL_opengl_glext.h:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2098) · [LMX adapter: image.lm2:23329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23329) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87aa265c2f3caee2).

  **Further reading:** [DevDocs: glBeginQueryIndexed](https://devdocs.io/opengl~4/glbeginqueryindexed.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L46047)

  **Call shape [`glEndOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L46047):**

  ```lm2
  image\gpu\sdl\glEndOcclusionQueryNV()
  ```

  Source: [SDL_opengl_glext.h:10783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10783) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45997)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f896a7798143cc90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndQuery`](../../docs/core_catalog/bindings/image.lm2#L6208)

  **Call shape [`glEndQuery`](../../docs/core_catalog/bindings/image.lm2#L6208):**

  ```lm2
  image\gpu\sdl\glEndQuery(input_target)
  ```

  <a id="worked-capi_148a8f6561adc276"></a>
  **LMX example · `glEndQuery`**

  Count calls to `glEndQuery` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glEndQuery(target)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-841) · [LMX adapter: image.lm2:6202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6202) · [glBeginQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glBeginQuery.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_148a8f6561adc276).

  **Further reading:** [DevDocs: glEndQuery](https://devdocs.io/opengl~4/glbeginquery.xhtml#glEndQuery) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndQueryARB`](../../docs/core_catalog/bindings/image.lm2#L6214)

  **Call shape [`glEndQueryARB`](../../docs/core_catalog/bindings/image.lm2#L6214):**

  ```lm2
  image\gpu\sdl\glEndQueryARB(input_target)
  ```

  Source: [SDL_opengl_glext.h:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4142) · [LMX adapter: image.lm2:6202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6202) · [glBeginQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glBeginQuery.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_180c13a707fb34e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L6286)

  **Call shape [`glEndQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L6286):**

  ```lm2
  image\gpu\sdl\glEndQueryEXT(input_target)
  ```

  Source: [SDL_opengles2_gl2ext.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1300) · [LMX adapter: image.lm2:6281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6281) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe32c7852bb3c8ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L22404)

  **Call shape [`glEndQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L22404):**

  ```lm2
  image\gpu\sdl\glEndQueryIndexed(input_target input_index)
  ```

  Source: [SDL_opengl_glext.h:2099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2099) · [LMX adapter: image.lm2:22373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22373) · [gl.xml:11904](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11904)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c1caaa0079ccb44).

  **Further reading:** [DevDocs: glEndQueryIndexed](https://devdocs.io/opengl~4/glbeginqueryindexed.xhtml#glEndQueryIndexed) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-queries-results"></a>
### Measurement availability and results

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `target`, `index`, `gpu` | Query/measurement kind, stream index and selected GPU. |
| `pname`, `params` | Result or availability selector and output value storage. |
| `buffer`, `offset` | GPU result buffer and byte offset. |

- [`image\gpu\glGetOcclusionQueryivNV`](../../docs/core_catalog/bindings/image.lm2#L33780)

  **Call shape [`glGetOcclusionQueryivNV`](../../docs/core_catalog/bindings/image.lm2#L33780):**

  ```lm2
  image\gpu\sdl\glGetOcclusionQueryivNV(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10784) · [LMX adapter: image.lm2:33771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33771) · [gl.xml:14563](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14563)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2cefe715b89b5cd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetOcclusionQueryuivNV`](../../docs/core_catalog/bindings/image.lm2#L34308)

  **Call shape [`glGetOcclusionQueryuivNV`](../../docs/core_catalog/bindings/image.lm2#L34308):**

  ```lm2
  image\gpu\sdl\glGetOcclusionQueryuivNV(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10785) · [LMX adapter: image.lm2:34299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34299) · [gl.xml:14569](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14569)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e386a51547322f9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryBufferObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L40480)

  **Call shape [`glGetQueryBufferObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L40480):**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjecti64v(input_id input_buffer input_pname input_offset)
  ```

  Source: [SDL_opengl_glext.h:3111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3111) · [LMX adapter: image.lm2:40468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40468) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_958024e94eae7738).

  **Further reading:** [DevDocs: glGetQueryBufferObjecti64v](https://devdocs.io/opengl~4/glgetqueryobject.xhtml#glGetQueryBufferObjecti64v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryBufferObjectiv`](../../docs/core_catalog/bindings/image.lm2#L40490)

  **Call shape [`glGetQueryBufferObjectiv`](../../docs/core_catalog/bindings/image.lm2#L40490):**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjectiv(input_id input_buffer input_pname input_offset)
  ```

  Source: [SDL_opengl_glext.h:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3112) · [LMX adapter: image.lm2:40468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40468) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0227ae0d0dbeffc4).

  **Further reading:** [DevDocs: glGetQueryBufferObjectiv](https://devdocs.io/opengl~4/glgetqueryobject.xhtml#glGetQueryBufferObjectiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryBufferObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L40500)

  **Call shape [`glGetQueryBufferObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L40500):**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjectui64v(input_id input_buffer input_pname input_offset)
  ```

  Source: [SDL_opengl_glext.h:3113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3113) · [LMX adapter: image.lm2:40468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40468) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_316c58cf0e239bc1).

  **Further reading:** [DevDocs: glGetQueryBufferObjectui64v](https://devdocs.io/opengl~4/glgetqueryobject.xhtml#glGetQueryBufferObjectui64v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryBufferObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L40510)

  **Call shape [`glGetQueryBufferObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L40510):**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjectuiv(input_id input_buffer input_pname input_offset)
  ```

  Source: [SDL_opengl_glext.h:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3114) · [LMX adapter: image.lm2:40468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40468) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a59074fd1577cb8).

  **Further reading:** [DevDocs: glGetQueryBufferObjectuiv](https://devdocs.io/opengl~4/glgetqueryobject.xhtml#glGetQueryBufferObjectuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryIndexediv`](../../docs/core_catalog/bindings/image.lm2#L22866)

  **Call shape [`glGetQueryIndexediv`](../../docs/core_catalog/bindings/image.lm2#L22866):**

  ```lm2
  image\gpu\sdl\glGetQueryIndexediv(input_target input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:2100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2100) · [LMX adapter: image.lm2:22844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22844) · [glGetQueryIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00de9c0818a2502e).

  **Further reading:** [DevDocs: glGetQueryIndexediv](https://devdocs.io/opengl~4/glgetqueryindexed.xhtml#glGetQueryIndexediv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L34242)

  **Call shape [`glGetQueryObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L34242):**

  ```lm2
  image\gpu\sdl\glGetQueryObjecti64v(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1885) · [LMX adapter: image.lm2:34229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34229) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e54387b6650cd83).

  **Further reading:** [DevDocs: glGetQueryObjecti64v](https://devdocs.io/opengl~4/glgetqueryobject.xhtml#glGetQueryObjecti64v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryObjecti64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34253)

  **Call shape [`glGetQueryObjecti64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34253):**

  ```lm2
  image\gpu\sdl\glGetQueryObjecti64vEXT(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8992) · [LMX adapter: image.lm2:34229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34229) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b735fd3d612b107a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryObjectiv`](../../docs/core_catalog/bindings/image.lm2#L33798)

  **Call shape [`glGetQueryObjectiv`](../../docs/core_catalog/bindings/image.lm2#L33798):**

  ```lm2
  image\gpu\sdl\glGetQueryObjectiv(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-843) · [LMX adapter: image.lm2:33771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33771) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06c78cf87f6cdc85).

  **Further reading:** [DevDocs: glGetQueryObjectiv](https://devdocs.io/opengl~4/glgetqueryobject.xhtml#glGetQueryObjectiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryObjectivARB`](../../docs/core_catalog/bindings/image.lm2#L33809)

  **Call shape [`glGetQueryObjectivARB`](../../docs/core_catalog/bindings/image.lm2#L33809):**

  ```lm2
  image\gpu\sdl\glGetQueryObjectivARB(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:4144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4144) · [LMX adapter: image.lm2:33771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33771) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_20985d72d4953a6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryObjectivEXT`](../../docs/core_catalog/bindings/image.lm2#L33833)

  **Call shape [`glGetQueryObjectivEXT`](../../docs/core_catalog/bindings/image.lm2#L33833):**

  ```lm2
  image\gpu\sdl\glGetQueryObjectivEXT(input_id input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1303) · [LMX adapter: image.lm2:33820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33820) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b5dd087352404930).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L34465)

  **Call shape [`glGetQueryObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L34465):**

  ```lm2
  image\gpu\sdl\glGetQueryObjectui64v(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1886) · [LMX adapter: image.lm2:34452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34452) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dd631c85eb5925f1).

  **Further reading:** [DevDocs: glGetQueryObjectui64v](https://devdocs.io/opengl~4/glgetqueryobject.xhtml#glGetQueryObjectui64v) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryObjectui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34476)

  **Call shape [`glGetQueryObjectui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34476):**

  ```lm2
  image\gpu\sdl\glGetQueryObjectui64vEXT(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8993) · [LMX adapter: image.lm2:34452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34452) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b71f670cf8a62d85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L34319)

  **Call shape [`glGetQueryObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L34319):**

  ```lm2
  image\gpu\sdl\glGetQueryObjectuiv(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-844) · [LMX adapter: image.lm2:34299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34299) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_229ebe16c1d64647).

  **Further reading:** [DevDocs: glGetQueryObjectuiv](https://devdocs.io/opengl~4/glgetqueryobject.xhtml#glGetQueryObjectuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryObjectuivARB`](../../docs/core_catalog/bindings/image.lm2#L34330)

  **Call shape [`glGetQueryObjectuivARB`](../../docs/core_catalog/bindings/image.lm2#L34330):**

  ```lm2
  image\gpu\sdl\glGetQueryObjectuivARB(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:4145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4145) · [LMX adapter: image.lm2:34299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34299) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38a77883db918d75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryObjectuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34343)

  **Call shape [`glGetQueryObjectuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34343):**

  ```lm2
  image\gpu\sdl\glGetQueryObjectuivEXT(input_id input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1304) · [LMX adapter: image.lm2:34334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34334) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_695e4a2a7608c60c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryiv`](../../docs/core_catalog/bindings/image.lm2#L16511)

  **Call shape [`glGetQueryiv`](../../docs/core_catalog/bindings/image.lm2#L16511):**

  ```lm2
  image\gpu\sdl\glGetQueryiv(input_target input_pname input_params)
  ```

  <a id="worked-capi_632c1c680bb0f1b4"></a>
  **LMX example · `glGetQueryiv`**

  Count calls to `glGetQueryiv` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glGetQueryiv(target pname params)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-842) · [LMX adapter: image.lm2:16401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16401) · [glGetQueryiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryiv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_632c1c680bb0f1b4).

  **Further reading:** [DevDocs: glGetQueryiv](https://devdocs.io/opengl~4/glgetqueryiv.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryivARB`](../../docs/core_catalog/bindings/image.lm2#L16521)

  **Call shape [`glGetQueryivARB`](../../docs/core_catalog/bindings/image.lm2#L16521):**

  ```lm2
  image\gpu\sdl\glGetQueryivARB(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:4143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4143) · [LMX adapter: image.lm2:16401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16401) · [glGetQueryiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryiv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1cca864317faa61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetQueryivEXT`](../../docs/core_catalog/bindings/image.lm2#L16658)

  **Call shape [`glGetQueryivEXT`](../../docs/core_catalog/bindings/image.lm2#L16658):**

  ```lm2
  image\gpu\sdl\glGetQueryivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1302) · [LMX adapter: image.lm2:16650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16650) · [gl.xml:15187](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15187)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a032f9c1334c955a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastGetQueryObjecti64vNV`](../../docs/core_catalog/bindings/image.lm2#L40705)

  **Call shape [`glMulticastGetQueryObjecti64vNV`](../../docs/core_catalog/bindings/image.lm2#L40705):**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjecti64vNV(input_gpu input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10457) · [LMX adapter: image.lm2:40695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40695) · [gl.xml:19241](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19241)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2aee12e54ff13439).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastGetQueryObjectivNV`](../../docs/core_catalog/bindings/image.lm2#L40620)

  **Call shape [`glMulticastGetQueryObjectivNV`](../../docs/core_catalog/bindings/image.lm2#L40620):**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjectivNV(input_gpu input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10455) · [LMX adapter: image.lm2:40610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40610) · [gl.xml:19248](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19248)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_738df7317f13c77a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastGetQueryObjectui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40755)

  **Call shape [`glMulticastGetQueryObjectui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40755):**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjectui64vNV(input_gpu input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10458) · [LMX adapter: image.lm2:40745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40745) · [gl.xml:19255](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19255)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5d47fcb58c0e9b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastGetQueryObjectuivNV`](../../docs/core_catalog/bindings/image.lm2#L40740)

  **Call shape [`glMulticastGetQueryObjectuivNV`](../../docs/core_catalog/bindings/image.lm2#L40740):**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjectuivNV(input_gpu input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10456) · [LMX adapter: image.lm2:40730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40730) · [gl.xml:19262](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19262)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7266dcb26ee5029).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-queries-resource-state"></a>
### Resource state and descriptions

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `cb`, `fb`, `img`, `pip`, `shd`, `smp`, `view` | Buffer, framebuffer, image, pipeline, shader, sampler or view whose state is queried. |
| `desc` | Description whose default values are calculated. |
| `fmt`, `width`, `height`, `row_align_bytes` | Pixel format, image dimensions and row-byte alignment for pitch calculation. |

- [`image\gpu\scb_query_cmdbuf_info`](../../docs/core_catalog/bindings/image.lm2#L56911)

  query current command buffer properties

  **Call shape [`scb_query_cmdbuf_info`](../../docs/core_catalog/bindings/image.lm2#L56911):**

  ```lm2
  image\gpu\sokol\scb_query_cmdbuf_info(input_cb)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1305) · [LMX adapter: image.lm2:56905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56905)

  Source: [sokol_cmdbuf.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-444) · [LMX adapter: image.lm2:56905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56905) · [sokol_cmdbuf.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-445) · [LMX adapter: image.lm2:56905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56905)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_838140879eaa6e1a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_query_cmdbuf_state`](../../docs/core_catalog/bindings/image.lm2#L56921)

  query command buffer resource state (valid, failed, invalid)

  **Call shape [`scb_query_cmdbuf_state`](../../docs/core_catalog/bindings/image.lm2#L56921):**

  ```lm2
  image\gpu\sokol\scb_query_cmdbuf_state(input_cb)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1299) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915)

  Source: [sokol_cmdbuf.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-442) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915) · [sokol_cmdbuf.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-443) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56915)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7ecd18d74d578286).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_query_framebuffer_desc`](../../docs/core_catalog/bindings/image.lm2#L56972)

  query the framebuffer desc, with default values patched in

  **Call shape [`sfb_query_framebuffer_desc`](../../docs/core_catalog/bindings/image.lm2#L56972):**

  ```lm2
  image\gpu\sokol\sfb_query_framebuffer_desc(input_fb)
  ```

  **Implementation in header:** [sokol_framebuffer.h:5594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5594) · [LMX adapter: image.lm2:56966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56966)

  Source: [sokol_framebuffer.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-553) · [LMX adapter: image.lm2:56966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56966) · [sokol_framebuffer.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-554) · [LMX adapter: image.lm2:56966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56966)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_46973499858fb29b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_query_framebuffer_info`](../../docs/core_catalog/bindings/image.lm2#L56982)

  query current framebuffer properties

  **Call shape [`sfb_query_framebuffer_info`](../../docs/core_catalog/bindings/image.lm2#L56982):**

  ```lm2
  image\gpu\sokol\sfb_query_framebuffer_info(input_fb)
  ```

  **Implementation in header:** [sokol_framebuffer.h:5560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5560) · [LMX adapter: image.lm2:56976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56976)

  Source: [sokol_framebuffer.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-551) · [LMX adapter: image.lm2:56976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56976) · [sokol_framebuffer.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-552) · [LMX adapter: image.lm2:56976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56976)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a342b8e63fa0d465).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_query_framebuffer_state`](../../docs/core_catalog/bindings/image.lm2#L56992)

  query framebuffer resource state (valid or failed)

  **Call shape [`sfb_query_framebuffer_state`](../../docs/core_catalog/bindings/image.lm2#L56992):**

  ```lm2
  image\gpu\sokol\sfb_query_framebuffer_state(input_fb)
  ```

  **Implementation in header:** [sokol_framebuffer.h:5554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5554) · [LMX adapter: image.lm2:56986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56986)

  Source: [sokol_framebuffer.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-549) · [LMX adapter: image.lm2:56986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56986) · [sokol_framebuffer.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-550) · [LMX adapter: image.lm2:56986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56986)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_037e1ee040cc35cc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_d3d11_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57090)

  D3D11: get internal buffer resource objects

  **Call shape [`sg_d3d11_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57090):**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_buffer_info(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:30564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30564) · [LMX adapter: image.lm2:57084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57084)

  Source: [sokol_gfx.h:6550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6550) · [LMX adapter: image.lm2:57084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57084) · [sokol_gfx.h:6551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6551) · [LMX adapter: image.lm2:57084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57084)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_50a0653fa3bea8e9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6551 (sokol: sg_d3d11_query_buffer_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6551) · [LMX adapter: image.lm2:57084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57084)

- [`image\gpu\sg_d3d11_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57223)

  D3D11: get internal image resource objects

  **Call shape [`sg_d3d11_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57223):**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_image_info(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30578) · [LMX adapter: image.lm2:57217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57217)

  Source: [sokol_gfx.h:6552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6552) · [LMX adapter: image.lm2:57217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57217) · [sokol_gfx.h:6553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6553) · [LMX adapter: image.lm2:57217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57217)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ca06fc0762145145).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6553 (sokol: sg_d3d11_query_image_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6553) · [LMX adapter: image.lm2:57217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57217)

- [`image\gpu\sg_d3d11_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57346)

  D3D11: get internal pipeline resource objects

  **Call shape [`sg_d3d11_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57346):**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_pipeline_info(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:30626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30626) · [LMX adapter: image.lm2:57340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57340)

  Source: [sokol_gfx.h:6558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6558) · [LMX adapter: image.lm2:57340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57340) · [sokol_gfx.h:6559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6559) · [LMX adapter: image.lm2:57340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57340)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fc6dbc9febb90a87).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6559 (sokol: sg_d3d11_query_pipeline_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6559) · [LMX adapter: image.lm2:57340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57340)

- [`image\gpu\sg_d3d11_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57442)

  D3D11: get internal sampler resource objects

  **Call shape [`sg_d3d11_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57442):**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_sampler_info(input_smp)
  ```

  **Implementation in header:** [sokol_gfx.h:30594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30594) · [LMX adapter: image.lm2:57436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57436)

  Source: [sokol_gfx.h:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6554) · [LMX adapter: image.lm2:57436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57436) · [sokol_gfx.h:6555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6555) · [LMX adapter: image.lm2:57436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57436)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_afee6860332f9683).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6555 (sokol: sg_d3d11_query_sampler_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6555) · [LMX adapter: image.lm2:57436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57436)

- [`image\gpu\sg_d3d11_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57533)

  D3D11: get internal shader resource objects

  **Call shape [`sg_d3d11_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57533):**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_shader_info(input_shd)
  ```

  **Implementation in header:** [sokol_gfx.h:30608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30608) · [LMX adapter: image.lm2:57527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57527)

  Source: [sokol_gfx.h:6556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6556) · [LMX adapter: image.lm2:57527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57527) · [sokol_gfx.h:6557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6557) · [LMX adapter: image.lm2:57527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57527)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fc09662a54efe2c2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6557 (sokol: sg_d3d11_query_shader_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6557) · [LMX adapter: image.lm2:57527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57527)

- [`image\gpu\sg_d3d11_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57633)

  D3D11: get internal view resource objects

  **Call shape [`sg_d3d11_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57633):**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_view_info(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:30643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30643) · [LMX adapter: image.lm2:57627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57627)

  Source: [sokol_gfx.h:6560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6560) · [LMX adapter: image.lm2:57627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57627) · [sokol_gfx.h:6561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6561) · [LMX adapter: image.lm2:57627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57627)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_917a2c5203f338a0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6561 (sokol: sg_d3d11_query_view_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6561) · [LMX adapter: image.lm2:57627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57627)

- [`image\gpu\sg_gl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57100)

  GL: get internal buffer resource objects

  **Call shape [`sg_gl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57100):**

  ```lm2
  image\gpu\sokol\sg_gl_query_buffer_info(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:30937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30937) · [LMX adapter: image.lm2:57094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57094)

  Source: [sokol_gfx.h:6605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6605) · [LMX adapter: image.lm2:57094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57094) · [sokol_gfx.h:6606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6606) · [LMX adapter: image.lm2:57094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57094)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_40c4068eba976987).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6606 (sokol: sg_gl_query_buffer_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6606) · [LMX adapter: image.lm2:57094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57094)

- [`image\gpu\sg_gl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57233)

  GL: get internal image resource objects

  **Call shape [`sg_gl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57233):**

  ```lm2
  image\gpu\sokol\sg_gl_query_image_info(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30954) · [LMX adapter: image.lm2:57227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57227)

  Source: [sokol_gfx.h:6607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6607) · [LMX adapter: image.lm2:57227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57227) · [sokol_gfx.h:6608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6608) · [LMX adapter: image.lm2:57227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57227)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7638835bd159df24).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6608 (sokol: sg_gl_query_image_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6608) · [LMX adapter: image.lm2:57227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57227)

- [`image\gpu\sg_gl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57452)

  GL: get internal sampler resource objects

  **Call shape [`sg_gl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57452):**

  ```lm2
  image\gpu\sokol\sg_gl_query_sampler_info(input_smp)
  ```

  **Implementation in header:** [sokol_gfx.h:30972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30972) · [LMX adapter: image.lm2:57446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57446)

  Source: [sokol_gfx.h:6609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6609) · [LMX adapter: image.lm2:57446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57446) · [sokol_gfx.h:6610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6610) · [LMX adapter: image.lm2:57446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57446)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7f8b0113b465c04b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6610 (sokol: sg_gl_query_sampler_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6610) · [LMX adapter: image.lm2:57446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57446)

- [`image\gpu\sg_gl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57543)

  GL: get internal shader resource objects

  **Call shape [`sg_gl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57543):**

  ```lm2
  image\gpu\sokol\sg_gl_query_shader_info(input_shd)
  ```

  **Implementation in header:** [sokol_gfx.h:30986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30986) · [LMX adapter: image.lm2:57537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57537)

  Source: [sokol_gfx.h:6611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6611) · [LMX adapter: image.lm2:57537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57537) · [sokol_gfx.h:6612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6612) · [LMX adapter: image.lm2:57537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57537)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3788fdb4396a0267).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6612 (sokol: sg_gl_query_shader_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6612) · [LMX adapter: image.lm2:57537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57537)

- [`image\gpu\sg_gl_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57643)

  GL: get internal view resource objects

  **Call shape [`sg_gl_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57643):**

  ```lm2
  image\gpu\sokol\sg_gl_query_view_info(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:31000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-31000) · [LMX adapter: image.lm2:57637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57637)

  Source: [sokol_gfx.h:6613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6613) · [LMX adapter: image.lm2:57637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57637) · [sokol_gfx.h:6614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6614) · [LMX adapter: image.lm2:57637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57637)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e8b895ded74f4817).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6614 (sokol: sg_gl_query_view_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6614) · [LMX adapter: image.lm2:57637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57637)

- [`image\gpu\sg_mtl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57110)

  Metal: get internal __bridge-casted buffer resource objects

  **Call shape [`sg_mtl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57110):**

  ```lm2
  image\gpu\sokol\sg_mtl_query_buffer_info(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:30708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30708) · [LMX adapter: image.lm2:57104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57104)

  Source: [sokol_gfx.h:6571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6571) · [LMX adapter: image.lm2:57104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57104) · [sokol_gfx.h:6572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6572) · [LMX adapter: image.lm2:57104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57104)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_922b23adc829ee28).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6572 (sokol: sg_mtl_query_buffer_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6572) · [LMX adapter: image.lm2:57104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57104)

- [`image\gpu\sg_mtl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57279)

  Metal: get internal __bridge-casted image resource objects

  **Call shape [`sg_mtl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57279):**

  ```lm2
  image\gpu\sokol\sg_mtl_query_image_info(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30727) · [LMX adapter: image.lm2:57273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57273)

  Source: [sokol_gfx.h:6573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6573) · [LMX adapter: image.lm2:57273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57273) · [sokol_gfx.h:6574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6574) · [LMX adapter: image.lm2:57273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57273)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_62c87473198c2377).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6574 (sokol: sg_mtl_query_image_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6574) · [LMX adapter: image.lm2:57273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57273)

- [`image\gpu\sg_mtl_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57356)

  Metal: get internal __bridge-casted pipeline resource objects

  **Call shape [`sg_mtl_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57356):**

  ```lm2
  image\gpu\sokol\sg_mtl_query_pipeline_info(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:30791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30791) · [LMX adapter: image.lm2:57350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57350)

  Source: [sokol_gfx.h:6579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6579) · [LMX adapter: image.lm2:57350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57350) · [sokol_gfx.h:6580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6580) · [LMX adapter: image.lm2:57350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57350)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e28a815c982cbce9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6580 (sokol: sg_mtl_query_pipeline_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6580) · [LMX adapter: image.lm2:57350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57350)

- [`image\gpu\sg_mtl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57462)

  Metal: get internal __bridge-casted sampler resource objects

  **Call shape [`sg_mtl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57462):**

  ```lm2
  image\gpu\sokol\sg_mtl_query_sampler_info(input_smp)
  ```

  **Implementation in header:** [sokol_gfx.h:30746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30746) · [LMX adapter: image.lm2:57456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57456)

  Source: [sokol_gfx.h:6575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6575) · [LMX adapter: image.lm2:57456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57456) · [sokol_gfx.h:6576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6576) · [LMX adapter: image.lm2:57456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57456)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_162617a4eb23ea01).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6576 (sokol: sg_mtl_query_sampler_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6576) · [LMX adapter: image.lm2:57456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57456)

- [`image\gpu\sg_mtl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57553)

  Metal: get internal __bridge-casted shader resource objects

  **Call shape [`sg_mtl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57553):**

  ```lm2
  image\gpu\sokol\sg_mtl_query_shader_info(input_shd)
  ```

  **Implementation in header:** [sokol_gfx.h:30762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30762) · [LMX adapter: image.lm2:57547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57547)

  Source: [sokol_gfx.h:6577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6577) · [LMX adapter: image.lm2:57547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57547) · [sokol_gfx.h:6578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6578) · [LMX adapter: image.lm2:57547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e6cf78e8b5912925).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6578 (sokol: sg_mtl_query_shader_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6578) · [LMX adapter: image.lm2:57547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57547)

- [`image\gpu\sg_query_backend`](../../docs/core_catalog/bindings/image.lm2#L56034)

  **Call shape [`sg_query_backend`](../../docs/core_catalog/bindings/image.lm2#L56034):**

  ```lm2
  image\gpu\sokol\sg_query_backend()
  ```

  **Implementation in header:** [sokol_gfx.h:28827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28827) · [LMX adapter: image.lm2:56022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56022)

  Source: [sokol_gfx.h:6340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6340) · [LMX adapter: image.lm2:56022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56022)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_96ebffc685c00a9b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6340 (sokol: sg_query_backend)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6340) · [LMX adapter: image.lm2:56022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56022)

- [`image\gpu\sg_query_buffer_defaults`](../../docs/core_catalog/bindings/image.lm2#L56585)

  get resource creation desc struct with their default values replaced

  **Call shape [`sg_query_buffer_defaults`](../../docs/core_catalog/bindings/image.lm2#L56585):**

  ```lm2
  image\gpu\sokol\sg_query_buffer_defaults(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:30518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30518) · [LMX adapter: image.lm2:56579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56579)

  Source: [sokol_gfx.h:6368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6368) · [LMX adapter: image.lm2:56579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56579) · [sokol_gfx.h:6369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6369) · [LMX adapter: image.lm2:56579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56579)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6e6b2b4dbcd182d7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6369 (sokol: sg_query_buffer_defaults)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6369) · [LMX adapter: image.lm2:56579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56579)

- [`image\gpu\sg_query_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L57061)

  get desc structs matching a specific resource (NOTE that not all creation attributes may be provided)

  **Call shape [`sg_query_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L57061):**

  ```lm2
  image\gpu\sokol\sg_query_buffer_desc(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:30229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30229) · [LMX adapter: image.lm2:57055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57055)

  Source: [sokol_gfx.h:6361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6361) · [LMX adapter: image.lm2:57055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57055) · [sokol_gfx.h:6362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6362) · [LMX adapter: image.lm2:57055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57055)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fa304bbf38b053dd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6362 (sokol: sg_query_buffer_desc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6362) · [LMX adapter: image.lm2:57055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57055)

- [`image\gpu\sg_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57071)

  get runtime information about a resource

  **Call shape [`sg_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57071):**

  ```lm2
  image\gpu\sokol\sg_query_buffer_info(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:30143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30143) · [LMX adapter: image.lm2:57065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57065)

  Source: [sokol_gfx.h:6354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6354) · [LMX adapter: image.lm2:57065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57065) · [sokol_gfx.h:6355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6355) · [LMX adapter: image.lm2:57065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57065)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_61da51dc43fb38d9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6355 (sokol: sg_query_buffer_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6355) · [LMX adapter: image.lm2:57065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57065)

- [`image\gpu\sg_query_buffer_size`](../../docs/core_catalog/bindings/image.lm2#L57140)

  assorted query functions

  **Call shape [`sg_query_buffer_size`](../../docs/core_catalog/bindings/image.lm2#L57140):**

  ```lm2
  image\gpu\sokol\sg_query_buffer_size(input_buf)
  ```

  <a id="worked-capi_5c8f02a8b41b6479"></a>
  **LMX example · `sg_query_buffer_size`**

  Compare the result of `sg_query_buffer_size` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t image\gpu\sokol\sg_query_buffer_size(buf)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [sokol_gfx.h:30240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30240) · [LMX adapter: image.lm2:57134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57134)

  Source: [sokol_gfx.h:6375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6375) · [LMX adapter: image.lm2:57134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57134) · [sokol_gfx.h:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6376) · [LMX adapter: image.lm2:57134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57134)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5c8f02a8b41b6479).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6376 (sokol: sg_query_buffer_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6376) · [LMX adapter: image.lm2:57134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57134)

- [`image\gpu\sg_query_buffer_state`](../../docs/core_catalog/bindings/image.lm2#L57120)

  get current state of a resource (INITIAL, ALLOC, VALID, FAILED, INVALID)

  **Call shape [`sg_query_buffer_state`](../../docs/core_catalog/bindings/image.lm2#L57120):**

  ```lm2
  image\gpu\sokol\sg_query_buffer_state(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:29293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29293) · [LMX adapter: image.lm2:57114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57114)

  Source: [sokol_gfx.h:6347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6347) · [LMX adapter: image.lm2:57114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57114) · [sokol_gfx.h:6348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6348) · [LMX adapter: image.lm2:57114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57114)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4a9c4aa72e703ed4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6348 (sokol: sg_query_buffer_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6348) · [LMX adapter: image.lm2:57114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57114)

- [`image\gpu\sg_query_buffer_usage`](../../docs/core_catalog/bindings/image.lm2#L57080)

  **Call shape [`sg_query_buffer_usage`](../../docs/core_catalog/bindings/image.lm2#L57080):**

  ```lm2
  image\gpu\sokol\sg_query_buffer_usage(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:30249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30249) · [LMX adapter: image.lm2:57075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57075)

  Source: [sokol_gfx.h:6377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6377) · [LMX adapter: image.lm2:57075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57075)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3fd68c8d618a2f18).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6377 (sokol: sg_query_buffer_usage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6377) · [LMX adapter: image.lm2:57075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57075)

- [`image\gpu\sg_query_desc`](../../docs/core_catalog/bindings/image.lm2#L56052)

  getting information

  **Call shape [`sg_query_desc`](../../docs/core_catalog/bindings/image.lm2#L56052):**

  ```lm2
  image\gpu\sokol\sg_query_desc()
  ```

  **Implementation in header:** [sokol_gfx.h:28822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28822) · [LMX adapter: image.lm2:56046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56046)

  Source: [sokol_gfx.h:6338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6338) · [LMX adapter: image.lm2:56046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56046) · [sokol_gfx.h:6339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6339) · [LMX adapter: image.lm2:56046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56046)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9613dda770f3bdd6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6339 (sokol: sg_query_desc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6339) · [LMX adapter: image.lm2:56046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56046)

- [`image\gpu\sg_query_features`](../../docs/core_catalog/bindings/image.lm2#L56068)

  **Call shape [`sg_query_features`](../../docs/core_catalog/bindings/image.lm2#L56068):**

  ```lm2
  image\gpu\sokol\sg_query_features()
  ```

  **Implementation in header:** [sokol_gfx.h:28832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28832) · [LMX adapter: image.lm2:56063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56063)

  Source: [sokol_gfx.h:6341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6341) · [LMX adapter: image.lm2:56063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56063)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_913e3fbfef94c03a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6341 (sokol: sg_query_features)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6341) · [LMX adapter: image.lm2:56063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56063)

- [`image\gpu\sg_query_image_defaults`](../../docs/core_catalog/bindings/image.lm2#L56645)

  **Call shape [`sg_query_image_defaults`](../../docs/core_catalog/bindings/image.lm2#L56645):**

  ```lm2
  image\gpu\sokol\sg_query_image_defaults(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:30523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30523) · [LMX adapter: image.lm2:56640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56640)

  Source: [sokol_gfx.h:6370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6370) · [LMX adapter: image.lm2:56640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56640)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b951bb50119e04fe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6370 (sokol: sg_query_image_defaults)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6370) · [LMX adapter: image.lm2:56640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56640)

- [`image\gpu\sg_query_image_desc`](../../docs/core_catalog/bindings/image.lm2#L57242)

  **Call shape [`sg_query_image_desc`](../../docs/core_catalog/bindings/image.lm2#L57242):**

  ```lm2
  image\gpu\sokol\sg_query_image_desc(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30259) · [LMX adapter: image.lm2:57237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57237)

  Source: [sokol_gfx.h:6363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6363) · [LMX adapter: image.lm2:57237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57237)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e4947bc504af194f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6363 (sokol: sg_query_image_desc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6363) · [LMX adapter: image.lm2:57237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57237)

- [`image\gpu\sg_query_image_height`](../../docs/core_catalog/bindings/image.lm2#L57193)

  **Call shape [`sg_query_image_height`](../../docs/core_catalog/bindings/image.lm2#L57193):**

  ```lm2
  image\gpu\sokol\sg_query_image_height(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30294) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

  Source: [sokol_gfx.h:6380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6380) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_564f665e6e2ecc4a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6380 (sokol: sg_query_image_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6380) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

- [`image\gpu\sg_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57251)

  **Call shape [`sg_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57251):**

  ```lm2
  image\gpu\sokol\sg_query_image_info(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30162) · [LMX adapter: image.lm2:57246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57246)

  Source: [sokol_gfx.h:6356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6356) · [LMX adapter: image.lm2:57246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57246)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_21c6f9d19c389527).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6356 (sokol: sg_query_image_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6356) · [LMX adapter: image.lm2:57246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57246)

- [`image\gpu\sg_query_image_num_mipmaps`](../../docs/core_catalog/bindings/image.lm2#L57198)

  **Call shape [`sg_query_image_num_mipmaps`](../../docs/core_catalog/bindings/image.lm2#L57198):**

  ```lm2
  image\gpu\sokol\sg_query_image_num_mipmaps(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30312) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

  Source: [sokol_gfx.h:6382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6382) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d1cebd2b262780ed).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6382 (sokol: sg_query_image_num_mipmaps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6382) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

- [`image\gpu\sg_query_image_num_slices`](../../docs/core_catalog/bindings/image.lm2#L57203)

  **Call shape [`sg_query_image_num_slices`](../../docs/core_catalog/bindings/image.lm2#L57203):**

  ```lm2
  image\gpu\sokol\sg_query_image_num_slices(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30303) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

  Source: [sokol_gfx.h:6381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6381) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_933752c1400a4b03).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6381 (sokol: sg_query_image_num_slices)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6381) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

- [`image\gpu\sg_query_image_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L57288)

  **Call shape [`sg_query_image_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L57288):**

  ```lm2
  image\gpu\sokol\sg_query_image_pixelformat(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30321) · [LMX adapter: image.lm2:57283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57283)

  Source: [sokol_gfx.h:6383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6383) · [LMX adapter: image.lm2:57283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57283)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_76696e2c84d4b194).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6383 (sokol: sg_query_image_pixelformat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6383) · [LMX adapter: image.lm2:57283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57283)

- [`image\gpu\sg_query_image_sample_count`](../../docs/core_catalog/bindings/image.lm2#L57208)

  **Call shape [`sg_query_image_sample_count`](../../docs/core_catalog/bindings/image.lm2#L57208):**

  ```lm2
  image\gpu\sokol\sg_query_image_sample_count(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30340) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

  Source: [sokol_gfx.h:6385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6385) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_786b8c8ae07c9c6c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6385 (sokol: sg_query_image_sample_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6385) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

- [`image\gpu\sg_query_image_state`](../../docs/core_catalog/bindings/image.lm2#L57297)

  **Call shape [`sg_query_image_state`](../../docs/core_catalog/bindings/image.lm2#L57297):**

  ```lm2
  image\gpu\sokol\sg_query_image_state(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:29300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29300) · [LMX adapter: image.lm2:57292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57292)

  Source: [sokol_gfx.h:6349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6349) · [LMX adapter: image.lm2:57292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57292)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_065896f5dcd47084).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6349 (sokol: sg_query_image_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6349) · [LMX adapter: image.lm2:57292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57292)

- [`image\gpu\sg_query_image_type`](../../docs/core_catalog/bindings/image.lm2#L57260)

  **Call shape [`sg_query_image_type`](../../docs/core_catalog/bindings/image.lm2#L57260):**

  ```lm2
  image\gpu\sokol\sg_query_image_type(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30276) · [LMX adapter: image.lm2:57255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57255)

  Source: [sokol_gfx.h:6378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6378) · [LMX adapter: image.lm2:57255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57255)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9d6bc21efdc59f13).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6378 (sokol: sg_query_image_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6378) · [LMX adapter: image.lm2:57255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57255)

- [`image\gpu\sg_query_image_usage`](../../docs/core_catalog/bindings/image.lm2#L57269)

  **Call shape [`sg_query_image_usage`](../../docs/core_catalog/bindings/image.lm2#L57269):**

  ```lm2
  image\gpu\sokol\sg_query_image_usage(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30330) · [LMX adapter: image.lm2:57264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57264)

  Source: [sokol_gfx.h:6384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6384) · [LMX adapter: image.lm2:57264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57264)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c0bed83970093b06).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6384 (sokol: sg_query_image_usage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6384) · [LMX adapter: image.lm2:57264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57264)

- [`image\gpu\sg_query_image_width`](../../docs/core_catalog/bindings/image.lm2#L57213)

  **Call shape [`sg_query_image_width`](../../docs/core_catalog/bindings/image.lm2#L57213):**

  ```lm2
  image\gpu\sokol\sg_query_image_width(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30285) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

  Source: [sokol_gfx.h:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6379) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_31409ce0de6bd272).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6379 (sokol: sg_query_image_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6379) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57188)

- [`image\gpu\sg_query_limits`](../../docs/core_catalog/bindings/image.lm2#L56084)

  **Call shape [`sg_query_limits`](../../docs/core_catalog/bindings/image.lm2#L56084):**

  ```lm2
  image\gpu\sokol\sg_query_limits()
  ```

  **Implementation in header:** [sokol_gfx.h:28837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28837) · [LMX adapter: image.lm2:56079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56079)

  Source: [sokol_gfx.h:6342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6342) · [LMX adapter: image.lm2:56079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56079)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9bc61ae1ed089dff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6342 (sokol: sg_query_limits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6342) · [LMX adapter: image.lm2:56079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56079)

- [`image\gpu\sg_query_pass_state`](../../docs/core_catalog/bindings/image.lm2#L56092)

  **Call shape [`sg_query_pass_state`](../../docs/core_catalog/bindings/image.lm2#L56092):**

  ```lm2
  image\gpu\sokol\sg_query_pass_state()
  ```

  **Implementation in header:** [sokol_gfx.h:28879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28879) · [LMX adapter: image.lm2:56087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56087)

  Source: [sokol_gfx.h:6346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6346) · [LMX adapter: image.lm2:56087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56087)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_061c11473983e06d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6346 (sokol: sg_query_pass_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6346) · [LMX adapter: image.lm2:56087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56087)

- [`image\gpu\sg_query_pipeline_defaults`](../../docs/core_catalog/bindings/image.lm2#L56674)

  **Call shape [`sg_query_pipeline_defaults`](../../docs/core_catalog/bindings/image.lm2#L56674):**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_defaults(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:30538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30538) · [LMX adapter: image.lm2:56669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56669)

  Source: [sokol_gfx.h:6373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6373) · [LMX adapter: image.lm2:56669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56669)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f2371f69f8d7835c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6373 (sokol: sg_query_pipeline_defaults)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6373) · [LMX adapter: image.lm2:56669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56669)

- [`image\gpu\sg_query_pipeline_desc`](../../docs/core_catalog/bindings/image.lm2#L57365)

  **Call shape [`sg_query_pipeline_desc`](../../docs/core_catalog/bindings/image.lm2#L57365):**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_desc(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:30449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30449) · [LMX adapter: image.lm2:57360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57360)

  Source: [sokol_gfx.h:6366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6366) · [LMX adapter: image.lm2:57360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57360)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d8f6a556e966b528).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6366 (sokol: sg_query_pipeline_desc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6366) · [LMX adapter: image.lm2:57360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57360)

- [`image\gpu\sg_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57374)

  **Call shape [`sg_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57374):**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_info(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:30205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30205) · [LMX adapter: image.lm2:57369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57369)

  Source: [sokol_gfx.h:6359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6359) · [LMX adapter: image.lm2:57369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57369)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_900be839f7954ef4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6359 (sokol: sg_query_pipeline_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6359) · [LMX adapter: image.lm2:57369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57369)

- [`image\gpu\sg_query_pipeline_state`](../../docs/core_catalog/bindings/image.lm2#L57383)

  **Call shape [`sg_query_pipeline_state`](../../docs/core_catalog/bindings/image.lm2#L57383):**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_state(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:29321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29321) · [LMX adapter: image.lm2:57378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57378)

  Source: [sokol_gfx.h:6352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6352) · [LMX adapter: image.lm2:57378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57378)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_eeb94ad81af68dff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6352 (sokol: sg_query_pipeline_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6352) · [LMX adapter: image.lm2:57378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57378)

- [`image\gpu\sg_query_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L57431)

  **Call shape [`sg_query_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L57431):**

  ```lm2
  image\gpu\sokol\sg_query_pixelformat(input_fmt)
  ```

  **Implementation in header:** [sokol_gfx.h:28842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28842) · [LMX adapter: image.lm2:57426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57426)

  Source: [sokol_gfx.h:6343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6343) · [LMX adapter: image.lm2:57426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57426) · [sokol_gfx.h:6343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6343) · [LMX adapter: image.lm2:57426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57426)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fcd263ed2a9fb8d1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6343 (sokol: sg_query_pixelformat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6343) · [LMX adapter: image.lm2:57426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57426)

- [`image\gpu\sg_query_row_pitch`](../../docs/core_catalog/bindings/image.lm2#L55406)

  **Call shape [`sg_query_row_pitch`](../../docs/core_catalog/bindings/image.lm2#L55406):**

  ```lm2
  image\gpu\sokol\sg_query_row_pitch(input_fmt input_width input_row_align_bytes)
  ```

  **Implementation in header:** [sokol_gfx.h:28863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28863) · [LMX adapter: image.lm2:55398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55398)

  Source: [sokol_gfx.h:6344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6344) · [LMX adapter: image.lm2:55398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55398) · [sokol_gfx.h:6344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6344) · [LMX adapter: image.lm2:55398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55398)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7c32289d09b49221).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6344 (sokol: sg_query_row_pitch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6344) · [LMX adapter: image.lm2:55398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55398)

- [`image\gpu\sg_query_sampler_defaults`](../../docs/core_catalog/bindings/image.lm2#L56703)

  **Call shape [`sg_query_sampler_defaults`](../../docs/core_catalog/bindings/image.lm2#L56703):**

  ```lm2
  image\gpu\sokol\sg_query_sampler_defaults(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:30528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30528) · [LMX adapter: image.lm2:56698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56698)

  Source: [sokol_gfx.h:6371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6371) · [LMX adapter: image.lm2:56698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56698)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c997d99414742128).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6371 (sokol: sg_query_sampler_defaults)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6371) · [LMX adapter: image.lm2:56698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56698)

- [`image\gpu\sg_query_sampler_desc`](../../docs/core_catalog/bindings/image.lm2#L57480)

  **Call shape [`sg_query_sampler_desc`](../../docs/core_catalog/bindings/image.lm2#L57480):**

  ```lm2
  image\gpu\sokol\sg_query_sampler_desc(input_smp)
  ```

  **Implementation in header:** [sokol_gfx.h:30381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30381) · [LMX adapter: image.lm2:57475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57475)

  Source: [sokol_gfx.h:6364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6364) · [LMX adapter: image.lm2:57475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57475)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2abd81d11c132762).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6364 (sokol: sg_query_sampler_desc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6364) · [LMX adapter: image.lm2:57475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57475)

- [`image\gpu\sg_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57489)

  **Call shape [`sg_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57489):**

  ```lm2
  image\gpu\sokol\sg_query_sampler_info(input_smp)
  ```

  **Implementation in header:** [sokol_gfx.h:30181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30181) · [LMX adapter: image.lm2:57484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57484)

  Source: [sokol_gfx.h:6357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6357) · [LMX adapter: image.lm2:57484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57484)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f2ef24c365f1d6a2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6357 (sokol: sg_query_sampler_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6357) · [LMX adapter: image.lm2:57484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57484)

- [`image\gpu\sg_query_sampler_state`](../../docs/core_catalog/bindings/image.lm2#L57471)

  **Call shape [`sg_query_sampler_state`](../../docs/core_catalog/bindings/image.lm2#L57471):**

  ```lm2
  image\gpu\sokol\sg_query_sampler_state(input_smp)
  ```

  **Implementation in header:** [sokol_gfx.h:29307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29307) · [LMX adapter: image.lm2:57466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57466)

  Source: [sokol_gfx.h:6350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6350) · [LMX adapter: image.lm2:57466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57466)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_80338e7d46326010).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6350 (sokol: sg_query_sampler_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6350) · [LMX adapter: image.lm2:57466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57466)

- [`image\gpu\sg_query_shader_defaults`](../../docs/core_catalog/bindings/image.lm2#L56722)

  **Call shape [`sg_query_shader_defaults`](../../docs/core_catalog/bindings/image.lm2#L56722):**

  ```lm2
  image\gpu\sokol\sg_query_shader_defaults(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:30533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30533) · [LMX adapter: image.lm2:56717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56717)

  Source: [sokol_gfx.h:6372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6372) · [LMX adapter: image.lm2:56717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56717)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_76f367949bbaf742).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6372 (sokol: sg_query_shader_defaults)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6372) · [LMX adapter: image.lm2:56717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56717)

- [`image\gpu\sg_query_shader_desc`](../../docs/core_catalog/bindings/image.lm2#L57571)

  **Call shape [`sg_query_shader_desc`](../../docs/core_catalog/bindings/image.lm2#L57571):**

  ```lm2
  image\gpu\sokol\sg_query_shader_desc(input_shd)
  ```

  **Implementation in header:** [sokol_gfx.h:30401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30401) · [LMX adapter: image.lm2:57566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57566)

  Source: [sokol_gfx.h:6365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6365) · [LMX adapter: image.lm2:57566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57566)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d0fff3c59ed04ae2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6365 (sokol: sg_query_shader_desc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6365) · [LMX adapter: image.lm2:57566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57566)

- [`image\gpu\sg_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57580)

  **Call shape [`sg_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57580):**

  ```lm2
  image\gpu\sokol\sg_query_shader_info(input_shd)
  ```

  **Implementation in header:** [sokol_gfx.h:30193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30193) · [LMX adapter: image.lm2:57575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57575)

  Source: [sokol_gfx.h:6358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6358) · [LMX adapter: image.lm2:57575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57575)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3a41ca370044b6e0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6358 (sokol: sg_query_shader_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6358) · [LMX adapter: image.lm2:57575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57575)

- [`image\gpu\sg_query_shader_state`](../../docs/core_catalog/bindings/image.lm2#L57562)

  **Call shape [`sg_query_shader_state`](../../docs/core_catalog/bindings/image.lm2#L57562):**

  ```lm2
  image\gpu\sokol\sg_query_shader_state(input_shd)
  ```

  **Implementation in header:** [sokol_gfx.h:29314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29314) · [LMX adapter: image.lm2:57557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57557)

  Source: [sokol_gfx.h:6351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6351) · [LMX adapter: image.lm2:57557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d7f5a8a008c9a185).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6351 (sokol: sg_query_shader_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6351) · [LMX adapter: image.lm2:57557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57557)

- [`image\gpu\sg_query_stats`](../../docs/core_catalog/bindings/image.lm2#L56124)

  **Call shape [`sg_query_stats`](../../docs/core_catalog/bindings/image.lm2#L56124):**

  ```lm2
  image\gpu\sokol\sg_query_stats()
  ```

  **Implementation in header:** [sokol_gfx.h:28890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28890) · [LMX adapter: image.lm2:56119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56119)

  Source: [sokol_gfx.h:6426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6426) · [LMX adapter: image.lm2:56119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56119)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_eb5a4dfea3f81055).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6426 (sokol: sg_query_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6426) · [LMX adapter: image.lm2:56119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56119)

- [`image\gpu\sg_query_surface_pitch`](../../docs/core_catalog/bindings/image.lm2#L55420)

  **Call shape [`sg_query_surface_pitch`](../../docs/core_catalog/bindings/image.lm2#L55420):**

  ```lm2
  image\gpu\sokol\sg_query_surface_pitch(input_fmt input_width input_height input_row_align_bytes)
  ```

  **Implementation in header:** [sokol_gfx.h:28871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28871) · [LMX adapter: image.lm2:55411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55411)

  Source: [sokol_gfx.h:6345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6345) · [LMX adapter: image.lm2:55411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55411) · [sokol_gfx.h:6345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6345) · [LMX adapter: image.lm2:55411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55411)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bcce3b9a755db941).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6345 (sokol: sg_query_surface_pitch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6345) · [LMX adapter: image.lm2:55411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55411)

- [`image\gpu\sg_query_view_buffer`](../../docs/core_catalog/bindings/image.lm2#L57623)

  **Call shape [`sg_query_view_buffer`](../../docs/core_catalog/bindings/image.lm2#L57623):**

  ```lm2
  image\gpu\sokol\sg_query_view_buffer(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:30371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30371) · [LMX adapter: image.lm2:57618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57618)

  Source: [sokol_gfx.h:6388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6388) · [LMX adapter: image.lm2:57618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57618)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2821b2e6acdc58e6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6388 (sokol: sg_query_view_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6388) · [LMX adapter: image.lm2:57618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57618)

- [`image\gpu\sg_query_view_defaults`](../../docs/core_catalog/bindings/image.lm2#L56751)

  **Call shape [`sg_query_view_defaults`](../../docs/core_catalog/bindings/image.lm2#L56751):**

  ```lm2
  image\gpu\sokol\sg_query_view_defaults(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:30543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30543) · [LMX adapter: image.lm2:56746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56746)

  Source: [sokol_gfx.h:6374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6374) · [LMX adapter: image.lm2:56746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56746)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8104266ae14e5ce7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6374 (sokol: sg_query_view_defaults)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6374) · [LMX adapter: image.lm2:56746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56746)

- [`image\gpu\sg_query_view_desc`](../../docs/core_catalog/bindings/image.lm2#L57670)

  **Call shape [`sg_query_view_desc`](../../docs/core_catalog/bindings/image.lm2#L57670):**

  ```lm2
  image\gpu\sokol\sg_query_view_desc(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:30474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30474) · [LMX adapter: image.lm2:57665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57665)

  Source: [sokol_gfx.h:6367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6367) · [LMX adapter: image.lm2:57665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57665)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_354565194343c7fb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6367 (sokol: sg_query_view_desc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6367) · [LMX adapter: image.lm2:57665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57665)

- [`image\gpu\sg_query_view_image`](../../docs/core_catalog/bindings/image.lm2#L57652)

  **Call shape [`sg_query_view_image`](../../docs/core_catalog/bindings/image.lm2#L57652):**

  ```lm2
  image\gpu\sokol\sg_query_view_image(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:30360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30360) · [LMX adapter: image.lm2:57647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57647)

  Source: [sokol_gfx.h:6387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6387) · [LMX adapter: image.lm2:57647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57647)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f4f3db78824f8e54).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6387 (sokol: sg_query_view_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6387) · [LMX adapter: image.lm2:57647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57647)

- [`image\gpu\sg_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57679)

  **Call shape [`sg_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57679):**

  ```lm2
  image\gpu\sokol\sg_query_view_info(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:30217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30217) · [LMX adapter: image.lm2:57674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57674)

  Source: [sokol_gfx.h:6360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6360) · [LMX adapter: image.lm2:57674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57674)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b2bb3e0e7a6c446c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6360 (sokol: sg_query_view_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6360) · [LMX adapter: image.lm2:57674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57674)

- [`image\gpu\sg_query_view_state`](../../docs/core_catalog/bindings/image.lm2#L57661)

  **Call shape [`sg_query_view_state`](../../docs/core_catalog/bindings/image.lm2#L57661):**

  ```lm2
  image\gpu\sokol\sg_query_view_state(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:29328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29328) · [LMX adapter: image.lm2:57656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57656)

  Source: [sokol_gfx.h:6353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6353) · [LMX adapter: image.lm2:57656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57656)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8b18b6daf69b9996).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6353 (sokol: sg_query_view_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6353) · [LMX adapter: image.lm2:57656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57656)

- [`image\gpu\sg_query_view_type`](../../docs/core_catalog/bindings/image.lm2#L57688)

  **Call shape [`sg_query_view_type`](../../docs/core_catalog/bindings/image.lm2#L57688):**

  ```lm2
  image\gpu\sokol\sg_query_view_type(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:30349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30349) · [LMX adapter: image.lm2:57683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57683)

  Source: [sokol_gfx.h:6386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6386) · [LMX adapter: image.lm2:57683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57683)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6a915d035def106d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6386 (sokol: sg_query_view_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6386) · [LMX adapter: image.lm2:57683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57683)

- [`image\gpu\sg_wgpu_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57130)

  WebGPU: get internal buffer resource objects

  **Call shape [`sg_wgpu_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57130):**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_buffer_info(input_buf)
  ```

  **Implementation in header:** [sokol_gfx.h:30850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30850) · [LMX adapter: image.lm2:57124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57124)

  Source: [sokol_gfx.h:6592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6592) · [LMX adapter: image.lm2:57124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57124) · [sokol_gfx.h:6593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6593) · [LMX adapter: image.lm2:57124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57124)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_18305fb882b7ad49).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6593 (sokol: sg_wgpu_query_buffer_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6593) · [LMX adapter: image.lm2:57124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57124)

- [`image\gpu\sg_wgpu_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57307)

  WebGPU: get internal image resource objects

  **Call shape [`sg_wgpu_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57307):**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_image_info(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:30864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30864) · [LMX adapter: image.lm2:57301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57301)

  Source: [sokol_gfx.h:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6594) · [LMX adapter: image.lm2:57301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57301) · [sokol_gfx.h:6595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6595) · [LMX adapter: image.lm2:57301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57301)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4b55d9ca865250f0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6595 (sokol: sg_wgpu_query_image_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6595) · [LMX adapter: image.lm2:57301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57301)

- [`image\gpu\sg_wgpu_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57393)

  WebGPU: get internal pipeline resource objects

  **Call shape [`sg_wgpu_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57393):**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_pipeline_info(input_pip)
  ```

  **Implementation in header:** [sokol_gfx.h:30908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30908) · [LMX adapter: image.lm2:57387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57387)

  Source: [sokol_gfx.h:6600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6600) · [LMX adapter: image.lm2:57387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57387) · [sokol_gfx.h:6601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6601) · [LMX adapter: image.lm2:57387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57387)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c0878d80c07b28f0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6601 (sokol: sg_wgpu_query_pipeline_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6601) · [LMX adapter: image.lm2:57387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57387)

- [`image\gpu\sg_wgpu_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57499)

  WebGPU: get internal sampler resource objects

  **Call shape [`sg_wgpu_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57499):**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_sampler_info(input_smp)
  ```

  **Implementation in header:** [sokol_gfx.h:30878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30878) · [LMX adapter: image.lm2:57493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57493)

  Source: [sokol_gfx.h:6596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6596) · [LMX adapter: image.lm2:57493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57493) · [sokol_gfx.h:6597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6597) · [LMX adapter: image.lm2:57493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57493)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3943318bf9880b17).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6597 (sokol: sg_wgpu_query_sampler_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6597) · [LMX adapter: image.lm2:57493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57493)

- [`image\gpu\sg_wgpu_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57590)

  WebGPU: get internal shader resource objects

  **Call shape [`sg_wgpu_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57590):**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_shader_info(input_shd)
  ```

  **Implementation in header:** [sokol_gfx.h:30892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30892) · [LMX adapter: image.lm2:57584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57584)

  Source: [sokol_gfx.h:6598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6598) · [LMX adapter: image.lm2:57584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57584) · [sokol_gfx.h:6599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6599) · [LMX adapter: image.lm2:57584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57584)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_40f5fd03c87f1157).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6599 (sokol: sg_wgpu_query_shader_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6599) · [LMX adapter: image.lm2:57584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57584)

- [`image\gpu\sg_wgpu_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57698)

  WebGPU: get internal view resource objects

  **Call shape [`sg_wgpu_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57698):**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_view_info(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:30923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30923) · [LMX adapter: image.lm2:57692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57692)

  Source: [sokol_gfx.h:6602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6602) · [LMX adapter: image.lm2:57692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57692) · [sokol_gfx.h:6603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6603) · [LMX adapter: image.lm2:57692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57692)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f0a3959dd25d13c2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6603 (sokol: sg_wgpu_query_view_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6603) · [LMX adapter: image.lm2:57692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57692)

<a id="family-queries-settings"></a>
### Query parameters and state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `object`, `target`, `queryType`, `pname` | Query/object and selected measurement kind or property. |
| `param`, `buffer`, `count` | Output value/array and array capacity. |
| `name`, `tagId`, `tagString` | Measurement tag ID/name and text description. |

- [`image\gpu\glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/image.lm2#L22769)

  **Call shape [`glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/image.lm2#L22769):**

  ```lm2
  image\gpu\sdl\glQueryObjectParameteruiAMD(input_target input_id input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5949) · [LMX adapter: image.lm2:22758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22758) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f0f3c00411d6d55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glQueryResourceNV`](../../docs/core_catalog/bindings/image.lm2#L20101)

  **Call shape [`glQueryResourceNV`](../../docs/core_catalog/bindings/image.lm2#L20101):**

  ```lm2
  image\gpu\sdl\glQueryResourceNV(input_queryType input_tagId input_count input_buffer)
  ```

  Source: [SDL_opengl_glext.h:11199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11199) · [LMX adapter: image.lm2:20090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20090) · [gl.xml:22150](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22150)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a6317bd97ea766e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L28189)

  **Call shape [`glQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L28189):**

  ```lm2
  image\gpu\sdl\glQueryResourceTagNV(input_tagId input_tagString)
  ```

  Source: [SDL_opengl_glext.h:11211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11211) · [LMX adapter: image.lm2:28182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28182) · [gl.xml:22157](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22157)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62959aeffa71e016).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTestObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22267)

  **Call shape [`glTestObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22267):**

  ```lm2
  image\gpu\sdl\glTestObjectAPPLE(input_object input_name)
  ```

  <a id="worked-capi_1d7faf29bd9b1386"></a>
  **LMX example · `glTestObjectAPPLE`**

  Collect the inputs of `glTestObjectAPPLE` in one method description.

  ```lm2
  ReadGlTestObjectAPPLE:
      object :image\gpu\sdl\GLenum
      name :image\gpu\sdl\GLuint
      return: image\gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image\gpu\sdl\glTestObjectAPPLE(object name)
  ```

  Calling `run` yields a `GLAPI_GLboolean_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:6161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6161) · [LMX adapter: image.lm2:22260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22260) · [gl.xml:23854](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23854)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d7faf29bd9b1386).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-queries-statistics"></a>
### Enabling statistics collection

**Arguments**

No arguments: these methods enable, disable or query frame-statistics collection in the current Sokol context.

- [`image\gpu\sg_disable_stats`](../../docs/core_catalog/bindings/image.lm2#L56277)

  **Call shape [`sg_disable_stats`](../../docs/core_catalog/bindings/image.lm2#L56277):**

  ```lm2
  image\gpu\sokol\sg_disable_stats()
  ```

  **Implementation in header:** [sokol_gfx.h:30134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30134) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

  Source: [sokol_gfx.h:6424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6424) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4ae8db1f0b6a6dd8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6424 (sokol: sg_disable_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6424) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

- [`image\gpu\sg_enable_stats`](../../docs/core_catalog/bindings/image.lm2#L56283)

  frame and total stats

  **Call shape [`sg_enable_stats`](../../docs/core_catalog/bindings/image.lm2#L56283):**

  ```lm2
  image\gpu\sokol\sg_enable_stats()
  ```

  **Implementation in header:** [sokol_gfx.h:30129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30129) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

  Source: [sokol_gfx.h:6422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6422) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186) · [sokol_gfx.h:6423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6423) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0f85543de587714e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6423 (sokol: sg_enable_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6423) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

- [`image\gpu\sg_stats_enabled`](../../docs/core_catalog/bindings/image.lm2#L55894)

  **Call shape [`sg_stats_enabled`](../../docs/core_catalog/bindings/image.lm2#L55894):**

  ```lm2
  image\gpu\sokol\sg_stats_enabled()
  ```

  <a id="worked-capi_51fd64087da44d49"></a>
  **LMX example · `sg_stats_enabled`**

  Record the answer from `sg_stats_enabled` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image\gpu\sokol\sg_stats_enabled()
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [sokol_gfx.h:30139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30139) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55830)

  Source: [sokol_gfx.h:6425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6425) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55830)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_51fd64087da44d49).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6425 (sokol: sg_stats_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6425) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55830)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
