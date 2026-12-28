# Coordinates and transformations

Coordinates and transformations — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-transforms"></a>
## Coordinates and transformations

Transforms change coordinate systems; the viewport defines the output region and the scissor rectangle limits writes. Keep the matrix, region dimensions and coordinate units consistent.

Values for an 800-by-600 viewport and an inner scissor rectangle. These structures hold parameters for the graphics method.

```lmx
Viewport:
    x :int 0
    y :int 0
    width :int 800
    height :int 600

Scissor:
    x :int 100
    y :int 50
    width :int 200
    height :int 150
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

- [`image.gpu\SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L44425)

  Sets the current scissor state on a command buffer.

  **Call shape [`SDL_SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L44425):**

  ```lm2
  image.gpu\sdl\SetGPUScissor(input_render_pass input_scissor)
  ```

  <a id="worked-capi_351edea5ef675107"></a>
  **LMX example · `SDL_SetGPUScissor`**

  Call `SetGPUScissor` only after a settings change.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\SetGPUScissor(render_pass scissor)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1966)

  Source: [SDL_gpu.h:3316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3316) · [LMX adapter: image.lm2:44418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44418) · [SDL_gpu.h:3324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3324) · [LMX adapter: image.lm2:44418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44418)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_351edea5ef675107).

  <a id="reading-method-capi_351edea5ef675107"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L44413)

  Sets the current viewport state on a command buffer.

  **Call shape [`SDL_SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L44413):**

  ```lm2
  image.gpu\sdl\SetGPUViewport(input_render_pass input_viewport)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1938)

  Source: [SDL_gpu.h:3304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3304) · [LMX adapter: image.lm2:44406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44406) · [SDL_gpu.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3312) · [LMX adapter: image.lm2:44406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44406)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_990fc23d2f0fa137).

  <a id="reading-method-capi_990fc23d2f0fa137"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L41449)

  **Call shape [`glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L41449):**

  ```lm2
  image.gpu\sdl\glMulticastScissorArrayvNVX(input_gpu input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:9816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9816) · [LMX adapter: image.lm2:41439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41439) · [gl.xml:19269](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be8af08240e28906).

  <a id="reading-method-capi_be8af08240e28906"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L41434)

  **Call shape [`glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L41434):**

  ```lm2
  image.gpu\sdl\glMulticastViewportArrayvNVX(input_gpu input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:9814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9814) · [LMX adapter: image.lm2:41424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41424) · [gl.xml:19276](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f6cc2075399c7de).

  <a id="reading-method-capi_2f6cc2075399c7de"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/image.lm2#L40842)

  **Call shape [`glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/image.lm2#L40842):**

  ```lm2
  image.gpu\sdl\glMulticastViewportPositionWScaleNVX(input_gpu input_index input_xcoeff input_ycoeff)
  ```

  Source: [SDL_opengl_glext.h:9815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9815) · [LMX adapter: image.lm2:40833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40833) · [gl.xml:19283](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_744ff04aff94a034).

  <a id="reading-method-capi_744ff04aff94a034"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissor`](../../docs/core_catalog/bindings/image.lm2#L26970)

  **Call shape [`glScissor`](../../docs/core_catalog/bindings/image.lm2#L26970):**

  ```lm2
  image.gpu\sdl\glScissor(input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-825) · [LMX adapter: image.lm2:26959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26959) · [glScissor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76b1bb012cfefc12).

  <a id="reading-method-capi_76b1bb012cfefc12"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissorArrayv`](../../docs/core_catalog/bindings/image.lm2#L39676)

  **Call shape [`glScissorArrayv`](../../docs/core_catalog/bindings/image.lm2#L39676):**

  ```lm2
  image.gpu\sdl\glScissorArrayv(input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2311) · [LMX adapter: image.lm2:39666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39666) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59ad89ba04c3e047).

  <a id="reading-method-capi_59ad89ba04c3e047"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissorArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L39697)

  **Call shape [`glScissorArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L39697):**

  ```lm2
  image.gpu\sdl\glScissorArrayvNV(input_first input_count input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3739) · [LMX adapter: image.lm2:39687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39687) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09c69453404b3d1c).

  <a id="reading-method-capi_09c69453404b3d1c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissorArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L39705)

  **Call shape [`glScissorArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L39705):**

  ```lm2
  image.gpu\sdl\glScissorArrayvOES(input_first input_count input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-779) · [LMX adapter: image.lm2:39687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39687) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d857a4fbd25c24fa).

  <a id="reading-method-capi_d857a4fbd25c24fa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L39683)

  **Call shape [`glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L39683):**

  ```lm2
  image.gpu\sdl\glScissorExclusiveArrayvNV(input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:11349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11349) · [LMX adapter: image.lm2:39666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39666) · [gl.xml:23035](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23035)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_74e10a321ac06215).

  <a id="reading-method-capi_74e10a321ac06215"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissorExclusiveNV`](../../docs/core_catalog/bindings/image.lm2#L26955)

  **Call shape [`glScissorExclusiveNV`](../../docs/core_catalog/bindings/image.lm2#L26955):**

  ```lm2
  image.gpu\sdl\glScissorExclusiveNV(input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:11348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11348) · [LMX adapter: image.lm2:26946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26946) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4ae57719af57dbb).

  <a id="reading-method-capi_a4ae57719af57dbb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissorIndexed`](../../docs/core_catalog/bindings/image.lm2#L36810)

  **Call shape [`glScissorIndexed`](../../docs/core_catalog/bindings/image.lm2#L36810):**

  ```lm2
  image.gpu\sdl\glScissorIndexed(input_index input_left input_bottom input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2312) · [LMX adapter: image.lm2:36799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36799) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09f0ae7c91b1d2b2).

  <a id="reading-method-capi_09f0ae7c91b1d2b2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissorIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L36825)

  **Call shape [`glScissorIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L36825):**

  ```lm2
  image.gpu\sdl\glScissorIndexedNV(input_index input_left input_bottom input_width input_height)
  ```

  Source: [SDL_opengles2_gl2ext.h:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3740) · [LMX adapter: image.lm2:36814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36814) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a56ddfaf95a65b0a).

  <a id="reading-method-capi_a56ddfaf95a65b0a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissorIndexedOES`](../../docs/core_catalog/bindings/image.lm2#L36834)

  **Call shape [`glScissorIndexedOES`](../../docs/core_catalog/bindings/image.lm2#L36834):**

  ```lm2
  image.gpu\sdl\glScissorIndexedOES(input_index input_left input_bottom input_width input_height)
  ```

  Source: [SDL_opengles2_gl2ext.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-780) · [LMX adapter: image.lm2:36814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36814) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71aefafcdde57300).

  <a id="reading-method-capi_71aefafcdde57300"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissorIndexedv`](../../docs/core_catalog/bindings/image.lm2#L42498)

  **Call shape [`glScissorIndexedv`](../../docs/core_catalog/bindings/image.lm2#L42498):**

  ```lm2
  image.gpu\sdl\glScissorIndexedv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2313) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42490) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efef9609c2e2c68d).

  <a id="reading-method-capi_efef9609c2e2c68d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissorIndexedvNV`](../../docs/core_catalog/bindings/image.lm2#L42594)

  **Call shape [`glScissorIndexedvNV`](../../docs/core_catalog/bindings/image.lm2#L42594):**

  ```lm2
  image.gpu\sdl\glScissorIndexedvNV(input_index input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:3741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3741) · [LMX adapter: image.lm2:42586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42586) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7e46c86e270cc1c).

  <a id="reading-method-capi_b7e46c86e270cc1c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScissorIndexedvOES`](../../docs/core_catalog/bindings/image.lm2#L42601)

  **Call shape [`glScissorIndexedvOES`](../../docs/core_catalog/bindings/image.lm2#L42601):**

  ```lm2
  image.gpu\sdl\glScissorIndexedvOES(input_index input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-781) · [LMX adapter: image.lm2:42586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42586) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8aad921febdd29a2).

  <a id="reading-method-capi_8aad921febdd29a2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glViewport`](../../docs/core_catalog/bindings/image.lm2#L26980)

  **Call shape [`glViewport`](../../docs/core_catalog/bindings/image.lm2#L26980):**

  ```lm2
  image.gpu\sdl\glViewport(input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-915) · [LMX adapter: image.lm2:26959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26959) · [glViewport.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewport.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea06f3e35a61e3f5).

  <a id="reading-method-capi_ea06f3e35a61e3f5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glViewportArrayv`](../../docs/core_catalog/bindings/image.lm2#L39545)

  **Call shape [`glViewportArrayv`](../../docs/core_catalog/bindings/image.lm2#L39545):**

  ```lm2
  image.gpu\sdl\glViewportArrayv(input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2308) · [LMX adapter: image.lm2:39536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39536) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32f4ea19a7d44d17).

  <a id="reading-method-capi_32f4ea19a7d44d17"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glViewportArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L39572)

  **Call shape [`glViewportArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L39572):**

  ```lm2
  image.gpu\sdl\glViewportArrayvNV(input_first input_count input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3736) · [LMX adapter: image.lm2:39549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39549) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54646a04d2e1c014).

  <a id="reading-method-capi_54646a04d2e1c014"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glViewportArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L39579)

  **Call shape [`glViewportArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L39579):**

  ```lm2
  image.gpu\sdl\glViewportArrayvOES(input_first input_count input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-776) · [LMX adapter: image.lm2:39549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39549) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85747f09a58eb85a).

  <a id="reading-method-capi_85747f09a58eb85a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glViewportIndexedf`](../../docs/core_catalog/bindings/image.lm2#L35130)

  **Call shape [`glViewportIndexedf`](../../docs/core_catalog/bindings/image.lm2#L35130):**

  ```lm2
  image.gpu\sdl\glViewportIndexedf(input_index input_x input_y input_w input_h)
  ```

  Source: [SDL_opengl_glext.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2309) · [LMX adapter: image.lm2:35116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35116) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_306402e52fc437c1).

  <a id="reading-method-capi_306402e52fc437c1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glViewportIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L35148)

  **Call shape [`glViewportIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L35148):**

  ```lm2
  image.gpu\sdl\glViewportIndexedfNV(input_index input_x input_y input_w input_h)
  ```

  Source: [SDL_opengles2_gl2ext.h:3737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3737) · [LMX adapter: image.lm2:35134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35134) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c478ee3a85295a3).

  <a id="reading-method-capi_9c478ee3a85295a3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glViewportIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L35161)

  **Call shape [`glViewportIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L35161):**

  ```lm2
  image.gpu\sdl\glViewportIndexedfOES(input_index input_x input_y input_w input_h)
  ```

  Source: [SDL_opengles2_gl2ext.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-777) · [LMX adapter: image.lm2:35134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35134) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db7ac86be835a5f3).

  <a id="reading-method-capi_db7ac86be835a5f3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glViewportIndexedfv`](../../docs/core_catalog/bindings/image.lm2#L42425)

  **Call shape [`glViewportIndexedfv`](../../docs/core_catalog/bindings/image.lm2#L42425):**

  ```lm2
  image.gpu\sdl\glViewportIndexedfv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:2310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2310) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42333) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86dcef32980d62e3).

  <a id="reading-method-capi_86dcef32980d62e3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glViewportIndexedfvNV`](../../docs/core_catalog/bindings/image.lm2#L42437)

  **Call shape [`glViewportIndexedfvNV`](../../docs/core_catalog/bindings/image.lm2#L42437):**

  ```lm2
  image.gpu\sdl\glViewportIndexedfvNV(input_index input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:3738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3738) · [LMX adapter: image.lm2:42429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42429) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73c3083a2e9ae903).

  <a id="reading-method-capi_73c3083a2e9ae903"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glViewportIndexedfvOES`](../../docs/core_catalog/bindings/image.lm2#L42444)

  **Call shape [`glViewportIndexedfvOES`](../../docs/core_catalog/bindings/image.lm2#L42444):**

  ```lm2
  image.gpu\sdl\glViewportIndexedfvOES(input_index input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-778) · [LMX adapter: image.lm2:42429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42429) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0da1d044b089a2d4).

  <a id="reading-method-capi_0da1d044b089a2d4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/image.lm2#L35056)

  **Call shape [`glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/image.lm2#L35056):**

  ```lm2
  image.gpu\sdl\glViewportPositionWScaleNV(input_index input_xcoeff input_ycoeff)
  ```

  Source: [SDL_opengl_glext.h:9993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9993) · [LMX adapter: image.lm2:35048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35048) · [gl.xml:29221](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbb46f0171d8c85e).

  <a id="reading-method-capi_bbb46f0171d8c85e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L55220)

  record apply-viewport command (integer variant)

  **Call shape [`scb_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L55220):**

  ```lm2
  image.gpu\sokol\scb_apply_viewport(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1321) · [LMX adapter: image.lm2:55197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55197)

  Source: [sokol_cmdbuf.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-417) · [LMX adapter: image.lm2:55197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55197) · [sokol_cmdbuf.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-418) · [LMX adapter: image.lm2:55197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55197)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5d0e3812176532b4).

  <a id="reading-method-capi_5d0e3812176532b4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L55149)

  record apply-viewport command (float variant)

  **Call shape [`scb_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L55149):**

  ```lm2
  image.gpu\sokol\scb_apply_viewportf(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1331) · [LMX adapter: image.lm2:55126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55126)

  Source: [sokol_cmdbuf.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-419) · [LMX adapter: image.lm2:55126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55126) · [sokol_cmdbuf.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-420) · [LMX adapter: image.lm2:55126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55126)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8f6b065fa88c7568).

  <a id="reading-method-capi_8f6b065fa88c7568"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L54989)

  **Call shape [`sg_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L54989):**

  ```lm2
  image.gpu\sokol\sg_apply_viewport(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gfx.h:29566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29566) · [LMX adapter: image.lm2:54971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54971)

  Source: [sokol_gfx.h:6312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6312) · [LMX adapter: image.lm2:54971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54971)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fbde6b549d6a895c).

  <a id="reading-method-capi_fbde6b549d6a895c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L54799)

  **Call shape [`sg_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L54799):**

  ```lm2
  image.gpu\sokol\sg_apply_viewportf(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gfx.h:29581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29581) · [LMX adapter: image.lm2:54781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54781)

  Source: [sokol_gfx.h:6313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6313) · [LMX adapter: image.lm2:54781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54781)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b8ac36f1eb9b01b3).

  <a id="reading-method-capi_b8ac36f1eb9b01b3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_viewport`](../../docs/core_catalog/bindings/image.lm2#L54967)

  **Call shape [`sgl_viewport`](../../docs/core_catalog/bindings/image.lm2#L54967):**

  ```lm2
  image.gpu\sokol\sgl_viewport(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gl.h:3901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3901) · [LMX adapter: image.lm2:54949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54949)

  Source: [sokol_gl.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-863) · [LMX adapter: image.lm2:54949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54949)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6d7c8c06e2cf9134).

  <a id="reading-method-capi_6d7c8c06e2cf9134"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_viewportf`](../../docs/core_catalog/bindings/image.lm2#L54777)

  **Call shape [`sgl_viewportf`](../../docs/core_catalog/bindings/image.lm2#L54777):**

  ```lm2
  image.gpu\sokol\sgl_viewportf(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Implementation in header:** [sokol_gl.h:3920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3920) · [LMX adapter: image.lm2:54759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54759)

  Source: [sokol_gl.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-864) · [LMX adapter: image.lm2:54759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54759)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ca2b1b2fbbae3085).

  <a id="reading-method-capi_ca2b1b2fbbae3085"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/image.lm2#L7752)

  **Call shape [`glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/image.lm2#L7752):**

  ```lm2
  image.gpu\sdl\glCurrentPaletteMatrixARB(input_index)
  ```

  Source: [SDL_opengl_glext.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3980) · [LMX adapter: image.lm2:7747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7747) · [gl.xml:10564](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10564)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4aaacbd352152e81).

  <a id="reading-method-capi_4aaacbd352152e81"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/image.lm2#L22839)

  **Call shape [`glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/image.lm2#L22839):**

  ```lm2
  image.gpu\sdl\glGetTrackMatrixivNV(input_target input_address input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12091) · [LMX adapter: image.lm2:22828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22828) · [gl.xml:15737](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15737)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cada34454d83f9f2).

  <a id="reading-method-capi_cada34454d83f9f2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLoadIdentity`](../../docs/core_catalog/bindings/image.lm2#L46219)

  **Call shape [`glLoadIdentity`](../../docs/core_catalog/bindings/image.lm2#L46219):**

  ```lm2
  image.gpu\sdl\glLoadIdentity()
  ```

  Source: [SDL_opengl.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-922) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf2c5410693e72f6).

  <a id="reading-method-capi_cf2c5410693e72f6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLoadMatrixd`](../../docs/core_catalog/bindings/image.lm2#L46938)

  **Call shape [`glLoadMatrixd`](../../docs/core_catalog/bindings/image.lm2#L46938):**

  ```lm2
  image.gpu\sdl\glLoadMatrixd(input_m)
  ```

  Source: [SDL_opengl.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-924) · [LMX adapter: image.lm2:46932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46932) · [glLoadMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92791e268cf7d482).

  <a id="reading-method-capi_92791e268cf7d482"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLoadMatrixf`](../../docs/core_catalog/bindings/image.lm2#L47323)

  **Call shape [`glLoadMatrixf`](../../docs/core_catalog/bindings/image.lm2#L47323):**

  ```lm2
  image.gpu\sdl\glLoadMatrixf(input_m)
  ```

  Source: [SDL_opengl.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-925) · [LMX adapter: image.lm2:47317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47317) · [glLoadMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a67a5ce60d961614).

  <a id="reading-method-capi_a67a5ce60d961614"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLoadMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47226)

  **Call shape [`glLoadMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47226):**

  ```lm2
  image.gpu\sdl\glLoadMatrixxOES(input_m)
  ```

  Source: [SDL_opengl_glext.h:5543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5543) · [LMX adapter: image.lm2:47221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47221) · [gl.xml:17363](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df71ba893e9b1959).

  <a id="reading-method-capi_df71ba893e9b1959"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10089)

  **Call shape [`glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10089):**

  ```lm2
  image.gpu\sdl\glLoadTransposeMatrixd(input_m)
  ```

  Source: [SDL_opengl.h:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2792) · [LMX adapter: image.lm2:10083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10083) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_990ff1934328b521).

  <a id="reading-method-capi_990ff1934328b521"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L46922)

  **Call shape [`glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L46922):**

  ```lm2
  image.gpu\sdl\glLoadTransposeMatrixdARB(input_m)
  ```

  Source: [SDL_opengl_glext.h:4899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4899) · [LMX adapter: image.lm2:46916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46916) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67fab33c3c73495e).

  <a id="reading-method-capi_67fab33c3c73495e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10106)

  **Call shape [`glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10106):**

  ```lm2
  image.gpu\sdl\glLoadTransposeMatrixf(input_m)
  ```

  Source: [SDL_opengl.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2794) · [LMX adapter: image.lm2:10100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10100) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_020df8f2f183ce73).

  <a id="reading-method-capi_020df8f2f183ce73"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L47307)

  **Call shape [`glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L47307):**

  ```lm2
  image.gpu\sdl\glLoadTransposeMatrixfARB(input_m)
  ```

  Source: [SDL_opengl_glext.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4898) · [LMX adapter: image.lm2:47301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47301) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_685fa3510c08c6d7).

  <a id="reading-method-capi_685fa3510c08c6d7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47231)

  **Call shape [`glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47231):**

  ```lm2
  image.gpu\sdl\glLoadTransposeMatrixxOES(input_m)
  ```

  Source: [SDL_opengl_glext.h:5584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5584) · [LMX adapter: image.lm2:47221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47221) · [gl.xml:17401](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_322066f797d704d5).

  <a id="reading-method-capi_322066f797d704d5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixFrustumEXT`](../../docs/core_catalog/bindings/image.lm2#L12649)

  **Call shape [`glMatrixFrustumEXT`](../../docs/core_catalog/bindings/image.lm2#L12649):**

  ```lm2
  image.gpu\sdl\glMatrixFrustumEXT(input_mode input_left input_right input_bottom input_top input_zNear input_zFar)
  ```

  Source: [SDL_opengl_glext.h:7366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7366) · [LMX adapter: image.lm2:12637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12637) · [gl.xml:17778](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a93d994a2172bab8).

  <a id="reading-method-capi_a93d994a2172bab8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixIndexubvARB`](../../docs/core_catalog/bindings/image.lm2#L28296)

  **Call shape [`glMatrixIndexubvARB`](../../docs/core_catalog/bindings/image.lm2#L28296):**

  ```lm2
  image.gpu\sdl\glMatrixIndexubvARB(input_size input_indices)
  ```

  Source: [SDL_opengl_glext.h:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3981) · [LMX adapter: image.lm2:28289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28289) · [gl.xml:17802](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17802)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01526a460b616017).

  <a id="reading-method-capi_01526a460b616017"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixIndexuivARB`](../../docs/core_catalog/bindings/image.lm2#L28319)

  **Call shape [`glMatrixIndexuivARB`](../../docs/core_catalog/bindings/image.lm2#L28319):**

  ```lm2
  image.gpu\sdl\glMatrixIndexuivARB(input_size input_indices)
  ```

  Source: [SDL_opengl_glext.h:3983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3983) · [LMX adapter: image.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28312) · [gl.xml:17808](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17808)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_932059093bb0b027).

  <a id="reading-method-capi_932059093bb0b027"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixIndexusvARB`](../../docs/core_catalog/bindings/image.lm2#L28342)

  **Call shape [`glMatrixIndexusvARB`](../../docs/core_catalog/bindings/image.lm2#L28342):**

  ```lm2
  image.gpu\sdl\glMatrixIndexusvARB(input_size input_indices)
  ```

  Source: [SDL_opengl_glext.h:3982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3982) · [LMX adapter: image.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28335) · [gl.xml:17814](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17814)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50fa55e57783c998).

  <a id="reading-method-capi_50fa55e57783c998"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L25159)

  **Call shape [`glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L25159):**

  ```lm2
  image.gpu\sdl\glMatrixLoad3x2fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11088) · [LMX adapter: image.lm2:25152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25152) · [gl.xml:17820](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17820)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78b6f6f7978eac17).

  <a id="reading-method-capi_78b6f6f7978eac17"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25165)

  **Call shape [`glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25165):**

  ```lm2
  image.gpu\sdl\glMatrixLoad3x3fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11089) · [LMX adapter: image.lm2:25152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25152) · [gl.xml:17825](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17825)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6f7c2a39167ff95).

  <a id="reading-method-capi_c6f7c2a39167ff95"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/image.lm2#L5748)

  **Call shape [`glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/image.lm2#L5748):**

  ```lm2
  image.gpu\sdl\glMatrixLoadIdentityEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:7359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7359) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5727) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_669d30ebefd91f79).

  <a id="reading-method-capi_669d30ebefd91f79"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25171)

  **Call shape [`glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25171):**

  ```lm2
  image.gpu\sdl\glMatrixLoadTranspose3x3fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11090) · [LMX adapter: image.lm2:25152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25152) · [gl.xml:17834](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17834)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd701296980d4978).

  <a id="reading-method-capi_fd701296980d4978"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L24935)

  **Call shape [`glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L24935):**

  ```lm2
  image.gpu\sdl\glMatrixLoadTransposedEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7454) · [LMX adapter: image.lm2:24928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24928) · [gl.xml:17839](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17839)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e1ec3fb2f8385c1).

  <a id="reading-method-capi_9e1ec3fb2f8385c1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L25200)

  **Call shape [`glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L25200):**

  ```lm2
  image.gpu\sdl\glMatrixLoadTransposefEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7453) · [LMX adapter: image.lm2:25193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25193) · [gl.xml:17844](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17844)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2f22b038094880b).

  <a id="reading-method-capi_e2f22b038094880b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixLoaddEXT`](../../docs/core_catalog/bindings/image.lm2#L24941)

  **Call shape [`glMatrixLoaddEXT`](../../docs/core_catalog/bindings/image.lm2#L24941):**

  ```lm2
  image.gpu\sdl\glMatrixLoaddEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7356) · [LMX adapter: image.lm2:24928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24928) · [gl.xml:17849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17849)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09757bcd16b48d84).

  <a id="reading-method-capi_09757bcd16b48d84"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixLoadfEXT`](../../docs/core_catalog/bindings/image.lm2#L25206)

  **Call shape [`glMatrixLoadfEXT`](../../docs/core_catalog/bindings/image.lm2#L25206):**

  ```lm2
  image.gpu\sdl\glMatrixLoadfEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7355) · [LMX adapter: image.lm2:25193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25193) · [gl.xml:17854](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17854)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_157d9d7af896c94a).

  <a id="reading-method-capi_157d9d7af896c94a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixMode`](../../docs/core_catalog/bindings/image.lm2#L5830)

  Transformation

  **Call shape [`glMatrixMode`](../../docs/core_catalog/bindings/image.lm2#L5830):**

  ```lm2
  image.gpu\sdl\glMatrixMode(input_mode)
  ```

  <a id="worked-capi_507b59813c4fb107"></a>
  **LMX example · `glMatrixMode`**

  Call `glMatrixMode` only after a settings change.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glMatrixMode(mode)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-901) · [LMX adapter: image.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5787) · [SDL_opengl.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-905) · [LMX adapter: image.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5787)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_507b59813c4fb107).

  <a id="reading-method-capi_507b59813c4fb107"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L25177)

  **Call shape [`glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L25177):**

  ```lm2
  image.gpu\sdl\glMatrixMult3x2fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11091) · [LMX adapter: image.lm2:25152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25152) · [gl.xml:17864](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17864)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b86b99784b4e7f27).

  <a id="reading-method-capi_b86b99784b4e7f27"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25183)

  **Call shape [`glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25183):**

  ```lm2
  image.gpu\sdl\glMatrixMult3x3fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11092) · [LMX adapter: image.lm2:25152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25152) · [gl.xml:17869](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17869)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b30e3b9b759da3e).

  <a id="reading-method-capi_9b30e3b9b759da3e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25189)

  **Call shape [`glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25189):**

  ```lm2
  image.gpu\sdl\glMatrixMultTranspose3x3fNV(input_matrixMode input_m)
  ```

  Source: [SDL_opengl_glext.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11093) · [LMX adapter: image.lm2:25152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25152) · [gl.xml:17874](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f934e64ea2295729).

  <a id="reading-method-capi_f934e64ea2295729"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L24947)

  **Call shape [`glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L24947):**

  ```lm2
  image.gpu\sdl\glMatrixMultTransposedEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7456) · [LMX adapter: image.lm2:24928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24928) · [gl.xml:17879](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17879)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1743660f19348c8).

  <a id="reading-method-capi_b1743660f19348c8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L25212)

  **Call shape [`glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L25212):**

  ```lm2
  image.gpu\sdl\glMatrixMultTransposefEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7455) · [LMX adapter: image.lm2:25193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25193) · [gl.xml:17884](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17884)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1af185071ad5ac20).

  <a id="reading-method-capi_1af185071ad5ac20"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixMultdEXT`](../../docs/core_catalog/bindings/image.lm2#L24953)

  **Call shape [`glMatrixMultdEXT`](../../docs/core_catalog/bindings/image.lm2#L24953):**

  ```lm2
  image.gpu\sdl\glMatrixMultdEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7358) · [LMX adapter: image.lm2:24928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24928) · [gl.xml:17889](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17889)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_173af8ad726e9e85).

  <a id="reading-method-capi_173af8ad726e9e85"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixMultfEXT`](../../docs/core_catalog/bindings/image.lm2#L25218)

  **Call shape [`glMatrixMultfEXT`](../../docs/core_catalog/bindings/image.lm2#L25218):**

  ```lm2
  image.gpu\sdl\glMatrixMultfEXT(input_mode input_m)
  ```

  Source: [SDL_opengl_glext.h:7357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7357) · [LMX adapter: image.lm2:25193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25193) · [gl.xml:17894](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17894)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5049ff2d685e65cc).

  <a id="reading-method-capi_5049ff2d685e65cc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixOrthoEXT`](../../docs/core_catalog/bindings/image.lm2#L12660)

  **Call shape [`glMatrixOrthoEXT`](../../docs/core_catalog/bindings/image.lm2#L12660):**

  ```lm2
  image.gpu\sdl\glMatrixOrthoEXT(input_mode input_left input_right input_bottom input_top input_zNear input_zFar)
  ```

  Source: [SDL_opengl_glext.h:7367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7367) · [LMX adapter: image.lm2:12637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12637) · [gl.xml:17899](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17899)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7586cd2476c0ba02).

  <a id="reading-method-capi_7586cd2476c0ba02"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixPopEXT`](../../docs/core_catalog/bindings/image.lm2#L5753)

  **Call shape [`glMatrixPopEXT`](../../docs/core_catalog/bindings/image.lm2#L5753):**

  ```lm2
  image.gpu\sdl\glMatrixPopEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:7368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7368) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5727) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_654c1277979658b4).

  <a id="reading-method-capi_654c1277979658b4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixPushEXT`](../../docs/core_catalog/bindings/image.lm2#L5758)

  **Call shape [`glMatrixPushEXT`](../../docs/core_catalog/bindings/image.lm2#L5758):**

  ```lm2
  image.gpu\sdl\glMatrixPushEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:7369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7369) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5727) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef3b38e471f53ed4).

  <a id="reading-method-capi_ef3b38e471f53ed4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixRotatedEXT`](../../docs/core_catalog/bindings/image.lm2#L12583)

  **Call shape [`glMatrixRotatedEXT`](../../docs/core_catalog/bindings/image.lm2#L12583):**

  ```lm2
  image.gpu\sdl\glMatrixRotatedEXT(input_mode input_angle input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7361) · [LMX adapter: image.lm2:12573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12573) · [gl.xml:17917](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17917)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_450a6c12ccdac47f).

  <a id="reading-method-capi_450a6c12ccdac47f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixRotatefEXT`](../../docs/core_catalog/bindings/image.lm2#L17889)

  **Call shape [`glMatrixRotatefEXT`](../../docs/core_catalog/bindings/image.lm2#L17889):**

  ```lm2
  image.gpu\sdl\glMatrixRotatefEXT(input_mode input_angle input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7360) · [LMX adapter: image.lm2:17879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17879) · [gl.xml:17925](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17925)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa144613950d2b74).

  <a id="reading-method-capi_fa144613950d2b74"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixScaledEXT`](../../docs/core_catalog/bindings/image.lm2#L12503)

  **Call shape [`glMatrixScaledEXT`](../../docs/core_catalog/bindings/image.lm2#L12503):**

  ```lm2
  image.gpu\sdl\glMatrixScaledEXT(input_mode input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7363) · [LMX adapter: image.lm2:12494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12494) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c905a455e4054eb).

  <a id="reading-method-capi_7c905a455e4054eb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixScalefEXT`](../../docs/core_catalog/bindings/image.lm2#L17809)

  **Call shape [`glMatrixScalefEXT`](../../docs/core_catalog/bindings/image.lm2#L17809):**

  ```lm2
  image.gpu\sdl\glMatrixScalefEXT(input_mode input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7362) · [LMX adapter: image.lm2:17800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17800) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2b40cd1ad74f76b).

  <a id="reading-method-capi_c2b40cd1ad74f76b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/image.lm2#L12511)

  **Call shape [`glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/image.lm2#L12511):**

  ```lm2
  image.gpu\sdl\glMatrixTranslatedEXT(input_mode input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7365) · [LMX adapter: image.lm2:12494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12494) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40518710624739d2).

  <a id="reading-method-capi_40518710624739d2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/image.lm2#L17817)

  **Call shape [`glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/image.lm2#L17817):**

  ```lm2
  image.gpu\sdl\glMatrixTranslatefEXT(input_mode input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7364) · [LMX adapter: image.lm2:17800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17800) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7099ebf98e674113).

  <a id="reading-method-capi_7099ebf98e674113"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultMatrixd`](../../docs/core_catalog/bindings/image.lm2#L46944)

  **Call shape [`glMultMatrixd`](../../docs/core_catalog/bindings/image.lm2#L46944):**

  ```lm2
  image.gpu\sdl\glMultMatrixd(input_m)
  ```

  Source: [SDL_opengl.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-927) · [LMX adapter: image.lm2:46932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46932) · [glMultMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab110b82618623d8).

  <a id="reading-method-capi_ab110b82618623d8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultMatrixf`](../../docs/core_catalog/bindings/image.lm2#L47329)

  **Call shape [`glMultMatrixf`](../../docs/core_catalog/bindings/image.lm2#L47329):**

  ```lm2
  image.gpu\sdl\glMultMatrixf(input_m)
  ```

  Source: [SDL_opengl.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-928) · [LMX adapter: image.lm2:47317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47317) · [glMultMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b220b16a5021bee4).

  <a id="reading-method-capi_b220b16a5021bee4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47236)

  **Call shape [`glMultMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47236):**

  ```lm2
  image.gpu\sdl\glMultMatrixxOES(input_m)
  ```

  Source: [SDL_opengl_glext.h:5546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5546) · [LMX adapter: image.lm2:47221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47221) · [gl.xml:18036](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18036)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51bf0aecbb7b77fb).

  <a id="reading-method-capi_51bf0aecbb7b77fb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10095)

  **Call shape [`glMultTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10095):**

  ```lm2
  image.gpu\sdl\glMultTransposeMatrixd(input_m)
  ```

  Source: [SDL_opengl.h:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2796) · [LMX adapter: image.lm2:10083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10083) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c59bf0e175e4e42).

  <a id="reading-method-capi_8c59bf0e175e4e42"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L46928)

  **Call shape [`glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L46928):**

  ```lm2
  image.gpu\sdl\glMultTransposeMatrixdARB(input_m)
  ```

  Source: [SDL_opengl_glext.h:4901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4901) · [LMX adapter: image.lm2:46916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46916) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40bc02e251781a05).

  <a id="reading-method-capi_40bc02e251781a05"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10112)

  **Call shape [`glMultTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10112):**

  ```lm2
  image.gpu\sdl\glMultTransposeMatrixf(input_m)
  ```

  Source: [SDL_opengl.h:2798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2798) · [LMX adapter: image.lm2:10100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10100) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21797f4b6f035bc8).

  <a id="reading-method-capi_21797f4b6f035bc8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L47313)

  **Call shape [`glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L47313):**

  ```lm2
  image.gpu\sdl\glMultTransposeMatrixfARB(input_m)
  ```

  Source: [SDL_opengl_glext.h:4900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4900) · [LMX adapter: image.lm2:47301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47301) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dcca8edbc01055a).

  <a id="reading-method-capi_9dcca8edbc01055a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47241)

  **Call shape [`glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47241):**

  ```lm2
  image.gpu\sdl\glMultTransposeMatrixxOES(input_m)
  ```

  Source: [SDL_opengl_glext.h:5589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5589) · [LMX adapter: image.lm2:47221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47221) · [gl.xml:18058](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18058)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbf5c53d0e13982a).

  <a id="reading-method-capi_cbf5c53d0e13982a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPopMatrix`](../../docs/core_catalog/bindings/image.lm2#L46235)

  **Call shape [`glPopMatrix`](../../docs/core_catalog/bindings/image.lm2#L46235):**

  ```lm2
  image.gpu\sdl\glPopMatrix()
  ```

  Source: [SDL_opengl.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-920) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2adb746e2a86885).

  <a id="reading-method-capi_f2adb746e2a86885"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPushMatrix`](../../docs/core_catalog/bindings/image.lm2#L46245)

  **Call shape [`glPushMatrix`](../../docs/core_catalog/bindings/image.lm2#L46245):**

  ```lm2
  image.gpu\sdl\glPushMatrix()
  ```

  Source: [SDL_opengl.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-918) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c56b506bf5f4d16e).

  <a id="reading-method-capi_c56b506bf5f4d16e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTrackMatrixNV`](../../docs/core_catalog/bindings/image.lm2#L22705)

  **Call shape [`glTrackMatrixNV`](../../docs/core_catalog/bindings/image.lm2#L22705):**

  ```lm2
  image.gpu\sdl\glTrackMatrixNV(input_target input_address input_matrix input_transform)
  ```

  Source: [SDL_opengl_glext.h:12105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12105) · [LMX adapter: image.lm2:22695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22695) · [gl.xml:25680](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25680)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f40730b0ef504cb).

  <a id="reading-method-capi_6f40730b0ef504cb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_load_identity`](../../docs/core_catalog/bindings/image.lm2#L56371)

  **Call shape [`sgl_load_identity`](../../docs/core_catalog/bindings/image.lm2#L56371):**

  ```lm2
  image.gpu\sokol\sgl_load_identity()
  ```

  **Implementation in header:** [sokol_gl.h:4352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4352) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-882) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e6ea5810975c532d).

  <a id="reading-method-capi_e6ea5810975c532d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_load_matrix`](../../docs/core_catalog/bindings/image.lm2#L54155)

  **Call shape [`sgl_load_matrix`](../../docs/core_catalog/bindings/image.lm2#L54155):**

  ```lm2
  image.gpu\sokol\sgl_load_matrix(input_m)
  ```

  **Implementation in header:** [sokol_gl.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4362) · [LMX adapter: image.lm2:54151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54151)

  Source: [sokol_gl.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-883) · [LMX adapter: image.lm2:54151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54151)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_114204db07b44085).

  <a id="reading-method-capi_114204db07b44085"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L54160)

  **Call shape [`sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L54160):**

  ```lm2
  image.gpu\sokol\sgl_load_transpose_matrix(input_m)
  ```

  **Implementation in header:** [sokol_gl.h:4372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4372) · [LMX adapter: image.lm2:54151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54151)

  Source: [sokol_gl.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-884) · [LMX adapter: image.lm2:54151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54151)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_52ab74fe47b08481).

  <a id="reading-method-capi_52ab74fe47b08481"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/image.lm2#L56377)

  matrix stack functions

  **Call shape [`sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/image.lm2#L56377):**

  ```lm2
  image.gpu\sokol\sgl_matrix_mode_modelview()
  ```

  **Implementation in header:** [sokol_gl.h:4328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4328) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-878) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185) · [sokol_gl.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-879) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f2c03cdfe2596e14).

  <a id="reading-method-capi_f2c03cdfe2596e14"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/image.lm2#L56382)

  **Call shape [`sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/image.lm2#L56382):**

  ```lm2
  image.gpu\sokol\sgl_matrix_mode_projection()
  ```

  **Implementation in header:** [sokol_gl.h:4336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4336) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-880) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_80f250092446b22c).

  <a id="reading-method-capi_80f250092446b22c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_mult_matrix`](../../docs/core_catalog/bindings/image.lm2#L54165)

  **Call shape [`sgl_mult_matrix`](../../docs/core_catalog/bindings/image.lm2#L54165):**

  ```lm2
  image.gpu\sokol\sgl_mult_matrix(input_m)
  ```

  **Implementation in header:** [sokol_gl.h:4382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4382) · [LMX adapter: image.lm2:54151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54151)

  Source: [sokol_gl.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-885) · [LMX adapter: image.lm2:54151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54151)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1390ad21c9340cb8).

  <a id="reading-method-capi_1390ad21c9340cb8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L54170)

  **Call shape [`sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L54170):**

  ```lm2
  image.gpu\sokol\sgl_mult_transpose_matrix(input_m)
  ```

  **Implementation in header:** [sokol_gl.h:4393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4393) · [LMX adapter: image.lm2:54151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54151)

  Source: [sokol_gl.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-886) · [LMX adapter: image.lm2:54151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54151)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e4783de7923e0a49).

  <a id="reading-method-capi_e4783de7923e0a49"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_pop_matrix`](../../docs/core_catalog/bindings/image.lm2#L56392)

  **Call shape [`sgl_pop_matrix`](../../docs/core_catalog/bindings/image.lm2#L56392):**

  ```lm2
  image.gpu\sokol\sgl_pop_matrix()
  ```

  **Implementation in header:** [sokol_gl.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4494) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-895) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ab7cd9c4a2056b1a).

  <a id="reading-method-capi_ab7cd9c4a2056b1a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_push_matrix`](../../docs/core_catalog/bindings/image.lm2#L56402)

  **Call shape [`sgl_push_matrix`](../../docs/core_catalog/bindings/image.lm2#L56402):**

  ```lm2
  image.gpu\sokol\sgl_push_matrix()
  ```

  **Implementation in header:** [sokol_gl.h:4475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4475) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-894) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5107f3af15bbc6e2).

  <a id="reading-method-capi_5107f3af15bbc6e2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glQueryMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L43320)

  **Call shape [`glQueryMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L43320):**

  ```lm2
  image.gpu\sdl\glQueryMatrixxOES(input_mantissa input_exponent)
  ```

  Source: [SDL_opengl_glext.h:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5635) · [LMX adapter: image.lm2:43313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43313) · [gl.xml:22138](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5b41173fa916076).

  <a id="reading-method-capi_d5b41173fa916076"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-transforms-projection"></a>
### Projection and coordinate transforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `l`, `r`, `b`, `t` | Left/right and bottom/top projection-volume boundaries. |
| `near_val`, `far_val`, `z_near`, `z_far`, `n`, `f` | Near and far clipping planes. |
| `fov_y`, `aspect` | Vertical field of view and viewport width/height ratio. sgl_perspective uses radians. |
| `angle`, `angle_rad`, `x`, `y`, `z` | Rotation angle/axis, or translation/scale components. angle_rad is radians; glRotate takes degrees. |

- [`image.gpu\glFrustum`](../../docs/core_catalog/bindings/image.lm2#L5154)

  **Call shape [`glFrustum`](../../docs/core_catalog/bindings/image.lm2#L5154):**

  ```lm2
  image.gpu\sdl\glFrustum(input_left input_right input_bottom input_top input_near_val input_far_val)
  ```

  Source: [SDL_opengl.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-911) · [LMX adapter: image.lm2:5142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5142) · [glFrustum.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFrustum.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9347509ba1b2c7f0).

  <a id="reading-method-capi_9347509ba1b2c7f0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFrustumfOES`](../../docs/core_catalog/bindings/image.lm2#L6850)

  **Call shape [`glFrustumfOES`](../../docs/core_catalog/bindings/image.lm2#L6850):**

  ```lm2
  image.gpu\sdl\glFrustumfOES(input_l input_r input_b input_t input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:5657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5657) · [LMX adapter: image.lm2:6840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6840) · [gl.xml:12789](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12789)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9556ab7f07f056f5).

  <a id="reading-method-capi_9556ab7f07f056f5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFrustumxOES`](../../docs/core_catalog/bindings/image.lm2#L6436)

  **Call shape [`glFrustumxOES`](../../docs/core_catalog/bindings/image.lm2#L6436):**

  ```lm2
  image.gpu\sdl\glFrustumxOES(input_l input_r input_b input_t input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:5533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5533) · [LMX adapter: image.lm2:6426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6426) · [gl.xml:12808](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12808)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be6fa2e16c517a55).

  <a id="reading-method-capi_be6fa2e16c517a55"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glOrtho`](../../docs/core_catalog/bindings/image.lm2#L5166)

  **Call shape [`glOrtho`](../../docs/core_catalog/bindings/image.lm2#L5166):**

  ```lm2
  image.gpu\sdl\glOrtho(input_left input_right input_bottom input_top input_near_val input_far_val)
  ```

  Source: [SDL_opengl.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-907) · [LMX adapter: image.lm2:5142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5142) · [glOrtho.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glOrtho.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7ae7f750ef3665c).

  <a id="reading-method-capi_d7ae7f750ef3665c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glOrthofOES`](../../docs/core_catalog/bindings/image.lm2#L6860)

  **Call shape [`glOrthofOES`](../../docs/core_catalog/bindings/image.lm2#L6860):**

  ```lm2
  image.gpu\sdl\glOrthofOES(input_l input_r input_b input_t input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:5659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5659) · [LMX adapter: image.lm2:6840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6840) · [gl.xml:19959](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19959)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_582d2da20de94d6d).

  <a id="reading-method-capi_582d2da20de94d6d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glOrthoxOES`](../../docs/core_catalog/bindings/image.lm2#L6446)

  **Call shape [`glOrthoxOES`](../../docs/core_catalog/bindings/image.lm2#L6446):**

  ```lm2
  image.gpu\sdl\glOrthoxOES(input_l input_r input_b input_t input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:5549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5549) · [LMX adapter: image.lm2:6426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6426) · [gl.xml:19978](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19978)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fcbad0b99a280a6).

  <a id="reading-method-capi_4fcbad0b99a280a6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRotated`](../../docs/core_catalog/bindings/image.lm2#L5085)

  **Call shape [`glRotated`](../../docs/core_catalog/bindings/image.lm2#L5085):**

  ```lm2
  image.gpu\sdl\glRotated(input_angle input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-930) · [LMX adapter: image.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5077) · [glRotate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRotate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_037d79f0f329f1e3).

  <a id="reading-method-capi_037d79f0f329f1e3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRotatef`](../../docs/core_catalog/bindings/image.lm2#L6718)

  **Call shape [`glRotatef`](../../docs/core_catalog/bindings/image.lm2#L6718):**

  ```lm2
  image.gpu\sdl\glRotatef(input_angle input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-932) · [LMX adapter: image.lm2:6710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6710) · [glRotate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRotate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66b57e5494625f3a).

  <a id="reading-method-capi_66b57e5494625f3a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRotatexOES`](../../docs/core_catalog/bindings/image.lm2#L6394)

  **Call shape [`glRotatexOES`](../../docs/core_catalog/bindings/image.lm2#L6394):**

  ```lm2
  image.gpu\sdl\glRotatexOES(input_angle input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5553) · [LMX adapter: image.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6386) · [gl.xml:22850](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22850)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41abffb3c5d96898).

  <a id="reading-method-capi_41abffb3c5d96898"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScaled`](../../docs/core_catalog/bindings/image.lm2#L5402)

  **Call shape [`glScaled`](../../docs/core_catalog/bindings/image.lm2#L5402):**

  ```lm2
  image.gpu\sdl\glScaled(input_x input_y input_z)
  ```

  <a id="worked-capi_91dcff622fea147c"></a>
  **LMX example · `glScaled`**

  Count calls to `glScaled` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glScaled(x y z)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-935) · [LMX adapter: image.lm2:5388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5388) · [glScale.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glScale.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91dcff622fea147c).

  <a id="reading-method-capi_91dcff622fea147c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScalef`](../../docs/core_catalog/bindings/image.lm2#L7420)

  **Call shape [`glScalef`](../../docs/core_catalog/bindings/image.lm2#L7420):**

  ```lm2
  image.gpu\sdl\glScalef(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-936) · [LMX adapter: image.lm2:7406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7406) · [glScale.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glScale.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d539f82c917a6273).

  <a id="reading-method-capi_d539f82c917a6273"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glScalexOES`](../../docs/core_catalog/bindings/image.lm2#L6679)

  **Call shape [`glScalexOES`](../../docs/core_catalog/bindings/image.lm2#L6679):**

  ```lm2
  image.gpu\sdl\glScalexOES(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5554) · [LMX adapter: image.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6665)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bb30aaf0543ef61).

  <a id="reading-method-capi_0bb30aaf0543ef61"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTranslated`](../../docs/core_catalog/bindings/image.lm2#L5409)

  **Call shape [`glTranslated`](../../docs/core_catalog/bindings/image.lm2#L5409):**

  ```lm2
  image.gpu\sdl\glTranslated(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-938) · [LMX adapter: image.lm2:5388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5388) · [glTranslate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTranslate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed20c1ae7c563253).

  <a id="reading-method-capi_ed20c1ae7c563253"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTranslatef`](../../docs/core_catalog/bindings/image.lm2#L7427)

  **Call shape [`glTranslatef`](../../docs/core_catalog/bindings/image.lm2#L7427):**

  ```lm2
  image.gpu\sdl\glTranslatef(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-939) · [LMX adapter: image.lm2:7406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7406) · [glTranslate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTranslate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37e42a9992b101c3).

  <a id="reading-method-capi_37e42a9992b101c3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTranslatexOES`](../../docs/core_catalog/bindings/image.lm2#L6686)

  **Call shape [`glTranslatexOES`](../../docs/core_catalog/bindings/image.lm2#L6686):**

  ```lm2
  image.gpu\sdl\glTranslatexOES(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5559) · [LMX adapter: image.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6665)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57b028184627d62e).

  <a id="reading-method-capi_57b028184627d62e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_frustum`](../../docs/core_catalog/bindings/image.lm2#L54256)

  **Call shape [`sgl_frustum`](../../docs/core_catalog/bindings/image.lm2#L54256):**

  ```lm2
  image.gpu\sokol\sgl_frustum(input_l input_r input_b input_t input_n input_f)
  ```

  **Implementation in header:** [sokol_gl.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4435) · [LMX adapter: image.lm2:54247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54247)

  Source: [sokol_gl.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-890) · [LMX adapter: image.lm2:54247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54247)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6e054836e5104b3c).

  <a id="reading-method-capi_6e054836e5104b3c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_ortho`](../../docs/core_catalog/bindings/image.lm2#L54266)

  **Call shape [`sgl_ortho`](../../docs/core_catalog/bindings/image.lm2#L54266):**

  ```lm2
  image.gpu\sokol\sgl_ortho(input_l input_r input_b input_t input_n input_f)
  ```

  **Implementation in header:** [sokol_gl.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4445) · [LMX adapter: image.lm2:54247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54247)

  Source: [sokol_gl.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-891) · [LMX adapter: image.lm2:54247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54247)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_051856950e7a1a62).

  <a id="reading-method-capi_051856950e7a1a62"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_rotate`](../../docs/core_catalog/bindings/image.lm2#L54182)

  **Call shape [`sgl_rotate`](../../docs/core_catalog/bindings/image.lm2#L54182):**

  ```lm2
  image.gpu\sokol\sgl_rotate(input_angle_rad input_x input_y input_z)
  ```

  **Implementation in header:** [sokol_gl.h:4405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4405) · [LMX adapter: image.lm2:54175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54175)

  Source: [sokol_gl.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-887) · [LMX adapter: image.lm2:54175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54175) · [sokol_gl.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-887) · [LMX adapter: image.lm2:54175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54175)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b373d66068341da0).

  <a id="reading-method-capi_b373d66068341da0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_scale`](../../docs/core_catalog/bindings/image.lm2#L54469)

  **Call shape [`sgl_scale`](../../docs/core_catalog/bindings/image.lm2#L54469):**

  ```lm2
  image.gpu\sokol\sgl_scale(input_x input_y input_z)
  ```

  **Implementation in header:** [sokol_gl.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4415) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54463)

  Source: [sokol_gl.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-888) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54463) · [sokol_gl.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-888) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54463)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f57fcb274e8f8044).

  <a id="reading-method-capi_f57fcb274e8f8044"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_translate`](../../docs/core_catalog/bindings/image.lm2#L54476)

  **Call shape [`sgl_translate`](../../docs/core_catalog/bindings/image.lm2#L54476):**

  ```lm2
  image.gpu\sokol\sgl_translate(input_x input_y input_z)
  ```

  **Implementation in header:** [sokol_gl.h:4425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4425) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54463)

  Source: [sokol_gl.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-889) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54463) · [sokol_gl.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-889) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54463)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_76b55558e06d95e2).

  <a id="reading-method-capi_76b55558e06d95e2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_perspective`](../../docs/core_catalog/bindings/image.lm2#L54243)

  **Call shape [`sgl_perspective`](../../docs/core_catalog/bindings/image.lm2#L54243):**

  ```lm2
  image.gpu\sokol\sgl_perspective(input_fov_y input_aspect input_z_near input_z_far)
  ```

  **Implementation in header:** [sokol_gl.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4455) · [LMX adapter: image.lm2:54236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54236)

  Source: [sokol_gl.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-892) · [LMX adapter: image.lm2:54236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54236) · [sokol_gl.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-892) · [LMX adapter: image.lm2:54236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54236)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c46cb4ddf352ce7a).

  <a id="reading-method-capi_c46cb4ddf352ce7a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-transforms-raster-position"></a>
### Raster-data position

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Raster position as components or an array. RasterPos applies current matrices; WindowPos specifies window coordinates directly. |

- [`image.gpu\glRasterPos2d`](../../docs/core_catalog/bindings/image.lm2#L5351)

  **Call shape [`glRasterPos2d`](../../docs/core_catalog/bindings/image.lm2#L5351):**

  ```lm2
  image.gpu\sdl\glRasterPos2d(input_x input_y)
  ```

  Source: [SDL_opengl.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1116) · [LMX adapter: image.lm2:5345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5345) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57135c5021e73743).

  <a id="reading-method-capi_57135c5021e73743"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos2dv`](../../docs/core_catalog/bindings/image.lm2#L47063)

  **Call shape [`glRasterPos2dv`](../../docs/core_catalog/bindings/image.lm2#L47063):**

  ```lm2
  image.gpu\sdl\glRasterPos2dv(input_v)
  ```

  <a id="worked-capi_db2d3fecf672ce7c"></a>
  **LMX example · `glRasterPos2dv`**

  Count calls to `glRasterPos2dv` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glRasterPos2dv(v)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1131) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47039) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db2d3fecf672ce7c).

  <a id="reading-method-capi_db2d3fecf672ce7c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos2f`](../../docs/core_catalog/bindings/image.lm2#L7369)

  **Call shape [`glRasterPos2f`](../../docs/core_catalog/bindings/image.lm2#L7369):**

  ```lm2
  image.gpu\sdl\glRasterPos2f(input_x input_y)
  ```

  Source: [SDL_opengl.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1117) · [LMX adapter: image.lm2:7363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7363) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0068f932eb6330e8).

  <a id="reading-method-capi_0068f932eb6330e8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos2fv`](../../docs/core_catalog/bindings/image.lm2#L47516)

  **Call shape [`glRasterPos2fv`](../../docs/core_catalog/bindings/image.lm2#L47516):**

  ```lm2
  image.gpu\sdl\glRasterPos2fv(input_v)
  ```

  Source: [SDL_opengl.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1132) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47492) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c7854fc84cfef5b).

  <a id="reading-method-capi_6c7854fc84cfef5b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos2i`](../../docs/core_catalog/bindings/image.lm2#L8022)

  **Call shape [`glRasterPos2i`](../../docs/core_catalog/bindings/image.lm2#L8022):**

  ```lm2
  image.gpu\sdl\glRasterPos2i(input_x input_y)
  ```

  Source: [SDL_opengl.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1118) · [LMX adapter: image.lm2:8016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8016) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90ba56476e154b1e).

  <a id="reading-method-capi_90ba56476e154b1e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos2iv`](../../docs/core_catalog/bindings/image.lm2#L47771)

  **Call shape [`glRasterPos2iv`](../../docs/core_catalog/bindings/image.lm2#L47771):**

  ```lm2
  image.gpu\sdl\glRasterPos2iv(input_v)
  ```

  Source: [SDL_opengl.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1133) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47747) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66d5ad4f62d128c5).

  <a id="reading-method-capi_66d5ad4f62d128c5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos2s`](../../docs/core_catalog/bindings/image.lm2#L8322)

  **Call shape [`glRasterPos2s`](../../docs/core_catalog/bindings/image.lm2#L8322):**

  ```lm2
  image.gpu\sdl\glRasterPos2s(input_x input_y)
  ```

  Source: [SDL_opengl.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1119) · [LMX adapter: image.lm2:8316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8316) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_929eb8fc947c617a).

  <a id="reading-method-capi_929eb8fc947c617a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos2sv`](../../docs/core_catalog/bindings/image.lm2#L47939)

  **Call shape [`glRasterPos2sv`](../../docs/core_catalog/bindings/image.lm2#L47939):**

  ```lm2
  image.gpu\sdl\glRasterPos2sv(input_v)
  ```

  Source: [SDL_opengl.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1134) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47915) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7142213d24d27030).

  <a id="reading-method-capi_7142213d24d27030"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos2xOES`](../../docs/core_catalog/bindings/image.lm2#L6655)

  **Call shape [`glRasterPos2xOES`](../../docs/core_catalog/bindings/image.lm2#L6655):**

  ```lm2
  image.gpu\sdl\glRasterPos2xOES(input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5604) · [LMX adapter: image.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6649)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0efa136192d18fa1).

  <a id="reading-method-capi_0efa136192d18fa1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47167)

  **Call shape [`glRasterPos2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47167):**

  ```lm2
  image.gpu\sdl\glRasterPos2xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5605) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47145) · [gl.xml:22211](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22211)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d40fa24979b19c88).

  <a id="reading-method-capi_d40fa24979b19c88"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos3d`](../../docs/core_catalog/bindings/image.lm2#L5395)

  **Call shape [`glRasterPos3d`](../../docs/core_catalog/bindings/image.lm2#L5395):**

  ```lm2
  image.gpu\sdl\glRasterPos3d(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1121) · [LMX adapter: image.lm2:5388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5388) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7f8cab4b09448bf).

  <a id="reading-method-capi_f7f8cab4b09448bf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos3dv`](../../docs/core_catalog/bindings/image.lm2#L47069)

  **Call shape [`glRasterPos3dv`](../../docs/core_catalog/bindings/image.lm2#L47069):**

  ```lm2
  image.gpu\sdl\glRasterPos3dv(input_v)
  ```

  Source: [SDL_opengl.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1136) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47039) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_601984ca69d1b677).

  <a id="reading-method-capi_601984ca69d1b677"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos3f`](../../docs/core_catalog/bindings/image.lm2#L7413)

  **Call shape [`glRasterPos3f`](../../docs/core_catalog/bindings/image.lm2#L7413):**

  ```lm2
  image.gpu\sdl\glRasterPos3f(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1122) · [LMX adapter: image.lm2:7406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7406) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fef497fc9e2f6483).

  <a id="reading-method-capi_fef497fc9e2f6483"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos3fv`](../../docs/core_catalog/bindings/image.lm2#L47522)

  **Call shape [`glRasterPos3fv`](../../docs/core_catalog/bindings/image.lm2#L47522):**

  ```lm2
  image.gpu\sdl\glRasterPos3fv(input_v)
  ```

  Source: [SDL_opengl.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1137) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47492) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b26866dc3eb243ef).

  <a id="reading-method-capi_b26866dc3eb243ef"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos3i`](../../docs/core_catalog/bindings/image.lm2#L8066)

  **Call shape [`glRasterPos3i`](../../docs/core_catalog/bindings/image.lm2#L8066):**

  ```lm2
  image.gpu\sdl\glRasterPos3i(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1123) · [LMX adapter: image.lm2:8059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8059) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11b741d489d00fe3).

  <a id="reading-method-capi_11b741d489d00fe3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos3iv`](../../docs/core_catalog/bindings/image.lm2#L47777)

  **Call shape [`glRasterPos3iv`](../../docs/core_catalog/bindings/image.lm2#L47777):**

  ```lm2
  image.gpu\sdl\glRasterPos3iv(input_v)
  ```

  Source: [SDL_opengl.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1138) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47747) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df92b39f5106b15a).

  <a id="reading-method-capi_df92b39f5106b15a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos3s`](../../docs/core_catalog/bindings/image.lm2#L8366)

  **Call shape [`glRasterPos3s`](../../docs/core_catalog/bindings/image.lm2#L8366):**

  ```lm2
  image.gpu\sdl\glRasterPos3s(input_x input_y input_z)
  ```

  Source: [SDL_opengl.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1124) · [LMX adapter: image.lm2:8359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8359) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55811f7fde16d376).

  <a id="reading-method-capi_55811f7fde16d376"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos3sv`](../../docs/core_catalog/bindings/image.lm2#L47945)

  **Call shape [`glRasterPos3sv`](../../docs/core_catalog/bindings/image.lm2#L47945):**

  ```lm2
  image.gpu\sdl\glRasterPos3sv(input_v)
  ```

  Source: [SDL_opengl.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1139) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47915) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ee09ce7e3ce85d5).

  <a id="reading-method-capi_2ee09ce7e3ce85d5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos3xOES`](../../docs/core_catalog/bindings/image.lm2#L6672)

  **Call shape [`glRasterPos3xOES`](../../docs/core_catalog/bindings/image.lm2#L6672):**

  ```lm2
  image.gpu\sdl\glRasterPos3xOES(input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5606) · [LMX adapter: image.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6665)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5517e3b722dd1ee1).

  <a id="reading-method-capi_5517e3b722dd1ee1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47173)

  **Call shape [`glRasterPos3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47173):**

  ```lm2
  image.gpu\sdl\glRasterPos3xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5607) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47145) · [gl.xml:22269](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5b602ff09e0ab2b).

  <a id="reading-method-capi_f5b602ff09e0ab2b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos4d`](../../docs/core_catalog/bindings/image.lm2#L5443)

  **Call shape [`glRasterPos4d`](../../docs/core_catalog/bindings/image.lm2#L5443):**

  ```lm2
  image.gpu\sdl\glRasterPos4d(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1126) · [LMX adapter: image.lm2:5435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5435) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4ea488cfc1bc8d9).

  <a id="reading-method-capi_a4ea488cfc1bc8d9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos4dv`](../../docs/core_catalog/bindings/image.lm2#L47075)

  **Call shape [`glRasterPos4dv`](../../docs/core_catalog/bindings/image.lm2#L47075):**

  ```lm2
  image.gpu\sdl\glRasterPos4dv(input_v)
  ```

  Source: [SDL_opengl.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1141) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47039) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68ac8419540a2598).

  <a id="reading-method-capi_68ac8419540a2598"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos4f`](../../docs/core_catalog/bindings/image.lm2#L7461)

  **Call shape [`glRasterPos4f`](../../docs/core_catalog/bindings/image.lm2#L7461):**

  ```lm2
  image.gpu\sdl\glRasterPos4f(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1127) · [LMX adapter: image.lm2:7453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7453) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_776996f869b3aa00).

  <a id="reading-method-capi_776996f869b3aa00"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos4fv`](../../docs/core_catalog/bindings/image.lm2#L47528)

  **Call shape [`glRasterPos4fv`](../../docs/core_catalog/bindings/image.lm2#L47528):**

  ```lm2
  image.gpu\sdl\glRasterPos4fv(input_v)
  ```

  Source: [SDL_opengl.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1142) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47492) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d48c6d4b36423661).

  <a id="reading-method-capi_d48c6d4b36423661"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos4i`](../../docs/core_catalog/bindings/image.lm2#L8100)

  **Call shape [`glRasterPos4i`](../../docs/core_catalog/bindings/image.lm2#L8100):**

  ```lm2
  image.gpu\sdl\glRasterPos4i(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1128) · [LMX adapter: image.lm2:8092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8092) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b71febdf54a592f5).

  <a id="reading-method-capi_b71febdf54a592f5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos4iv`](../../docs/core_catalog/bindings/image.lm2#L47783)

  **Call shape [`glRasterPos4iv`](../../docs/core_catalog/bindings/image.lm2#L47783):**

  ```lm2
  image.gpu\sdl\glRasterPos4iv(input_v)
  ```

  Source: [SDL_opengl.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1143) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47747) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_134675e96679f259).

  <a id="reading-method-capi_134675e96679f259"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos4s`](../../docs/core_catalog/bindings/image.lm2#L8400)

  **Call shape [`glRasterPos4s`](../../docs/core_catalog/bindings/image.lm2#L8400):**

  ```lm2
  image.gpu\sdl\glRasterPos4s(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1129) · [LMX adapter: image.lm2:8392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8392) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4244e1895fde2cad).

  <a id="reading-method-capi_4244e1895fde2cad"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos4sv`](../../docs/core_catalog/bindings/image.lm2#L47951)

  **Call shape [`glRasterPos4sv`](../../docs/core_catalog/bindings/image.lm2#L47951):**

  ```lm2
  image.gpu\sdl\glRasterPos4sv(input_v)
  ```

  Source: [SDL_opengl.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1144) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47915) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2eab46f86171edf0).

  <a id="reading-method-capi_2eab46f86171edf0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos4xOES`](../../docs/core_catalog/bindings/image.lm2#L6705)

  **Call shape [`glRasterPos4xOES`](../../docs/core_catalog/bindings/image.lm2#L6705):**

  ```lm2
  image.gpu\sdl\glRasterPos4xOES(input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5608) · [LMX adapter: image.lm2:6697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6697) · [gl.xml:22325](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22325)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5cc8b78847603067).

  <a id="reading-method-capi_5cc8b78847603067"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRasterPos4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47179)

  **Call shape [`glRasterPos4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47179):**

  ```lm2
  image.gpu\sdl\glRasterPos4xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5609) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47145) · [gl.xml:22332](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aadf8e95f34db28c).

  <a id="reading-method-capi_aadf8e95f34db28c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-transforms-camera"></a>
### Camera, angles and aspect-fit regions

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `eye_x`, `eye_y`, `eye_z`, `center_x`, `center_y`, `center_z`, `up_x`, `up_y`, `up_z` | Camera position, look-at point and up vector for a view matrix. |
| `deg`, `rad` | Angle to convert between degrees and radians. |
| `width`, `height`, `desc` | Source dimensions and fit-to-target settings. |

- [`image.gpu\sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L54275)

  **Call shape [`sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L54275):**

  ```lm2
  image.gpu\sokol\sgl_deg(input_rad)
  ```

  <a id="worked-capi_1b1e43f67d853d6d"></a>
  **LMX example · `sgl_deg`**

  Convert a camera’s half-turn to degrees.

  ```lm2
  float:
      radians := 3.14159265, degrees := image.gpu\sokol\sgl_deg(radians)
  ```

  A half-turn gives 180°.

  **Implementation in header:** [sokol_gl.h:3735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3735) · [LMX adapter: image.lm2:54270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54270)

  Source: [sokol_gl.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-835) · [LMX adapter: image.lm2:54270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54270) · [sokol_gl.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-835) · [LMX adapter: image.lm2:54270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54270)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1b1e43f67d853d6d).

  <a id="reading-method-capi_1b1e43f67d853d6d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L54232)

  **Call shape [`sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L54232):**

  ```lm2
  image.gpu\sokol\sgl_lookat(input_eye_x input_eye_y input_eye_z input_center_x input_center_y input_center_z input_up_x input_up_y input_up_z)
  ```

  **Implementation in header:** [sokol_gl.h:4465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4465) · [LMX adapter: image.lm2:54220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54220)

  Source: [sokol_gl.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-893) · [LMX adapter: image.lm2:54220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54220) · [sokol_gl.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-893) · [LMX adapter: image.lm2:54220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54220)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_60f40314cb1fe33a).

  <a id="reading-method-capi_60f40314cb1fe33a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L54191)

  **Call shape [`sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L54191):**

  ```lm2
  image.gpu\sokol\sgl_rad(input_deg)
  ```

  **Implementation in header:** [sokol_gl.h:3731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3731) · [LMX adapter: image.lm2:54186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54186)

  Source: [sokol_gl.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-834) · [LMX adapter: image.lm2:54186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54186) · [sokol_gl.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-834) · [LMX adapter: image.lm2:54186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54186)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4faca2e3f5517be9).

  <a id="reading-method-capi_4faca2e3f5517be9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L55004)

  compute viewport for 'letterboxing' fixed-aspect content in a variable-aspect framebuffer

  **Call shape [`slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L55004):**

  ```lm2
  image.gpu\sokol\slbx_letterbox(input_width input_height input_desc)
  ```

  **Implementation in header:** [sokol_letterbox.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=en#line-198) · [LMX adapter: image.lm2:54994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54994)

  Source: [sokol_letterbox.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=en#line-173) · [LMX adapter: image.lm2:54994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54994) · [sokol_letterbox.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=en#line-174) · [LMX adapter: image.lm2:54994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54994)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ae8f8b92a0a336f2).

  <a id="reading-method-capi_ae8f8b92a0a336f2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
