# Coordinates and transformations

Coordinates and transformations — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56224) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2633) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-transforms"></a>
## Coordinates and transformations

Transforms change coordinate systems; the viewport defines the output region and the scissor rectangle limits writes. Keep the matrix, region dimensions and coordinate units consistent.

Values for an 800-by-600 viewport and an inner scissor rectangle. These structures hold parameters for the graphics method.

```lmx
Viewport:
    int: x 0
    int: y 0
    int: width 800
    int: height 600

Scissor:
    int: x 100
    int: y 50
    int: width 200
    int: height 150
```

<a id="family-transforms-viewport"></a>
### Viewport and scissor

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `width`, `height`, `w`, `h`, `left`, `bottom`, `v`, `viewport`, `scissor` | Viewport/scissor origin and dimensions, separately or in a structure/array, using render-target coordinates. |
| `first`, `count`, `index`, `gpu` | First viewport, consecutive region count, individual region index or GPU. |
| `render_pass`, `cb`, `origin_top_left` | Render pass/command buffer and whether the origin is top-left. |
| `xcoeff`, `ycoeff` | Per-axis viewport-correction coefficients. |

- [`image\gpu\SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L46543)

  Sets the current scissor state on a command buffer.

  **Call shape [`SDL_SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L46543):**

  ```lm2
  image\gpu\sdl\SetGPUScissor(input_render_pass input_scissor)
  ```

  <a id="worked-capi_351edea5ef675107"></a>
  **LMX example · `SDL_SetGPUScissor`**

  Call `SetGPUScissor` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\SetGPUScissor(render_pass scissor)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1966)

  Source: [SDL_gpu.h:3316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3316) · [LMX adapter: image.lm2:46536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46536) · [SDL_gpu.h:3324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3324) · [LMX adapter: image.lm2:46536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_351edea5ef675107).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_SetGPUScissor](https://wiki.libsdl.org/SDL3/SDL_SetGPUScissor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L46531)

  Sets the current viewport state on a command buffer.

  **Call shape [`SDL_SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L46531):**

  ```lm2
  image\gpu\sdl\SetGPUViewport(input_render_pass input_viewport)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1938)

  Source: [SDL_gpu.h:3304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3304) · [LMX adapter: image.lm2:46524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46524) · [SDL_gpu.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3312) · [LMX adapter: image.lm2:46524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46524)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_990fc23d2f0fa137).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_SetGPUViewport](https://wiki.libsdl.org/SDL3/SDL_SetGPUViewport) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L43488)

  **Call shape [`glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L43488):**

  ```lm2
  image\gpu\sdl\glMulticastScissorArrayvNVX(input_gpu input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:9816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9816) · [LMX adapter: image.lm2:43477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43477) · [gl.xml:19269](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be8af08240e28906).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L43472)

  **Call shape [`glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L43472):**

  ```lm2
  image\gpu\sdl\glMulticastViewportArrayvNVX(input_gpu input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:9814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9814) · [LMX adapter: image.lm2:43461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43461) · [gl.xml:19276](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f6cc2075399c7de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/image.lm2#L42823)

  **Call shape [`glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/image.lm2#L42823):**

  ```lm2
  image\gpu\sdl\glMulticastViewportPositionWScaleNVX(input_gpu input_index input_xcoeff input_ycoeff)
  ```

  Source: [SDL_opengl_glext.h:9815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9815) · [LMX adapter: image.lm2:42812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42812) · [gl.xml:19283](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_744ff04aff94a034).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissor`](../../docs/core_catalog/bindings/image.lm2#L28372)

  **Call shape [`glScissor`](../../docs/core_catalog/bindings/image.lm2#L28372):**

  ```lm2
  image\gpu\sdl\glScissor(input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-825) · [LMX adapter: image.lm2:28359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28359) · [glScissor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76b1bb012cfefc12).

  **Further reading:** [DevDocs: glScissor](https://devdocs.io/opengl~4/glscissor.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorArrayv`](../../docs/core_catalog/bindings/image.lm2#L41592)

  **Call shape [`glScissorArrayv`](../../docs/core_catalog/bindings/image.lm2#L41592):**

  ```lm2
  image\gpu\sdl\glScissorArrayv(input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2311) · [LMX adapter: image.lm2:41582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41582) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59ad89ba04c3e047).

  **Further reading:** [DevDocs: glScissorArrayv](https://devdocs.io/opengl~4/glscissorarray.xhtml#glScissorArrayv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L41613)

  **Call shape [`glScissorArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L41613):**

  ```lm2
  image\gpu\sdl\glScissorArrayvNV(input_first input_count input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3739) · [LMX adapter: image.lm2:41603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41603) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09c69453404b3d1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L41621)

  **Call shape [`glScissorArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L41621):**

  ```lm2
  image\gpu\sdl\glScissorArrayvOES(input_first input_count input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-779) · [LMX adapter: image.lm2:41603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41603) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d857a4fbd25c24fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L41599)

  **Call shape [`glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L41599):**

  ```lm2
  image\gpu\sdl\glScissorExclusiveArrayvNV(input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:11349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11349) · [LMX adapter: image.lm2:41582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41582) · [gl.xml:23035](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23035)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_74e10a321ac06215).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorExclusiveNV`](../../docs/core_catalog/bindings/image.lm2#L28355)

  **Call shape [`glScissorExclusiveNV`](../../docs/core_catalog/bindings/image.lm2#L28355):**

  ```lm2
  image\gpu\sdl\glScissorExclusiveNV(input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:11348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11348) · [LMX adapter: image.lm2:28344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28344) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4ae57719af57dbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexed`](../../docs/core_catalog/bindings/image.lm2#L38670)

  **Call shape [`glScissorIndexed`](../../docs/core_catalog/bindings/image.lm2#L38670):**

  ```lm2
  image\gpu\sdl\glScissorIndexed(input_index input_left input_bottom input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2312) · [LMX adapter: image.lm2:38657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38657) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09f0ae7c91b1d2b2).

  **Further reading:** [DevDocs: glScissorIndexed](https://devdocs.io/opengl~4/glscissorindexed.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L38687)

  **Call shape [`glScissorIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L38687):**

  ```lm2
  image\gpu\sdl\glScissorIndexedNV(input_index input_left input_bottom input_width input_height)
  ```

  Source: [SDL_opengles2_gl2ext.h:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3740) · [LMX adapter: image.lm2:38674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38674) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a56ddfaf95a65b0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexedOES`](../../docs/core_catalog/bindings/image.lm2#L38696)

  **Call shape [`glScissorIndexedOES`](../../docs/core_catalog/bindings/image.lm2#L38696):**

  ```lm2
  image\gpu\sdl\glScissorIndexedOES(input_index input_left input_bottom input_width input_height)
  ```

  Source: [SDL_opengles2_gl2ext.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-780) · [LMX adapter: image.lm2:38674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38674) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71aefafcdde57300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexedv`](../../docs/core_catalog/bindings/image.lm2#L44597)

  **Call shape [`glScissorIndexedv`](../../docs/core_catalog/bindings/image.lm2#L44597):**

  ```lm2
  image\gpu\sdl\glScissorIndexedv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2313) · [LMX adapter: image.lm2:44589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44589) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efef9609c2e2c68d).

  **Further reading:** [DevDocs: glScissorIndexedv](https://devdocs.io/opengl~4/glscissorindexed.xhtml#glScissorIndexedv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexedvNV`](../../docs/core_catalog/bindings/image.lm2#L44693)

  **Call shape [`glScissorIndexedvNV`](../../docs/core_catalog/bindings/image.lm2#L44693):**

  ```lm2
  image\gpu\sdl\glScissorIndexedvNV(input_index input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:3741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3741) · [LMX adapter: image.lm2:44685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44685) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7e46c86e270cc1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexedvOES`](../../docs/core_catalog/bindings/image.lm2#L44700)

  **Call shape [`glScissorIndexedvOES`](../../docs/core_catalog/bindings/image.lm2#L44700):**

  ```lm2
  image\gpu\sdl\glScissorIndexedvOES(input_index input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-781) · [LMX adapter: image.lm2:44685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44685) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8aad921febdd29a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewport`](../../docs/core_catalog/bindings/image.lm2#L28382)

  **Call shape [`glViewport`](../../docs/core_catalog/bindings/image.lm2#L28382):**

  ```lm2
  image\gpu\sdl\glViewport(input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-915) · [LMX adapter: image.lm2:28359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28359) · [glViewport.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewport.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea06f3e35a61e3f5).

  **Further reading:** [DevDocs: glViewport](https://devdocs.io/opengl~4/glviewport.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportArrayv`](../../docs/core_catalog/bindings/image.lm2#L41461)

  **Call shape [`glViewportArrayv`](../../docs/core_catalog/bindings/image.lm2#L41461):**

  ```lm2
  image\gpu\sdl\glViewportArrayv(input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2308) · [LMX adapter: image.lm2:41452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41452) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32f4ea19a7d44d17).

  **Further reading:** [DevDocs: glViewportArrayv](https://devdocs.io/opengl~4/glviewportarray.xhtml#glViewportArrayv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L41488)

  **Call shape [`glViewportArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L41488):**

  ```lm2
  image\gpu\sdl\glViewportArrayvNV(input_first input_count input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3736) · [LMX adapter: image.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41465) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54646a04d2e1c014).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L41495)

  **Call shape [`glViewportArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L41495):**

  ```lm2
  image\gpu\sdl\glViewportArrayvOES(input_first input_count input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-776) · [LMX adapter: image.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41465) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85747f09a58eb85a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedf`](../../docs/core_catalog/bindings/image.lm2#L36804)

  **Call shape [`glViewportIndexedf`](../../docs/core_catalog/bindings/image.lm2#L36804):**

  ```lm2
  image\gpu\sdl\glViewportIndexedf(input_index input_x input_y input_w input_h)
  ```

  Source: [SDL_opengl_glext.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2309) · [LMX adapter: image.lm2:36787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36787) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_306402e52fc437c1).

  **Further reading:** [DevDocs: glViewportIndexedf](https://devdocs.io/opengl~4/glviewportindexed.xhtml#glViewportIndexedf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L36825)

  **Call shape [`glViewportIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L36825):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfNV(input_index input_x input_y input_w input_h)
  ```

  Source: [SDL_opengles2_gl2ext.h:3737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3737) · [LMX adapter: image.lm2:36808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36808) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c478ee3a85295a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L36838)

  **Call shape [`glViewportIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L36838):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfOES(input_index input_x input_y input_w input_h)
  ```

  Source: [SDL_opengles2_gl2ext.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-777) · [LMX adapter: image.lm2:36808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36808) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db7ac86be835a5f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedfv`](../../docs/core_catalog/bindings/image.lm2#L44524)

  **Call shape [`glViewportIndexedfv`](../../docs/core_catalog/bindings/image.lm2#L44524):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:2310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2310) · [LMX adapter: image.lm2:44432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44432) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86dcef32980d62e3).

  **Further reading:** [DevDocs: glViewportIndexedfv](https://devdocs.io/opengl~4/glviewportindexed.xhtml#glViewportIndexedfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedfvNV`](../../docs/core_catalog/bindings/image.lm2#L44536)

  **Call shape [`glViewportIndexedfvNV`](../../docs/core_catalog/bindings/image.lm2#L44536):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfvNV(input_index input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:3738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3738) · [LMX adapter: image.lm2:44528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44528) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73c3083a2e9ae903).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedfvOES`](../../docs/core_catalog/bindings/image.lm2#L44543)

  **Call shape [`glViewportIndexedfvOES`](../../docs/core_catalog/bindings/image.lm2#L44543):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfvOES(input_index input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-778) · [LMX adapter: image.lm2:44528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44528) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0da1d044b089a2d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/image.lm2#L36722)

  **Call shape [`glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/image.lm2#L36722):**

  ```lm2
  image\gpu\sdl\glViewportPositionWScaleNV(input_index input_xcoeff input_ycoeff)
  ```

  Source: [SDL_opengl_glext.h:9993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9993) · [LMX adapter: image.lm2:36713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36713) · [gl.xml:29221](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbb46f0171d8c85e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L57587)

  record apply-viewport command (integer variant)

  **Call shape [`scb_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L57587):**

  ```lm2
  image\gpu\sokol\scb_apply_viewport(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1321) · [LMX adapter: image.lm2:57561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57561)

  Source: [sokol_cmdbuf.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-417) · [LMX adapter: image.lm2:57561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57561) · [sokol_cmdbuf.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-418) · [LMX adapter: image.lm2:57561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57561)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5d0e3812176532b4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L57505)

  record apply-viewport command (float variant)

  **Call shape [`scb_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L57505):**

  ```lm2
  image\gpu\sokol\scb_apply_viewportf(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1331) · [LMX adapter: image.lm2:57479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57479)

  Source: [sokol_cmdbuf.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-419) · [LMX adapter: image.lm2:57479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57479) · [sokol_cmdbuf.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-420) · [LMX adapter: image.lm2:57479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57479)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8f6b065fa88c7568).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L57340)

  **Call shape [`sg_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L57340):**

  ```lm2
  image\gpu\sokol\sg_apply_viewport(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gfx.h:29566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29566) · [LMX adapter: image.lm2:57319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57319)

  Source: [sokol_gfx.h:6312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6312) · [LMX adapter: image.lm2:57319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57319)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fbde6b549d6a895c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6312 (sokol: sg_apply_viewport)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6312) · [LMX adapter: image.lm2:57319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57319)

- [`image\gpu\sg_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L57111)

  **Call shape [`sg_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L57111):**

  ```lm2
  image\gpu\sokol\sg_apply_viewportf(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gfx.h:29581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29581) · [LMX adapter: image.lm2:57090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57090)

  Source: [sokol_gfx.h:6313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6313) · [LMX adapter: image.lm2:57090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57090)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b8ac36f1eb9b01b3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6313 (sokol: sg_apply_viewportf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6313) · [LMX adapter: image.lm2:57090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57090)

- [`image\gpu\sgl_viewport`](../../docs/core_catalog/bindings/image.lm2#L57315)

  **Call shape [`sgl_viewport`](../../docs/core_catalog/bindings/image.lm2#L57315):**

  ```lm2
  image\gpu\sokol\sgl_viewport(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gl.h:3901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3901) · [LMX adapter: image.lm2:57294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57294)

  Source: [sokol_gl.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-863) · [LMX adapter: image.lm2:57294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57294)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6d7c8c06e2cf9134).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:863 (sokol: sgl_viewport)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-863) · [LMX adapter: image.lm2:57294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57294)

- [`image\gpu\sgl_viewportf`](../../docs/core_catalog/bindings/image.lm2#L57086)

  **Call shape [`sgl_viewportf`](../../docs/core_catalog/bindings/image.lm2#L57086):**

  ```lm2
  image\gpu\sokol\sgl_viewportf(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gl.h:3920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3920) · [LMX adapter: image.lm2:57065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57065)

  Source: [sokol_gl.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-864) · [LMX adapter: image.lm2:57065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57065)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ca2b1b2fbbae3085).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:864 (sokol: sgl_viewportf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-864) · [LMX adapter: image.lm2:57065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57065)

<a id="family-transforms-matrix"></a>
### Matrices and transform stack

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `m`, `matrix`, `transform` | Transform matrix; Load replaces the current matrix, while Mult multiplies it by the supplied matrix. |
| `mode`, `matrixMode`, `target`, `index`, `indices`, `size`, `address` | Matrix-stack/palette selection, index or index array, and matrix address for a query. |
| `x`, `y`, `z`, `angle` | Per-axis translation/scale, or rotation axis and angle. glRotate uses degrees. |
| `left`, `right`, `bottom`, `top`, `zNear`, `zFar` | Projection-volume bounds. |
| `pname`, `params`, `mantissa`, `exponent` | Selected matrix/property and outputs; fixed-point matrix queries return mantissas and exponents separately. |

- [`image\gpu\glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/image.lm2#L7185)

  **Call shape [`glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/image.lm2#L7185):**

  ```lm2
  image\gpu\sdl\glCurrentPaletteMatrixARB(input_index)
  ```

  Source: [SDL_opengl_glext.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3980) · [LMX adapter: image.lm2:7180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7180) · [gl.xml:10564](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10564)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4aaacbd352152e81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/image.lm2#L24096)

  **Call shape [`glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/image.lm2#L24096):**

  ```lm2
  image\gpu\sdl\glGetTrackMatrixivNV(input_target input_address input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12091) · [LMX adapter: image.lm2:24085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24085) · [gl.xml:15737](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15737)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cada34454d83f9f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadIdentity`](../../docs/core_catalog/bindings/image.lm2#L48401)

  **Call shape [`glLoadIdentity`](../../docs/core_catalog/bindings/image.lm2#L48401):**

  ```lm2
  image\gpu\sdl\glLoadIdentity()
  ```

  Source: [SDL_opengl.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-922) · [LMX adapter: image.lm2:48371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf2c5410693e72f6).

  **Further reading:** [DevDocs: glLoadIdentity](https://devdocs.io/opengl~2.1/glloadidentity.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadMatrixd`](../../docs/core_catalog/bindings/image.lm2#L49120)

  **Call shape [`glLoadMatrixd`](../../docs/core_catalog/bindings/image.lm2#L49120):**

  ```lm2
  image\gpu\sdl\glLoadMatrixd(input_m)
  ```

  Source: [SDL_opengl.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-924) · [LMX adapter: image.lm2:49114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49114) · [glLoadMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92791e268cf7d482).

  **Further reading:** [DevDocs: glLoadMatrixd](https://devdocs.io/opengl~2.1/glloadmatrix.xml#glLoadMatrixd) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadMatrixf`](../../docs/core_catalog/bindings/image.lm2#L49510)

  **Call shape [`glLoadMatrixf`](../../docs/core_catalog/bindings/image.lm2#L49510):**

  ```lm2
  image\gpu\sdl\glLoadMatrixf(input_m)
  ```

  Source: [SDL_opengl.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-925) · [LMX adapter: image.lm2:49504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49504) · [glLoadMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a67a5ce60d961614).

  **Further reading:** [DevDocs: glLoadMatrixf](https://devdocs.io/opengl~2.1/glloadmatrix.xml#glLoadMatrixf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L49409)

  **Call shape [`glLoadMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L49409):**

  ```lm2
  image\gpu\sdl\glLoadMatrixxOES(input_m)
  ```

  Source: [SDL_opengl_glext.h:5543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5543) · [LMX adapter: image.lm2:49404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49404) · [gl.xml:17363](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df71ba893e9b1959).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10618)

  **Call shape [`glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10618):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixd(input_m)
  ```

  Source: [SDL_opengl.h:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2792) · [LMX adapter: image.lm2:10612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10612) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_990ff1934328b521).

  **Further reading:** [DevDocs: glLoadTransposeMatrixd](https://devdocs.io/opengl~2.1/glloadtransposematrix.xml#glLoadTransposeMatrixd) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L49104)

  **Call shape [`glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L49104):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixdARB(input_m)
  ```

  Source: [SDL_opengl_glext.h:4899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4899) · [LMX adapter: image.lm2:49098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49098) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67fab33c3c73495e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10635)

  **Call shape [`glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10635):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixf(input_m)
  ```

  Source: [SDL_opengl.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2794) · [LMX adapter: image.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10629) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_020df8f2f183ce73).

  **Further reading:** [DevDocs: glLoadTransposeMatrixf](https://devdocs.io/opengl~2.1/glloadtransposematrix.xml#glLoadTransposeMatrixf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L49494)

  **Call shape [`glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L49494):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixfARB(input_m)
  ```

  Source: [SDL_opengl_glext.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4898) · [LMX adapter: image.lm2:49488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49488) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_685fa3510c08c6d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L49414)

  **Call shape [`glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L49414):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixxOES(input_m)
  ```

  Source: [SDL_opengl_glext.h:5584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5584) · [LMX adapter: image.lm2:49404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49404) · [gl.xml:17401](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_322066f797d704d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixFrustumEXT`](../../docs/core_catalog/bindings/image.lm2#L13234)

  **Call shape [`glMatrixFrustumEXT`](../../docs/core_catalog/bindings/image.lm2#L13234):**

  ```lm2
  image\gpu\sdl\glMatrixFrustumEXT(input_mode input_left input_right input_bottom input_top input_zNear input_zFar)
  ```

  Source: [SDL_opengl_glext.h:7366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7366) · [LMX adapter: image.lm2:13217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13217) · [gl.xml:17778](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a93d994a2172bab8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixIndexubvARB`](../../docs/core_catalog/bindings/image.lm2#L29727)

  **Call shape [`glMatrixIndexubvARB`](../../docs/core_catalog/bindings/image.lm2#L29727):**

  ```lm2
  image\gpu\sdl\glMatrixIndexubvARB(input_size input_indices)
  ```

  Source: [SDL_opengl_glext.h:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3981) · [LMX adapter: image.lm2:29720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29720) · [gl.xml:17802](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17802)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01526a460b616017).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixIndexuivARB`](../../docs/core_catalog/bindings/image.lm2#L29750)

  **Call shape [`glMatrixIndexuivARB`](../../docs/core_catalog/bindings/image.lm2#L29750):**

  ```lm2
  image\gpu\sdl\glMatrixIndexuivARB(input_size input_indices)
  ```

  Source: [SDL_opengl_glext.h:3983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3983) · [LMX adapter: image.lm2:29743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29743) · [gl.xml:17808](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17808)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_932059093bb0b027).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixIndexusvARB`](../../docs/core_catalog/bindings/image.lm2#L29773)

  **Call shape [`glMatrixIndexusvARB`](../../docs/core_catalog/bindings/image.lm2#L29773):**

  ```lm2
  image\gpu\sdl\glMatrixIndexusvARB(input_size input_indices)
  ```

  Source: [SDL_opengl_glext.h:3982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3982) · [LMX adapter: image.lm2:29766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29766) · [gl.xml:17814](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17814)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50fa55e57783c998).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L26502)

  **Call shape [`glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L26502):**

  ```lm2
  image\gpu\sdl\glMatrixLoad3x2fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11088) · [LMX adapter: image.lm2:26495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26495) · [gl.xml:17820](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17820)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78b6f6f7978eac17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L26508)

  **Call shape [`glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L26508):**

  ```lm2
  image\gpu\sdl\glMatrixLoad3x3fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11089) · [LMX adapter: image.lm2:26495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26495) · [gl.xml:17825](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17825)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6f7c2a39167ff95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/image.lm2#L4893)

  **Call shape [`glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/image.lm2#L4893):**

  ```lm2
  image\gpu\sdl\glMatrixLoadIdentityEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:7359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7359) · [LMX adapter: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4872) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_669d30ebefd91f79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L26514)

  **Call shape [`glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L26514):**

  ```lm2
  image\gpu\sdl\glMatrixLoadTranspose3x3fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11090) · [LMX adapter: image.lm2:26495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26495) · [gl.xml:17834](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17834)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd701296980d4978).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L26278)

  **Call shape [`glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L26278):**

  ```lm2
  image\gpu\sdl\glMatrixLoadTransposedEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7454) · [LMX adapter: image.lm2:26271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26271) · [gl.xml:17839](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17839)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e1ec3fb2f8385c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L26543)

  **Call shape [`glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L26543):**

  ```lm2
  image\gpu\sdl\glMatrixLoadTransposefEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7453) · [LMX adapter: image.lm2:26536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26536) · [gl.xml:17844](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17844)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2f22b038094880b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoaddEXT`](../../docs/core_catalog/bindings/image.lm2#L26284)

  **Call shape [`glMatrixLoaddEXT`](../../docs/core_catalog/bindings/image.lm2#L26284):**

  ```lm2
  image\gpu\sdl\glMatrixLoaddEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7356) · [LMX adapter: image.lm2:26271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26271) · [gl.xml:17849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17849)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09757bcd16b48d84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoadfEXT`](../../docs/core_catalog/bindings/image.lm2#L26549)

  **Call shape [`glMatrixLoadfEXT`](../../docs/core_catalog/bindings/image.lm2#L26549):**

  ```lm2
  image\gpu\sdl\glMatrixLoadfEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7355) · [LMX adapter: image.lm2:26536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26536) · [gl.xml:17854](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17854)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_157d9d7af896c94a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMode`](../../docs/core_catalog/bindings/image.lm2#L4975)

  Transformation

  **Call shape [`glMatrixMode`](../../docs/core_catalog/bindings/image.lm2#L4975):**

  ```lm2
  image\gpu\sdl\glMatrixMode(input_mode)
  ```

  <a id="worked-capi_507b59813c4fb107"></a>
  **LMX example · `glMatrixMode`**

  Call `glMatrixMode` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glMatrixMode(mode)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-901) · [LMX adapter: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4932) · [SDL_opengl.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-905) · [LMX adapter: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_507b59813c4fb107).

  **Further reading:** [DevDocs: glMatrixMode](https://devdocs.io/opengl~2.1/glmatrixmode.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L26520)

  **Call shape [`glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L26520):**

  ```lm2
  image\gpu\sdl\glMatrixMult3x2fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11091) · [LMX adapter: image.lm2:26495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26495) · [gl.xml:17864](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17864)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b86b99784b4e7f27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L26526)

  **Call shape [`glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L26526):**

  ```lm2
  image\gpu\sdl\glMatrixMult3x3fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11092) · [LMX adapter: image.lm2:26495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26495) · [gl.xml:17869](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17869)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b30e3b9b759da3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L26532)

  **Call shape [`glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L26532):**

  ```lm2
  image\gpu\sdl\glMatrixMultTranspose3x3fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11093) · [LMX adapter: image.lm2:26495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26495) · [gl.xml:17874](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f934e64ea2295729).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L26290)

  **Call shape [`glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L26290):**

  ```lm2
  image\gpu\sdl\glMatrixMultTransposedEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7456) · [LMX adapter: image.lm2:26271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26271) · [gl.xml:17879](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17879)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1743660f19348c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L26555)

  **Call shape [`glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L26555):**

  ```lm2
  image\gpu\sdl\glMatrixMultTransposefEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7455) · [LMX adapter: image.lm2:26536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26536) · [gl.xml:17884](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17884)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1af185071ad5ac20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMultdEXT`](../../docs/core_catalog/bindings/image.lm2#L26296)

  **Call shape [`glMatrixMultdEXT`](../../docs/core_catalog/bindings/image.lm2#L26296):**

  ```lm2
  image\gpu\sdl\glMatrixMultdEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7358) · [LMX adapter: image.lm2:26271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26271) · [gl.xml:17889](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17889)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_173af8ad726e9e85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMultfEXT`](../../docs/core_catalog/bindings/image.lm2#L26561)

  **Call shape [`glMatrixMultfEXT`](../../docs/core_catalog/bindings/image.lm2#L26561):**

  ```lm2
  image\gpu\sdl\glMatrixMultfEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7357) · [LMX adapter: image.lm2:26536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26536) · [gl.xml:17894](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17894)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5049ff2d685e65cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixOrthoEXT`](../../docs/core_catalog/bindings/image.lm2#L13245)

  **Call shape [`glMatrixOrthoEXT`](../../docs/core_catalog/bindings/image.lm2#L13245):**

  ```lm2
  image\gpu\sdl\glMatrixOrthoEXT(input_mode input_left input_right input_bottom input_top input_zNear input_zFar)
  ```

  Source: [SDL_opengl_glext.h:7367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7367) · [LMX adapter: image.lm2:13217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13217) · [gl.xml:17899](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17899)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7586cd2476c0ba02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixPopEXT`](../../docs/core_catalog/bindings/image.lm2#L4898)

  **Call shape [`glMatrixPopEXT`](../../docs/core_catalog/bindings/image.lm2#L4898):**

  ```lm2
  image\gpu\sdl\glMatrixPopEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:7368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7368) · [LMX adapter: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4872) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_654c1277979658b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixPushEXT`](../../docs/core_catalog/bindings/image.lm2#L4903)

  **Call shape [`glMatrixPushEXT`](../../docs/core_catalog/bindings/image.lm2#L4903):**

  ```lm2
  image\gpu\sdl\glMatrixPushEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:7369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7369) · [LMX adapter: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4872) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef3b38e471f53ed4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixRotatedEXT`](../../docs/core_catalog/bindings/image.lm2#L13157)

  **Call shape [`glMatrixRotatedEXT`](../../docs/core_catalog/bindings/image.lm2#L13157):**

  ```lm2
  image\gpu\sdl\glMatrixRotatedEXT(input_mode input_angle input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7361) · [LMX adapter: image.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13144) · [gl.xml:17917](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17917)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_450a6c12ccdac47f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixRotatefEXT`](../../docs/core_catalog/bindings/image.lm2#L18884)

  **Call shape [`glMatrixRotatefEXT`](../../docs/core_catalog/bindings/image.lm2#L18884):**

  ```lm2
  image\gpu\sdl\glMatrixRotatefEXT(input_mode input_angle input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7360) · [LMX adapter: image.lm2:18871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18871) · [gl.xml:17925](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17925)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa144613950d2b74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixScaledEXT`](../../docs/core_catalog/bindings/image.lm2#L13068)

  **Call shape [`glMatrixScaledEXT`](../../docs/core_catalog/bindings/image.lm2#L13068):**

  ```lm2
  image\gpu\sdl\glMatrixScaledEXT(input_mode input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7363) · [LMX adapter: image.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13057) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c905a455e4054eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixScalefEXT`](../../docs/core_catalog/bindings/image.lm2#L18795)

  **Call shape [`glMatrixScalefEXT`](../../docs/core_catalog/bindings/image.lm2#L18795):**

  ```lm2
  image\gpu\sdl\glMatrixScalefEXT(input_mode input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7362) · [LMX adapter: image.lm2:18784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18784) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2b40cd1ad74f76b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/image.lm2#L13076)

  **Call shape [`glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/image.lm2#L13076):**

  ```lm2
  image\gpu\sdl\glMatrixTranslatedEXT(input_mode input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7365) · [LMX adapter: image.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13057) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40518710624739d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/image.lm2#L18803)

  **Call shape [`glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/image.lm2#L18803):**

  ```lm2
  image\gpu\sdl\glMatrixTranslatefEXT(input_mode input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7364) · [LMX adapter: image.lm2:18784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18784) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7099ebf98e674113).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultMatrixd`](../../docs/core_catalog/bindings/image.lm2#L49126)

  **Call shape [`glMultMatrixd`](../../docs/core_catalog/bindings/image.lm2#L49126):**

  ```lm2
  image\gpu\sdl\glMultMatrixd(input_m)
  ```

  Source: [SDL_opengl.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-927) · [LMX adapter: image.lm2:49114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49114) · [glMultMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab110b82618623d8).

  **Further reading:** [DevDocs: glMultMatrixd](https://devdocs.io/opengl~2.1/glmultmatrix.xml#glMultMatrixd) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultMatrixf`](../../docs/core_catalog/bindings/image.lm2#L49516)

  **Call shape [`glMultMatrixf`](../../docs/core_catalog/bindings/image.lm2#L49516):**

  ```lm2
  image\gpu\sdl\glMultMatrixf(input_m)
  ```

  Source: [SDL_opengl.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-928) · [LMX adapter: image.lm2:49504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49504) · [glMultMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b220b16a5021bee4).

  **Further reading:** [DevDocs: glMultMatrixf](https://devdocs.io/opengl~2.1/glmultmatrix.xml#glMultMatrixf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L49419)

  **Call shape [`glMultMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L49419):**

  ```lm2
  image\gpu\sdl\glMultMatrixxOES(input_m)
  ```

  Source: [SDL_opengl_glext.h:5546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5546) · [LMX adapter: image.lm2:49404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49404) · [gl.xml:18036](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18036)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51bf0aecbb7b77fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10624)

  **Call shape [`glMultTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10624):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixd(input_m)
  ```

  Source: [SDL_opengl.h:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2796) · [LMX adapter: image.lm2:10612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10612) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c59bf0e175e4e42).

  **Further reading:** [DevDocs: glMultTransposeMatrixd](https://devdocs.io/opengl~2.1/glmulttransposematrix.xml#glMultTransposeMatrixd) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L49110)

  **Call shape [`glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L49110):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixdARB(input_m)
  ```

  Source: [SDL_opengl_glext.h:4901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4901) · [LMX adapter: image.lm2:49098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49098) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40bc02e251781a05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10641)

  **Call shape [`glMultTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10641):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixf(input_m)
  ```

  Source: [SDL_opengl.h:2798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2798) · [LMX adapter: image.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10629) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21797f4b6f035bc8).

  **Further reading:** [DevDocs: glMultTransposeMatrixf](https://devdocs.io/opengl~2.1/glmulttransposematrix.xml#glMultTransposeMatrixf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L49500)

  **Call shape [`glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L49500):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixfARB(input_m)
  ```

  Source: [SDL_opengl_glext.h:4900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4900) · [LMX adapter: image.lm2:49488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49488) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dcca8edbc01055a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L49424)

  **Call shape [`glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L49424):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixxOES(input_m)
  ```

  Source: [SDL_opengl_glext.h:5589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5589) · [LMX adapter: image.lm2:49404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49404) · [gl.xml:18058](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18058)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbf5c53d0e13982a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopMatrix`](../../docs/core_catalog/bindings/image.lm2#L48417)

  **Call shape [`glPopMatrix`](../../docs/core_catalog/bindings/image.lm2#L48417):**

  ```lm2
  image\gpu\sdl\glPopMatrix()
  ```

  Source: [SDL_opengl.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-920) · [LMX adapter: image.lm2:48371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2adb746e2a86885).

  **Further reading:** [DevDocs: glPopMatrix](https://devdocs.io/opengl~2.1/glpushmatrix.xml#glPopMatrix) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushMatrix`](../../docs/core_catalog/bindings/image.lm2#L48427)

  **Call shape [`glPushMatrix`](../../docs/core_catalog/bindings/image.lm2#L48427):**

  ```lm2
  image\gpu\sdl\glPushMatrix()
  ```

  Source: [SDL_opengl.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-918) · [LMX adapter: image.lm2:48371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c56b506bf5f4d16e).

  **Further reading:** [DevDocs: glPushMatrix](https://devdocs.io/opengl~2.1/glpushmatrix.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTrackMatrixNV`](../../docs/core_catalog/bindings/image.lm2#L23959)

  **Call shape [`glTrackMatrixNV`](../../docs/core_catalog/bindings/image.lm2#L23959):**

  ```lm2
  image\gpu\sdl\glTrackMatrixNV(input_target input_address input_matrix input_transform)
  ```

  Source: [SDL_opengl_glext.h:12105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12105) · [LMX adapter: image.lm2:23948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23948) · [gl.xml:25680](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25680)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f40730b0ef504cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sgl_load_identity`](../../docs/core_catalog/bindings/image.lm2#L58743)

  **Call shape [`sgl_load_identity`](../../docs/core_catalog/bindings/image.lm2#L58743):**

  ```lm2
  image\gpu\sokol\sgl_load_identity()
  ```

  **Implementation in header:** [sokol_gl.h:4352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4352) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gl.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-882) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e6ea5810975c532d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:882 (sokol: sgl_load_identity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-882) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sgl_load_matrix`](../../docs/core_catalog/bindings/image.lm2#L56345)

  **Call shape [`sgl_load_matrix`](../../docs/core_catalog/bindings/image.lm2#L56345):**

  ```lm2
  image\gpu\sokol\sgl_load_matrix(input_m)
  ```

  **Implementation in header:** [sokol_gl.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4362) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

  Source: [sokol_gl.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-883) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_114204db07b44085).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:883 (sokol: sgl_load_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-883) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

- [`image\gpu\sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L56350)

  **Call shape [`sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L56350):**

  ```lm2
  image\gpu\sokol\sgl_load_transpose_matrix(input_m)
  ```

  **Implementation in header:** [sokol_gl.h:4372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4372) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

  Source: [sokol_gl.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-884) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_52ab74fe47b08481).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:884 (sokol: sgl_load_transpose_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-884) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

- [`image\gpu\sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/image.lm2#L58749)

  matrix stack functions

  **Call shape [`sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/image.lm2#L58749):**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_modelview()
  ```

  **Implementation in header:** [sokol_gl.h:4328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4328) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gl.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-878) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_gl.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-879) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f2c03cdfe2596e14).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:879 (sokol: sgl_matrix_mode_modelview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-879) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/image.lm2#L58754)

  **Call shape [`sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/image.lm2#L58754):**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_projection()
  ```

  **Implementation in header:** [sokol_gl.h:4336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4336) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gl.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-880) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_80f250092446b22c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:880 (sokol: sgl_matrix_mode_projection)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-880) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sgl_mult_matrix`](../../docs/core_catalog/bindings/image.lm2#L56355)

  **Call shape [`sgl_mult_matrix`](../../docs/core_catalog/bindings/image.lm2#L56355):**

  ```lm2
  image\gpu\sokol\sgl_mult_matrix(input_m)
  ```

  **Implementation in header:** [sokol_gl.h:4382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4382) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

  Source: [sokol_gl.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-885) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1390ad21c9340cb8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:885 (sokol: sgl_mult_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-885) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

- [`image\gpu\sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L56360)

  **Call shape [`sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L56360):**

  ```lm2
  image\gpu\sokol\sgl_mult_transpose_matrix(input_m)
  ```

  **Implementation in header:** [sokol_gl.h:4393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4393) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

  Source: [sokol_gl.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-886) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e4783de7923e0a49).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:886 (sokol: sgl_mult_transpose_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-886) · [LMX adapter: image.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56341)

- [`image\gpu\sgl_pop_matrix`](../../docs/core_catalog/bindings/image.lm2#L58764)

  **Call shape [`sgl_pop_matrix`](../../docs/core_catalog/bindings/image.lm2#L58764):**

  ```lm2
  image\gpu\sokol\sgl_pop_matrix()
  ```

  **Implementation in header:** [sokol_gl.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4494) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gl.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-895) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ab7cd9c4a2056b1a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:895 (sokol: sgl_pop_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-895) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sgl_push_matrix`](../../docs/core_catalog/bindings/image.lm2#L58774)

  **Call shape [`sgl_push_matrix`](../../docs/core_catalog/bindings/image.lm2#L58774):**

  ```lm2
  image\gpu\sokol\sgl_push_matrix()
  ```

  **Implementation in header:** [sokol_gl.h:4475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4475) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gl.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-894) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5107f3af15bbc6e2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:894 (sokol: sgl_push_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-894) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\glQueryMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L45425)

  **Call shape [`glQueryMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L45425):**

  ```lm2
  image\gpu\sdl\glQueryMatrixxOES(input_mantissa input_exponent)
  ```

  Source: [SDL_opengl_glext.h:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5635) · [LMX adapter: image.lm2:45418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45418) · [gl.xml:22138](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5b41173fa916076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-transforms-projection"></a>
### Projection and coordinate transforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `l`, `r`, `b`, `t` | Left/right and bottom/top projection-volume boundaries. |
| `near_val`, `far_val`, `z_near`, `z_far`, `n`, `f` | Near and far clipping planes. |
| `fov_y`, `aspect` | Vertical field of view and viewport width/height ratio. sgl_perspective uses radians. |
| `angle`, `angle_rad`, `x`, `y`, `z` | Rotation angle/axis, or translation/scale components. angle_rad is radians; glRotate takes degrees. |

- [`image\gpu\glFrustum`](../../docs/core_catalog/bindings/image.lm2#L4222)

  **Call shape [`glFrustum`](../../docs/core_catalog/bindings/image.lm2#L4222):**

  ```lm2
  image\gpu\sdl\glFrustum(input_left input_right input_bottom input_top input_near_val input_far_val)
  ```

  Source: [SDL_opengl.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-911) · [LMX adapter: image.lm2:4205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4205) · [glFrustum.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFrustum.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9347509ba1b2c7f0).

  **Further reading:** [DevDocs: glFrustum](https://devdocs.io/opengl~2.1/glfrustum.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFrustumfOES`](../../docs/core_catalog/bindings/image.lm2#L6088)

  **Call shape [`glFrustumfOES`](../../docs/core_catalog/bindings/image.lm2#L6088):**

  ```lm2
  image\gpu\sdl\glFrustumfOES(input_l input_r input_b input_t input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:5657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5657) · [LMX adapter: image.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6073) · [gl.xml:12789](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12789)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9556ab7f07f056f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFrustumxOES`](../../docs/core_catalog/bindings/image.lm2#L5624)

  **Call shape [`glFrustumxOES`](../../docs/core_catalog/bindings/image.lm2#L5624):**

  ```lm2
  image\gpu\sdl\glFrustumxOES(input_l input_r input_b input_t input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:5533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5533) · [LMX adapter: image.lm2:5609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5609) · [gl.xml:12808](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12808)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be6fa2e16c517a55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glOrtho`](../../docs/core_catalog/bindings/image.lm2#L4234)

  **Call shape [`glOrtho`](../../docs/core_catalog/bindings/image.lm2#L4234):**

  ```lm2
  image\gpu\sdl\glOrtho(input_left input_right input_bottom input_top input_near_val input_far_val)
  ```

  Source: [SDL_opengl.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-907) · [LMX adapter: image.lm2:4205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4205) · [glOrtho.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glOrtho.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7ae7f750ef3665c).

  **Further reading:** [DevDocs: glOrtho](https://devdocs.io/opengl~2.1/glortho.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glOrthofOES`](../../docs/core_catalog/bindings/image.lm2#L6098)

  **Call shape [`glOrthofOES`](../../docs/core_catalog/bindings/image.lm2#L6098):**

  ```lm2
  image\gpu\sdl\glOrthofOES(input_l input_r input_b input_t input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:5659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5659) · [LMX adapter: image.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6073) · [gl.xml:19959](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19959)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_582d2da20de94d6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glOrthoxOES`](../../docs/core_catalog/bindings/image.lm2#L5634)

  **Call shape [`glOrthoxOES`](../../docs/core_catalog/bindings/image.lm2#L5634):**

  ```lm2
  image\gpu\sdl\glOrthoxOES(input_l input_r input_b input_t input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:5549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5549) · [LMX adapter: image.lm2:5609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5609) · [gl.xml:19978](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19978)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fcbad0b99a280a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRotated`](../../docs/core_catalog/bindings/image.lm2#L4146)

  **Call shape [`glRotated`](../../docs/core_catalog/bindings/image.lm2#L4146):**

  ```lm2
  image\gpu\sdl\glRotated(input_angle input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-930) · [LMX adapter: image.lm2:4135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4135) · [glRotate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRotate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_037d79f0f329f1e3).

  **Further reading:** [DevDocs: glRotated](https://devdocs.io/opengl~2.1/glrotate.xml#glRotated) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRotatef`](../../docs/core_catalog/bindings/image.lm2#L5944)

  **Call shape [`glRotatef`](../../docs/core_catalog/bindings/image.lm2#L5944):**

  ```lm2
  image\gpu\sdl\glRotatef(input_angle input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-932) · [LMX adapter: image.lm2:5933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5933) · [glRotate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRotate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66b57e5494625f3a).

  **Further reading:** [DevDocs: glRotatef](https://devdocs.io/opengl~2.1/glrotate.xml#glRotatef) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRotatexOES`](../../docs/core_catalog/bindings/image.lm2#L5576)

  **Call shape [`glRotatexOES`](../../docs/core_catalog/bindings/image.lm2#L5576):**

  ```lm2
  image\gpu\sdl\glRotatexOES(input_angle input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5553) · [LMX adapter: image.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5565) · [gl.xml:22850](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22850)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41abffb3c5d96898).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScaled`](../../docs/core_catalog/bindings/image.lm2#L4497)

  **Call shape [`glScaled`](../../docs/core_catalog/bindings/image.lm2#L4497):**

  ```lm2
  image\gpu\sdl\glScaled(input_x input_y input_z)
  ```

  <a id="worked-capi_91dcff622fea147c"></a>
  **LMX example · `glScaled`**

  Count calls to `glScaled` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glScaled(x y z)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-935) · [LMX adapter: image.lm2:4481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4481) · [glScale.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glScale.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91dcff622fea147c).

  **Further reading:** [DevDocs: glScaled](https://devdocs.io/opengl~2.1/glscale.xml#glScaled) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScalef`](../../docs/core_catalog/bindings/image.lm2#L6773)

  **Call shape [`glScalef`](../../docs/core_catalog/bindings/image.lm2#L6773):**

  ```lm2
  image\gpu\sdl\glScalef(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-936) · [LMX adapter: image.lm2:6757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6757) · [glScale.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glScale.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d539f82c917a6273).

  **Further reading:** [DevDocs: glScalef](https://devdocs.io/opengl~2.1/glscale.xml#glScalef) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScalexOES`](../../docs/core_catalog/bindings/image.lm2#L5889)

  **Call shape [`glScalexOES`](../../docs/core_catalog/bindings/image.lm2#L5889):**

  ```lm2
  image\gpu\sdl\glScalexOES(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5554) · [LMX adapter: image.lm2:5873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5873)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bb30aaf0543ef61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTranslated`](../../docs/core_catalog/bindings/image.lm2#L4504)

  **Call shape [`glTranslated`](../../docs/core_catalog/bindings/image.lm2#L4504):**

  ```lm2
  image\gpu\sdl\glTranslated(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-938) · [LMX adapter: image.lm2:4481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4481) · [glTranslate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTranslate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed20c1ae7c563253).

  **Further reading:** [DevDocs: glTranslated](https://devdocs.io/opengl~2.1/gltranslate.xml#glTranslated) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTranslatef`](../../docs/core_catalog/bindings/image.lm2#L6780)

  **Call shape [`glTranslatef`](../../docs/core_catalog/bindings/image.lm2#L6780):**

  ```lm2
  image\gpu\sdl\glTranslatef(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-939) · [LMX adapter: image.lm2:6757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6757) · [glTranslate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTranslate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37e42a9992b101c3).

  **Further reading:** [DevDocs: glTranslatef](https://devdocs.io/opengl~2.1/gltranslate.xml#glTranslatef) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTranslatexOES`](../../docs/core_catalog/bindings/image.lm2#L5896)

  **Call shape [`glTranslatexOES`](../../docs/core_catalog/bindings/image.lm2#L5896):**

  ```lm2
  image\gpu\sdl\glTranslatexOES(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5559) · [LMX adapter: image.lm2:5873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5873)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57b028184627d62e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sgl_frustum`](../../docs/core_catalog/bindings/image.lm2#L56466)

  **Call shape [`sgl_frustum`](../../docs/core_catalog/bindings/image.lm2#L56466):**

  ```lm2
  image\gpu\sokol\sgl_frustum(input_l input_r input_b input_t input_n input_f)
  ```

  **Implementation in header:** [sokol_gl.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4435) · [LMX adapter: image.lm2:56452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56452)

  Source: [sokol_gl.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-890) · [LMX adapter: image.lm2:56452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56452)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6e054836e5104b3c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:890 (sokol: sgl_frustum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-890) · [LMX adapter: image.lm2:56452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56452)

- [`image\gpu\sgl_ortho`](../../docs/core_catalog/bindings/image.lm2#L56476)

  **Call shape [`sgl_ortho`](../../docs/core_catalog/bindings/image.lm2#L56476):**

  ```lm2
  image\gpu\sokol\sgl_ortho(input_l input_r input_b input_t input_n input_f)
  ```

  **Implementation in header:** [sokol_gl.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4445) · [LMX adapter: image.lm2:56452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56452)

  Source: [sokol_gl.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-891) · [LMX adapter: image.lm2:56452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56452)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_051856950e7a1a62).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:891 (sokol: sgl_ortho)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-891) · [LMX adapter: image.lm2:56452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56452)

- [`image\gpu\sgl_rotate`](../../docs/core_catalog/bindings/image.lm2#L56375)

  **Call shape [`sgl_rotate`](../../docs/core_catalog/bindings/image.lm2#L56375):**

  ```lm2
  image\gpu\sokol\sgl_rotate(input_angle_rad input_x input_y input_z)
  ```

  **Implementation in header:** [sokol_gl.h:4405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4405) · [LMX adapter: image.lm2:56365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56365)

  Source: [sokol_gl.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-887) · [LMX adapter: image.lm2:56365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56365) · [sokol_gl.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-887) · [LMX adapter: image.lm2:56365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56365)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b373d66068341da0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:887 (sokol: sgl_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-887) · [LMX adapter: image.lm2:56365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56365)

- [`image\gpu\sgl_scale`](../../docs/core_catalog/bindings/image.lm2#L56719)

  **Call shape [`sgl_scale`](../../docs/core_catalog/bindings/image.lm2#L56719):**

  ```lm2
  image\gpu\sokol\sgl_scale(input_x input_y input_z)
  ```

  **Implementation in header:** [sokol_gl.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4415) · [LMX adapter: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56711)

  Source: [sokol_gl.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-888) · [LMX adapter: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56711) · [sokol_gl.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-888) · [LMX adapter: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56711)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f57fcb274e8f8044).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:888 (sokol: sgl_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-888) · [LMX adapter: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56711)

- [`image\gpu\sgl_translate`](../../docs/core_catalog/bindings/image.lm2#L56726)

  **Call shape [`sgl_translate`](../../docs/core_catalog/bindings/image.lm2#L56726):**

  ```lm2
  image\gpu\sokol\sgl_translate(input_x input_y input_z)
  ```

  **Implementation in header:** [sokol_gl.h:4425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4425) · [LMX adapter: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56711)

  Source: [sokol_gl.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-889) · [LMX adapter: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56711) · [sokol_gl.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-889) · [LMX adapter: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56711)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_76b55558e06d95e2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:889 (sokol: sgl_translate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-889) · [LMX adapter: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56711)

- [`image\gpu\sgl_perspective`](../../docs/core_catalog/bindings/image.lm2#L56448)

  **Call shape [`sgl_perspective`](../../docs/core_catalog/bindings/image.lm2#L56448):**

  ```lm2
  image\gpu\sokol\sgl_perspective(input_fov_y input_aspect input_z_near input_z_far)
  ```

  **Implementation in header:** [sokol_gl.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4455) · [LMX adapter: image.lm2:56438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56438)

  Source: [sokol_gl.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-892) · [LMX adapter: image.lm2:56438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56438) · [sokol_gl.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-892) · [LMX adapter: image.lm2:56438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56438)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c46cb4ddf352ce7a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:892 (sokol: sgl_perspective)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-892) · [LMX adapter: image.lm2:56438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56438)

<a id="family-transforms-raster-position"></a>
### Raster-data position

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Raster position as components or an array. RasterPos applies current matrices; WindowPos specifies window coordinates directly. |

- [`image\gpu\glRasterPos2d`](../../docs/core_catalog/bindings/image.lm2#L4442)

  **Call shape [`glRasterPos2d`](../../docs/core_catalog/bindings/image.lm2#L4442):**

  ```lm2
  image\gpu\sdl\glRasterPos2d(input_x input_y)
  ```

  Source: [SDL_opengl.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1116) · [LMX adapter: image.lm2:4435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4435) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57135c5021e73743).

  **Further reading:** [DevDocs: glRasterPos2d](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2dv`](../../docs/core_catalog/bindings/image.lm2#L49246)

  **Call shape [`glRasterPos2dv`](../../docs/core_catalog/bindings/image.lm2#L49246):**

  ```lm2
  image\gpu\sdl\glRasterPos2dv(input_v)
  ```

  <a id="worked-capi_db2d3fecf672ce7c"></a>
  **LMX example · `glRasterPos2dv`**

  Count calls to `glRasterPos2dv` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glRasterPos2dv(v)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1131) · [LMX adapter: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49222) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db2d3fecf672ce7c).

  **Further reading:** [DevDocs: glRasterPos2dv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2f`](../../docs/core_catalog/bindings/image.lm2#L6718)

  **Call shape [`glRasterPos2f`](../../docs/core_catalog/bindings/image.lm2#L6718):**

  ```lm2
  image\gpu\sdl\glRasterPos2f(input_x input_y)
  ```

  Source: [SDL_opengl.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1117) · [LMX adapter: image.lm2:6711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6711) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0068f932eb6330e8).

  **Further reading:** [DevDocs: glRasterPos2f](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2fv`](../../docs/core_catalog/bindings/image.lm2#L49713)

  **Call shape [`glRasterPos2fv`](../../docs/core_catalog/bindings/image.lm2#L49713):**

  ```lm2
  image\gpu\sdl\glRasterPos2fv(input_v)
  ```

  Source: [SDL_opengl.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1132) · [LMX adapter: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49689) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c7854fc84cfef5b).

  **Further reading:** [DevDocs: glRasterPos2fv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2i`](../../docs/core_catalog/bindings/image.lm2#L7490)

  **Call shape [`glRasterPos2i`](../../docs/core_catalog/bindings/image.lm2#L7490):**

  ```lm2
  image\gpu\sdl\glRasterPos2i(input_x input_y)
  ```

  Source: [SDL_opengl.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1118) · [LMX adapter: image.lm2:7483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7483) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90ba56476e154b1e).

  **Further reading:** [DevDocs: glRasterPos2i](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2iv`](../../docs/core_catalog/bindings/image.lm2#L49969)

  **Call shape [`glRasterPos2iv`](../../docs/core_catalog/bindings/image.lm2#L49969):**

  ```lm2
  image\gpu\sdl\glRasterPos2iv(input_v)
  ```

  Source: [SDL_opengl.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1133) · [LMX adapter: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49945) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66d5ad4f62d128c5).

  **Further reading:** [DevDocs: glRasterPos2iv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2s`](../../docs/core_catalog/bindings/image.lm2#L7854)

  **Call shape [`glRasterPos2s`](../../docs/core_catalog/bindings/image.lm2#L7854):**

  ```lm2
  image\gpu\sdl\glRasterPos2s(input_x input_y)
  ```

  Source: [SDL_opengl.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1119) · [LMX adapter: image.lm2:7847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7847) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_929eb8fc947c617a).

  **Further reading:** [DevDocs: glRasterPos2s](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2sv`](../../docs/core_catalog/bindings/image.lm2#L50138)

  **Call shape [`glRasterPos2sv`](../../docs/core_catalog/bindings/image.lm2#L50138):**

  ```lm2
  image\gpu\sdl\glRasterPos2sv(input_v)
  ```

  Source: [SDL_opengl.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1134) · [LMX adapter: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50114) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7142213d24d27030).

  **Further reading:** [DevDocs: glRasterPos2sv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2xOES`](../../docs/core_catalog/bindings/image.lm2#L5863)

  **Call shape [`glRasterPos2xOES`](../../docs/core_catalog/bindings/image.lm2#L5863):**

  ```lm2
  image\gpu\sdl\glRasterPos2xOES(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5604) · [LMX adapter: image.lm2:5856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5856)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0efa136192d18fa1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49350)

  **Call shape [`glRasterPos2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49350):**

  ```lm2
  image\gpu\sdl\glRasterPos2xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5605) · [LMX adapter: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49328) · [gl.xml:22211](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22211)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d40fa24979b19c88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3d`](../../docs/core_catalog/bindings/image.lm2#L4490)

  **Call shape [`glRasterPos3d`](../../docs/core_catalog/bindings/image.lm2#L4490):**

  ```lm2
  image\gpu\sdl\glRasterPos3d(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1121) · [LMX adapter: image.lm2:4481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4481) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7f8cab4b09448bf).

  **Further reading:** [DevDocs: glRasterPos3d](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3dv`](../../docs/core_catalog/bindings/image.lm2#L49252)

  **Call shape [`glRasterPos3dv`](../../docs/core_catalog/bindings/image.lm2#L49252):**

  ```lm2
  image\gpu\sdl\glRasterPos3dv(input_v)
  ```

  Source: [SDL_opengl.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1136) · [LMX adapter: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49222) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_601984ca69d1b677).

  **Further reading:** [DevDocs: glRasterPos3dv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3f`](../../docs/core_catalog/bindings/image.lm2#L6766)

  **Call shape [`glRasterPos3f`](../../docs/core_catalog/bindings/image.lm2#L6766):**

  ```lm2
  image\gpu\sdl\glRasterPos3f(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1122) · [LMX adapter: image.lm2:6757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6757) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fef497fc9e2f6483).

  **Further reading:** [DevDocs: glRasterPos3f](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3fv`](../../docs/core_catalog/bindings/image.lm2#L49719)

  **Call shape [`glRasterPos3fv`](../../docs/core_catalog/bindings/image.lm2#L49719):**

  ```lm2
  image\gpu\sdl\glRasterPos3fv(input_v)
  ```

  Source: [SDL_opengl.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1137) · [LMX adapter: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49689) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b26866dc3eb243ef).

  **Further reading:** [DevDocs: glRasterPos3fv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3i`](../../docs/core_catalog/bindings/image.lm2#L7538)

  **Call shape [`glRasterPos3i`](../../docs/core_catalog/bindings/image.lm2#L7538):**

  ```lm2
  image\gpu\sdl\glRasterPos3i(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1123) · [LMX adapter: image.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7529) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11b741d489d00fe3).

  **Further reading:** [DevDocs: glRasterPos3i](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3iv`](../../docs/core_catalog/bindings/image.lm2#L49975)

  **Call shape [`glRasterPos3iv`](../../docs/core_catalog/bindings/image.lm2#L49975):**

  ```lm2
  image\gpu\sdl\glRasterPos3iv(input_v)
  ```

  Source: [SDL_opengl.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1138) · [LMX adapter: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49945) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df92b39f5106b15a).

  **Further reading:** [DevDocs: glRasterPos3iv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3s`](../../docs/core_catalog/bindings/image.lm2#L7902)

  **Call shape [`glRasterPos3s`](../../docs/core_catalog/bindings/image.lm2#L7902):**

  ```lm2
  image\gpu\sdl\glRasterPos3s(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1124) · [LMX adapter: image.lm2:7893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7893) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55811f7fde16d376).

  **Further reading:** [DevDocs: glRasterPos3s](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3sv`](../../docs/core_catalog/bindings/image.lm2#L50144)

  **Call shape [`glRasterPos3sv`](../../docs/core_catalog/bindings/image.lm2#L50144):**

  ```lm2
  image\gpu\sdl\glRasterPos3sv(input_v)
  ```

  Source: [SDL_opengl.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1139) · [LMX adapter: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50114) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ee09ce7e3ce85d5).

  **Further reading:** [DevDocs: glRasterPos3sv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3xOES`](../../docs/core_catalog/bindings/image.lm2#L5882)

  **Call shape [`glRasterPos3xOES`](../../docs/core_catalog/bindings/image.lm2#L5882):**

  ```lm2
  image\gpu\sdl\glRasterPos3xOES(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5606) · [LMX adapter: image.lm2:5873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5873)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5517e3b722dd1ee1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49356)

  **Call shape [`glRasterPos3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49356):**

  ```lm2
  image\gpu\sdl\glRasterPos3xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5607) · [LMX adapter: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49328) · [gl.xml:22269](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5b602ff09e0ab2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4d`](../../docs/core_catalog/bindings/image.lm2#L4544)

  **Call shape [`glRasterPos4d`](../../docs/core_catalog/bindings/image.lm2#L4544):**

  ```lm2
  image\gpu\sdl\glRasterPos4d(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1126) · [LMX adapter: image.lm2:4533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4533) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4ea488cfc1bc8d9).

  **Further reading:** [DevDocs: glRasterPos4d](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4dv`](../../docs/core_catalog/bindings/image.lm2#L49258)

  **Call shape [`glRasterPos4dv`](../../docs/core_catalog/bindings/image.lm2#L49258):**

  ```lm2
  image\gpu\sdl\glRasterPos4dv(input_v)
  ```

  Source: [SDL_opengl.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1141) · [LMX adapter: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49222) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68ac8419540a2598).

  **Further reading:** [DevDocs: glRasterPos4dv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4f`](../../docs/core_catalog/bindings/image.lm2#L6820)

  **Call shape [`glRasterPos4f`](../../docs/core_catalog/bindings/image.lm2#L6820):**

  ```lm2
  image\gpu\sdl\glRasterPos4f(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1127) · [LMX adapter: image.lm2:6809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6809) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_776996f869b3aa00).

  **Further reading:** [DevDocs: glRasterPos4f](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4fv`](../../docs/core_catalog/bindings/image.lm2#L49725)

  **Call shape [`glRasterPos4fv`](../../docs/core_catalog/bindings/image.lm2#L49725):**

  ```lm2
  image\gpu\sdl\glRasterPos4fv(input_v)
  ```

  Source: [SDL_opengl.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1142) · [LMX adapter: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49689) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d48c6d4b36423661).

  **Further reading:** [DevDocs: glRasterPos4fv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4i`](../../docs/core_catalog/bindings/image.lm2#L7578)

  **Call shape [`glRasterPos4i`](../../docs/core_catalog/bindings/image.lm2#L7578):**

  ```lm2
  image\gpu\sdl\glRasterPos4i(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1128) · [LMX adapter: image.lm2:7567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7567) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b71febdf54a592f5).

  **Further reading:** [DevDocs: glRasterPos4i](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4iv`](../../docs/core_catalog/bindings/image.lm2#L49981)

  **Call shape [`glRasterPos4iv`](../../docs/core_catalog/bindings/image.lm2#L49981):**

  ```lm2
  image\gpu\sdl\glRasterPos4iv(input_v)
  ```

  Source: [SDL_opengl.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1143) · [LMX adapter: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49945) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_134675e96679f259).

  **Further reading:** [DevDocs: glRasterPos4iv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4s`](../../docs/core_catalog/bindings/image.lm2#L7942)

  **Call shape [`glRasterPos4s`](../../docs/core_catalog/bindings/image.lm2#L7942):**

  ```lm2
  image\gpu\sdl\glRasterPos4s(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1129) · [LMX adapter: image.lm2:7931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7931) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4244e1895fde2cad).

  **Further reading:** [DevDocs: glRasterPos4s](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4sv`](../../docs/core_catalog/bindings/image.lm2#L50150)

  **Call shape [`glRasterPos4sv`](../../docs/core_catalog/bindings/image.lm2#L50150):**

  ```lm2
  image\gpu\sdl\glRasterPos4sv(input_v)
  ```

  Source: [SDL_opengl.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1144) · [LMX adapter: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50114) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2eab46f86171edf0).

  **Further reading:** [DevDocs: glRasterPos4sv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4xOES`](../../docs/core_catalog/bindings/image.lm2#L5918)

  **Call shape [`glRasterPos4xOES`](../../docs/core_catalog/bindings/image.lm2#L5918):**

  ```lm2
  image\gpu\sdl\glRasterPos4xOES(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5608) · [LMX adapter: image.lm2:5907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5907) · [gl.xml:22325](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22325)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5cc8b78847603067).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4xvOES`](../../docs/core_catalog/bindings/image.lm2#L49362)

  **Call shape [`glRasterPos4xvOES`](../../docs/core_catalog/bindings/image.lm2#L49362):**

  ```lm2
  image\gpu\sdl\glRasterPos4xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5609) · [LMX adapter: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49328) · [gl.xml:22332](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aadf8e95f34db28c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-transforms-camera"></a>
### Camera, angles and aspect-fit regions

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `eye_x`, `eye_y`, `eye_z`, `center_x`, `center_y`, `center_z`, `up_x`, `up_y`, `up_z` | Camera position, look-at point and up vector for a view matrix. |
| `deg`, `rad` | Angle to convert between degrees and radians. |
| `width`, `height`, `desc` | Source dimensions and fit-to-target settings. |

- [`image\gpu\sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L56485)

  **Call shape [`sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L56485):**

  ```lm2
  image\gpu\sokol\sgl_deg(input_rad)
  ```

  <a id="worked-capi_1b1e43f67d853d6d"></a>
  **LMX example · `sgl_deg`**

  Convert a camera’s half-turn to degrees.

  ```lm2
  float: radians := 3.14159265
  float: degrees := image\gpu\sokol\sgl_deg(radians)
  ```

  A half-turn gives 180°.

  **Implementation in header:** [sokol_gl.h:3735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3735) · [LMX adapter: image.lm2:56480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56480)

  Source: [sokol_gl.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-835) · [LMX adapter: image.lm2:56480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56480) · [sokol_gl.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-835) · [LMX adapter: image.lm2:56480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56480)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1b1e43f67d853d6d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:835 (sokol: sgl_deg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-835) · [LMX adapter: image.lm2:56480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56480)

- [`image\gpu\sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L56434)

  **Call shape [`sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L56434):**

  ```lm2
  image\gpu\sokol\sgl_lookat(input_eye_x input_eye_y input_eye_z input_center_x input_center_y input_center_z input_up_x input_up_y input_up_z)
  ```

  **Implementation in header:** [sokol_gl.h:4465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4465) · [LMX adapter: image.lm2:56414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56414)

  Source: [sokol_gl.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-893) · [LMX adapter: image.lm2:56414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56414) · [sokol_gl.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-893) · [LMX adapter: image.lm2:56414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56414)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_60f40314cb1fe33a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:893 (sokol: sgl_lookat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-893) · [LMX adapter: image.lm2:56414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56414)

- [`image\gpu\sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L56384)

  **Call shape [`sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L56384):**

  ```lm2
  image\gpu\sokol\sgl_rad(input_deg)
  ```

  **Implementation in header:** [sokol_gl.h:3731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3731) · [LMX adapter: image.lm2:56379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56379)

  Source: [sokol_gl.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-834) · [LMX adapter: image.lm2:56379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56379) · [sokol_gl.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-834) · [LMX adapter: image.lm2:56379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56379)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4faca2e3f5517be9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:834 (sokol: sgl_rad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-834) · [LMX adapter: image.lm2:56379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56379)

- [`image\gpu\slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L57356)

  compute viewport for 'letterboxing' fixed-aspect content in a variable-aspect framebuffer

  **Call shape [`slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L57356):**

  ```lm2
  image\gpu\sokol\slbx_letterbox(input_width input_height input_desc)
  ```

  **Implementation in header:** [sokol_letterbox.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=en#line-198) · [LMX adapter: image.lm2:57345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57345)

  Source: [sokol_letterbox.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=en#line-173) · [LMX adapter: image.lm2:57345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57345) · [sokol_letterbox.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=en#line-174) · [LMX adapter: image.lm2:57345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57345)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ae8f8b92a0a336f2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
