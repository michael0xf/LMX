# Color, depth and raster state — 2

Color, depth and raster state — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54962) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2661) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-raster-state"></a>
## Color, depth and raster state

Raster state determines which fragments pass the tests and how their color reaches the result. Color, blending, depth and stencil settings work with the selected geometry and render target.

<a id="family-raster-state-depth"></a>
### Depth and stencil

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `func`, `frontfunc`, `backfunc`, `face` | Depth/stencil comparison function and primitive face. frontfunc/backfunc sets separate face tests. |
| `ref`, `mask` | Stencil reference and mask of compared or writable bits. |
| `sfail`, `dpfail`, `dppass`, `fail`, `zfail`, `zpass` | Stencil actions on stencil-test failure, depth-test failure and success of both tests. |
| `value`, `stencilClearTag`, `stencilTagBits` | Depth/stencil clear value, or clear-extension tag and its bit count. |

- [`image\gpu\glStencilClearTagEXT`](../../docs/core_catalog/bindings/image.lm2#L29173)

  **Call shape [`glStencilClearTagEXT`](../../docs/core_catalog/bindings/image.lm2#L29173):**

  ```lm2
  image\gpu\sdl\glStencilClearTagEXT(input_stencilTagBits input_stencilClearTag)
  ```

  Source: [SDL_opengl_glext.h:8555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8555) · [LMX adapter: image.lm2:29166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29166) · [gl.xml:23604](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_349acff02622c621).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilFunc`](../../docs/core_catalog/bindings/image.lm2#L20570)

  Stenciling

  **Call shape [`glStencilFunc`](../../docs/core_catalog/bindings/image.lm2#L20570):**

  ```lm2
  image\gpu\sdl\glStencilFunc(input_func input_ref input_mask)
  ```

  Source: [SDL_opengl.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1267) · [LMX adapter: image.lm2:20557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20557) · [SDL_opengl.h:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1271) · [LMX adapter: image.lm2:20557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20557)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcedef29b0bbc262).

  **Further reading:** [DevDocs: glStencilFunc](https://devdocs.io/opengl~4/glstencilfunc.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L15239)

  **Call shape [`glStencilFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L15239):**

  ```lm2
  image\gpu\sdl\glStencilFuncSeparate(input_face input_func input_ref input_mask)
  ```

  Source: [SDL_opengl_glext.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1043) · [LMX adapter: image.lm2:15225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15225) · [glStencilFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilFuncSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b506428b3421efce).

  **Further reading:** [DevDocs: glStencilFuncSeparate](https://devdocs.io/opengl~4/glstencilfuncseparate.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilFuncSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L15253)

  **Call shape [`glStencilFuncSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L15253):**

  ```lm2
  image\gpu\sdl\glStencilFuncSeparateATI(input_frontfunc input_backfunc input_ref input_mask)
  ```

  Source: [SDL_opengl_glext.h:6573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6573) · [LMX adapter: image.lm2:15243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15243) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_634ee5458463a777).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilMask`](../../docs/core_catalog/bindings/image.lm2#L8728)

  **Call shape [`glStencilMask`](../../docs/core_catalog/bindings/image.lm2#L8728):**

  ```lm2
  image\gpu\sdl\glStencilMask(input_mask)
  ```

  Source: [SDL_opengl.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1273) · [LMX adapter: image.lm2:8716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8716) · [glStencilMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilMask.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ba503513477260f).

  **Further reading:** [DevDocs: glStencilMask](https://devdocs.io/opengl~4/glstencilmask.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilMaskSeparate`](../../docs/core_catalog/bindings/image.lm2#L22673)

  **Call shape [`glStencilMaskSeparate`](../../docs/core_catalog/bindings/image.lm2#L22673):**

  ```lm2
  image\gpu\sdl\glStencilMaskSeparate(input_face input_mask)
  ```

  <a id="worked-capi_a0963318e37df099"></a>
  **LMX example · `glStencilMaskSeparate`**

  Count calls to `glStencilMaskSeparate` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glStencilMaskSeparate(face mask)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1044) · [LMX adapter: image.lm2:22664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22664) · [glStencilMaskSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilMaskSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0963318e37df099).

  **Further reading:** [DevDocs: glStencilMaskSeparate](https://devdocs.io/opengl~4/glstencilmaskseparate.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilOp`](../../docs/core_catalog/bindings/image.lm2#L4927)

  **Call shape [`glStencilOp`](../../docs/core_catalog/bindings/image.lm2#L4927):**

  ```lm2
  image\gpu\sdl\glStencilOp(input_fail input_zfail input_zpass)
  ```

  Source: [SDL_opengl.h:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1275) · [LMX adapter: image.lm2:4915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4915) · [glStencilOp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilOp.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_215cd45de4aa08da).

  **Further reading:** [DevDocs: glStencilOp](https://devdocs.io/opengl~4/glstencilop.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilOpSeparate`](../../docs/core_catalog/bindings/image.lm2#L4878)

  **Call shape [`glStencilOpSeparate`](../../docs/core_catalog/bindings/image.lm2#L4878):**

  ```lm2
  image\gpu\sdl\glStencilOpSeparate(input_face input_sfail input_dpfail input_dppass)
  ```

  Source: [SDL_opengl_glext.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1042) · [LMX adapter: image.lm2:4864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4864) · [glStencilOpSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilOpSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88125d134d51b3b4).

  **Further reading:** [DevDocs: glStencilOpSeparate](https://devdocs.io/opengl~4/glstencilopseparate.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilOpSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L4892)

  **Call shape [`glStencilOpSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L4892):**

  ```lm2
  image\gpu\sdl\glStencilOpSeparateATI(input_face input_sfail input_dpfail input_dppass)
  ```

  Source: [SDL_opengl_glext.h:6572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6572) · [LMX adapter: image.lm2:4864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4864) · [glStencilOpSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilOpSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98fe1563e0d68ab3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilOpValueAMD`](../../docs/core_catalog/bindings/image.lm2#L22684)

  **Call shape [`glStencilOpValueAMD`](../../docs/core_catalog/bindings/image.lm2#L22684):**

  ```lm2
  image\gpu\sdl\glStencilOpValueAMD(input_face input_value)
  ```

  Source: [SDL_opengl_glext.h:6067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6067) · [LMX adapter: image.lm2:22677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22677) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_715f86be713d4b0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-lighting"></a>
### Lighting and materials

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mode` | Lighting/fog mode and fog coordinate or value. |

- [`image\gpu\glShadeModel`](../../docs/core_catalog/bindings/image.lm2#L5117)

  Lighting

  **Call shape [`glShadeModel`](../../docs/core_catalog/bindings/image.lm2#L5117):**

  ```lm2
  image\gpu\sdl\glShadeModel(input_mode)
  ```

  <a id="worked-capi_1fcba6aaf5014fb6"></a>
  **LMX example · `glShadeModel`**

  Call `glShadeModel` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glShadeModel(mode)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1192) · [LMX adapter: image.lm2:5061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5061) · [SDL_opengl.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1196) · [LMX adapter: image.lm2:5061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5061)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1fcba6aaf5014fb6).

  **Further reading:** [DevDocs: glShadeModel](https://devdocs.io/opengl~2.1/glshademodel.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-raster"></a>
### Rasterization and multisampling

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pname`, `index`, `val` | Selected raster/sample-state parameter, index and value or output array. |

- [`image\gpu\glSetMultisamplefvAMD`](../../docs/core_catalog/bindings/image.lm2#L24715)

  **Call shape [`glSetMultisamplefvAMD`](../../docs/core_catalog/bindings/image.lm2#L24715):**

  ```lm2
  image\gpu\sdl\glSetMultisamplefvAMD(input_pname input_index input_val)
  ```

  <a id="worked-capi_28cb27ca66634b1b"></a>
  **LMX example · `glSetMultisamplefvAMD`**

  Call `glSetMultisamplefvAMD` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glSetMultisamplefvAMD(pname index val)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl_glext.h:6004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6004) · [LMX adapter: image.lm2:24706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24706) · [gl.xml:23428](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23428)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28cb27ca66634b1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-color"></a>
### Colors and write masks

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `rgba`, `color`, `v` | Color components, vector or packed value. In ColorMask, components enable writing the corresponding channels. |
| `type` | Color table/property and transferred component format. |
| `size`, `stride` | Color array, record count/size, byte stride, output capacity and copy region. |
| `color_a`, `color_b`, `amount`, `scale` | Two source colors, interpolation amount or color-component scale. |

- [`image\gpu\glSecondaryColor3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4449)

  **Call shape [`glSecondaryColor3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4449):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3dEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8359) · [LMX adapter: image.lm2:4435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4435) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5697c9d7fa9a79ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3dv`](../../docs/core_catalog/bindings/image.lm2#L47470)

  **Call shape [`glSecondaryColor3dv`](../../docs/core_catalog/bindings/image.lm2#L47470):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3dv(input_v)
  ```

  Source: [SDL_opengl_glext.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-728) · [LMX adapter: image.lm2:47460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47460) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7ef31a91bb40ffe).

  **Further reading:** [DevDocs: glSecondaryColor3dv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L47475)

  **Call shape [`glSecondaryColor3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L47475):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3dvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8360) · [LMX adapter: image.lm2:47460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47460) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd22ac468be9fd47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3f`](../../docs/core_catalog/bindings/image.lm2#L6331)

  **Call shape [`glSecondaryColor3f`](../../docs/core_catalog/bindings/image.lm2#L6331):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3f(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-729) · [LMX adapter: image.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6324) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0eb990846874e456).

  **Further reading:** [DevDocs: glSecondaryColor3f](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6338)

  **Call shape [`glSecondaryColor3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6338):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3fEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8361) · [LMX adapter: image.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6324) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee1aea88b10776d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3fv`](../../docs/core_catalog/bindings/image.lm2#L47923)

  **Call shape [`glSecondaryColor3fv`](../../docs/core_catalog/bindings/image.lm2#L47923):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3fv(input_v)
  ```

  Source: [SDL_opengl_glext.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-730) · [LMX adapter: image.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47913) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50abb27f8e0d069c).

  **Further reading:** [DevDocs: glSecondaryColor3fv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47928)

  **Call shape [`glSecondaryColor3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47928):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3fvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8362) · [LMX adapter: image.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47913) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb8f402949254571).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L6834)

  **Call shape [`glSecondaryColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L6834):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3hNV(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:10615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10615) · [LMX adapter: image.lm2:6820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6820) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22ecd7588b0fe163).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L48099)

  **Call shape [`glSecondaryColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L48099):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10616) · [LMX adapter: image.lm2:48079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48079) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7387fab40bfb3e96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3i`](../../docs/core_catalog/bindings/image.lm2#L7250)

  **Call shape [`glSecondaryColor3i`](../../docs/core_catalog/bindings/image.lm2#L7250):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3i(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-731) · [LMX adapter: image.lm2:7243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7243) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d67b87501e007c89).

  **Further reading:** [DevDocs: glSecondaryColor3i](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7257)

  **Call shape [`glSecondaryColor3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7257):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3iEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8363) · [LMX adapter: image.lm2:7243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7243) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac5b58597e9d30b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3iv`](../../docs/core_catalog/bindings/image.lm2#L48178)

  **Call shape [`glSecondaryColor3iv`](../../docs/core_catalog/bindings/image.lm2#L48178):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3iv(input_v)
  ```

  Source: [SDL_opengl_glext.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-732) · [LMX adapter: image.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48168) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f17d73a6a8780006).

  **Further reading:** [DevDocs: glSecondaryColor3iv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L48183)

  **Call shape [`glSecondaryColor3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L48183):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ivEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8364) · [LMX adapter: image.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48168) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3a83249fd59d058).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3s`](../../docs/core_catalog/bindings/image.lm2#L7591)

  **Call shape [`glSecondaryColor3s`](../../docs/core_catalog/bindings/image.lm2#L7591):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3s(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-733) · [LMX adapter: image.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7584) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0916cd9cc7ba3c3).

  **Further reading:** [DevDocs: glSecondaryColor3s](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7598)

  **Call shape [`glSecondaryColor3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7598):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3sEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8365) · [LMX adapter: image.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7584) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3c022a9f4938a53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3sv`](../../docs/core_catalog/bindings/image.lm2#L48346)

  **Call shape [`glSecondaryColor3sv`](../../docs/core_catalog/bindings/image.lm2#L48346):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3sv(input_v)
  ```

  Source: [SDL_opengl_glext.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-734) · [LMX adapter: image.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48336) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f1a75dda308597b).

  **Further reading:** [DevDocs: glSecondaryColor3sv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3svEXT`](../../docs/core_catalog/bindings/image.lm2#L48351)

  **Call shape [`glSecondaryColor3svEXT`](../../docs/core_catalog/bindings/image.lm2#L48351):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3svEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8366) · [LMX adapter: image.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48336) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59d98091a81cfb7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ub`](../../docs/core_catalog/bindings/image.lm2#L7990)

  **Call shape [`glSecondaryColor3ub`](../../docs/core_catalog/bindings/image.lm2#L7990):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ub(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-735) · [LMX adapter: image.lm2:7983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7983) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa4ec0c90d140ee8).

  **Further reading:** [DevDocs: glSecondaryColor3ub](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3ub) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ubEXT`](../../docs/core_catalog/bindings/image.lm2#L7997)

  **Call shape [`glSecondaryColor3ubEXT`](../../docs/core_catalog/bindings/image.lm2#L7997):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ubEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8367) · [LMX adapter: image.lm2:7983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7983) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55b779fcf4e148c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L48519)

  **Call shape [`glSecondaryColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L48519):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ubv(input_v)
  ```

  Source: [SDL_opengl_glext.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-736) · [LMX adapter: image.lm2:48514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48514) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_384f6359ad786681).

  **Further reading:** [DevDocs: glSecondaryColor3ubv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3ubv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L48524)

  **Call shape [`glSecondaryColor3ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L48524):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ubvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8368) · [LMX adapter: image.lm2:48514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48514) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe06901bd4b3d5f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9026)

  **Call shape [`glSecondaryColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9026):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ui(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-737) · [LMX adapter: image.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9019) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c04c104a13f7aa5d).

  **Further reading:** [DevDocs: glSecondaryColor3ui](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9033)

  **Call shape [`glSecondaryColor3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9033):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3uiEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8369) · [LMX adapter: image.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9019) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb17315c0dd5a0a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L48559)

  **Call shape [`glSecondaryColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L48559):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3uiv(input_v)
  ```

  Source: [SDL_opengl_glext.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-738) · [LMX adapter: image.lm2:48554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48554) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e70f7849a02072e9).

  **Further reading:** [DevDocs: glSecondaryColor3uiv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L48564)

  **Call shape [`glSecondaryColor3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L48564):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3uivEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8370) · [LMX adapter: image.lm2:48554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48554) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a5e0af2e0b14a57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3us`](../../docs/core_catalog/bindings/image.lm2#L9452)

  **Call shape [`glSecondaryColor3us`](../../docs/core_catalog/bindings/image.lm2#L9452):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3us(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-739) · [LMX adapter: image.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9445) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5eba27ef87712d77).

  **Further reading:** [DevDocs: glSecondaryColor3us](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3us) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3usEXT`](../../docs/core_catalog/bindings/image.lm2#L9459)

  **Call shape [`glSecondaryColor3usEXT`](../../docs/core_catalog/bindings/image.lm2#L9459):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3usEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8371) · [LMX adapter: image.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9445) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ccac57d5762a3c9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3usv`](../../docs/core_catalog/bindings/image.lm2#L48599)

  **Call shape [`glSecondaryColor3usv`](../../docs/core_catalog/bindings/image.lm2#L48599):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3usv(input_v)
  ```

  Source: [SDL_opengl_glext.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-740) · [LMX adapter: image.lm2:48594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48594) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11146f7164637bb6).

  **Further reading:** [DevDocs: glSecondaryColor3usv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3usv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3usvEXT`](../../docs/core_catalog/bindings/image.lm2#L48604)

  **Call shape [`glSecondaryColor3usvEXT`](../../docs/core_catalog/bindings/image.lm2#L48604):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3usvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8372) · [LMX adapter: image.lm2:48594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48594) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0898448d36f9364).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26913)

  **Call shape [`glSecondaryColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26913):**

  ```lm2
  image\gpu\sdl\glSecondaryColorFormatNV(input_size input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11924) · [LMX adapter: image.lm2:26897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26897) · [gl.xml:23311](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_18e1f8baf5543c33).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L23049)

  **Call shape [`glSecondaryColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L23049):**

  ```lm2
  image\gpu\sdl\glSecondaryColorP3ui(input_type input_color)
  ```

  Source: [SDL_opengl_glext.h:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1924) · [LMX adapter: image.lm2:23030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23030) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_945a08486802df6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L26421)

  **Call shape [`glSecondaryColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L26421):**

  ```lm2
  image\gpu\sdl\glSecondaryColorP3uiv(input_type input_color)
  ```

  Source: [SDL_opengl_glext.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1925) · [LMX adapter: image.lm2:26402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26402) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8f1c849af55d371).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_color_lerp`](../../docs/core_catalog/bindings/image.lm2#L55966)

  **Call shape [`sg_color_lerp`](../../docs/core_catalog/bindings/image.lm2#L55966):**

  ```lm2
  image\gpu\sokol\sg_color_lerp(input_color_a input_color_b input_amount)
  ```

  **Implementation in header:** [sokol_color.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1114) · [LMX adapter: image.lm2:55958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958)

  Source: [sokol_color.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-157) · [LMX adapter: image.lm2:55958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958) · [sokol_color.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-157) · [LMX adapter: image.lm2:55958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f135ca15f0fa0ae5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_color_lerp_precise`](../../docs/core_catalog/bindings/image.lm2#L55973)

  **Call shape [`sg_color_lerp_precise`](../../docs/core_catalog/bindings/image.lm2#L55973):**

  ```lm2
  image\gpu\sokol\sg_color_lerp_precise(input_color_a input_color_b input_amount)
  ```

  **Implementation in header:** [sokol_color.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1126) · [LMX adapter: image.lm2:55958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958)

  Source: [sokol_color.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-158) · [LMX adapter: image.lm2:55958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958) · [sokol_color.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-158) · [LMX adapter: image.lm2:55958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_47d704b9cc76d005).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_color_multiply`](../../docs/core_catalog/bindings/image.lm2#L55953)

  **Call shape [`sg_color_multiply`](../../docs/core_catalog/bindings/image.lm2#L55953):**

  ```lm2
  image\gpu\sokol\sg_color_multiply(input_color input_scale)
  ```

  **Implementation in header:** [sokol_color.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1138) · [LMX adapter: image.lm2:55946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55946)

  Source: [sokol_color.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-159) · [LMX adapter: image.lm2:55946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55946) · [sokol_color.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-159) · [LMX adapter: image.lm2:55946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55946)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_487ac5882f456983).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_make_color`](../../docs/core_catalog/bindings/image.lm2#L60210)

  **Call shape [`sg_make_color`](../../docs/core_catalog/bindings/image.lm2#L60210):**

  ```lm2
  image\gpu\sokol\sg_make_color(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_color.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1043) · [LMX adapter: image.lm2:60202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60202)

  Source: [sokol_color.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1043) · [LMX adapter: image.lm2:60202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60202)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_63b3246c7935454a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_make_color_1i`](../../docs/core_catalog/bindings/image.lm2#L60102)

  **Call shape [`sg_make_color_1i`](../../docs/core_catalog/bindings/image.lm2#L60102):**

  ```lm2
  image\gpu\sokol\sg_make_color_1i(input_rgba)
  ```

  <a id="worked-capi_847faeaf4c70010c"></a>
  **LMX example · `sg_make_color_1i`**

  Collect the inputs of `sg_make_color_1i` in one method description.

  ```lm2
  ReadSgMakeColor1i:
      uint32_t: rgba
      return: image\gpu\sokol\sg_color
      run:
          return: image\gpu\sokol\sg_make_color_1i(rgba)
  ```

  Calling `run` yields a `sg_color` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_color.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1105) · [LMX adapter: image.lm2:60097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60097)

  Source: [sokol_color.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-156) · [LMX adapter: image.lm2:60097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60097)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_847faeaf4c70010c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_make_color_4b`](../../docs/core_catalog/bindings/image.lm2#L60218)

  **Call shape [`sg_make_color_4b`](../../docs/core_catalog/bindings/image.lm2#L60218):**

  ```lm2
  image\gpu\sokol\sg_make_color_4b(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_color.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1096) · [LMX adapter: image.lm2:60202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60202)

  Source: [sokol_color.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-155) · [LMX adapter: image.lm2:60202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60202)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_17b988bbf92b4c34).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sgl_c3b`](../../docs/core_catalog/bindings/image.lm2#L60198)

  **Call shape [`sgl_c3b`](../../docs/core_catalog/bindings/image.lm2#L60198):**

  ```lm2
  image\gpu\sokol\sgl_c3b(input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4139) · [LMX adapter: image.lm2:60184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60184)

  Source: [sokol_gl.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-901) · [LMX adapter: image.lm2:60184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60184)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_62abe40058fd790c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:901 (sokol: sgl_c3b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-901) · [LMX adapter: image.lm2:60184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60184)

- [`image\gpu\sgl_c3f`](../../docs/core_catalog/bindings/image.lm2#L55229)

  **Call shape [`sgl_c3f`](../../docs/core_catalog/bindings/image.lm2#L55229):**

  ```lm2
  image\gpu\sokol\sgl_c3f(input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4125) · [LMX adapter: image.lm2:55216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55216)

  Source: [sokol_gl.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-899) · [LMX adapter: image.lm2:55216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55216)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7f47b2c9c7242c45).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:899 (sokol: sgl_c3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-899) · [LMX adapter: image.lm2:55216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55216)

- [`image\gpu\sgl_c4b`](../../docs/core_catalog/bindings/image.lm2#L60249)

  **Call shape [`sgl_c4b`](../../docs/core_catalog/bindings/image.lm2#L60249):**

  ```lm2
  image\gpu\sokol\sgl_c4b(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4146) · [LMX adapter: image.lm2:60234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60234)

  Source: [sokol_gl.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-902) · [LMX adapter: image.lm2:60234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60234)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_be05953a21f7e275).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:902 (sokol: sgl_c4b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-902) · [LMX adapter: image.lm2:60234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60234)

- [`image\gpu\sgl_c4f`](../../docs/core_catalog/bindings/image.lm2#L55261)

  **Call shape [`sgl_c4f`](../../docs/core_catalog/bindings/image.lm2#L55261):**

  ```lm2
  image\gpu\sokol\sgl_c4f(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4132) · [LMX adapter: image.lm2:55246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55246)

  Source: [sokol_gl.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-900) · [LMX adapter: image.lm2:55246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55246)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8118c21883364acc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:900 (sokol: sgl_c4f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-900) · [LMX adapter: image.lm2:55246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55246)

<a id="family-raster-state-extra-color"></a>
### Color and write masks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `rgba` | Packed current-vertex color. |
| `res`, `in`, `outX`, `outY`, `outZ`, `outW` | Result register, source and component write selectors. |

- [`image\gpu\glWriteMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L40911)

  **Call shape [`glWriteMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L40911):**

  ```lm2
  image\gpu\sdl\glWriteMaskEXT(input_res input_in input_outX input_outY input_outZ input_outW)
  ```

  Source: [SDL_opengl_glext.h:9294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9294) · [LMX adapter: image.lm2:40890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40890) · [gl.xml:29687](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29687)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39fc351cf33824f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sgl_c1i`](../../docs/core_catalog/bindings/image.lm2#L60115)

  **Call shape [`sgl_c1i`](../../docs/core_catalog/bindings/image.lm2#L60115):**

  ```lm2
  image\gpu\sokol\sgl_c1i(input_rgba)
  ```

  <a id="worked-capi_f47f52aeae8533b4"></a>
  **LMX example · `sgl_c1i`**

  Count calls to `sgl_c1i` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sokol\sgl_c1i(rgba)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gl.h:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4153) · [LMX adapter: image.lm2:60106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60106)

  Source: [sokol_gl.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-903) · [LMX adapter: image.lm2:60106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60106) · [sokol_gl.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-903) · [LMX adapter: image.lm2:60106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60106)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f47f52aeae8533b4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:903 (sokol: sgl_c1i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-903) · [LMX adapter: image.lm2:60106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60106)

<a id="family-raster-state-precision"></a>
### Tiles, sprites and subpixel precision

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `width`, `height`, `preserveMask` | Tiled-rendering rectangle and mask of contents preserved at begin/end. |
| `pname`, `param`, `params` | Sprite property and value/array. |
| `xbits`, `ybits` | Subpixel precision bits for each axis. |

- [`image\gpu\glSpriteParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L18150)

  **Call shape [`glSpriteParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L18150):**

  ```lm2
  image\gpu\sdl\glSpriteParameterfSGIX(input_pname input_param)
  ```

  <a id="worked-capi_7e77be3a9512010b"></a>
  **LMX example · `glSpriteParameterfSGIX`**

  Count calls to `glSpriteParameterfSGIX` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glSpriteParameterfSGIX(pname param)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:12886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12886) · [LMX adapter: image.lm2:18091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18091)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e77be3a9512010b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSpriteParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L25787)

  **Call shape [`glSpriteParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L25787):**

  ```lm2
  image\gpu\sdl\glSpriteParameterfvSGIX(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12887) · [LMX adapter: image.lm2:25730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25730)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_109ff5a38a2ac1f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSpriteParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L18644)

  **Call shape [`glSpriteParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L18644):**

  ```lm2
  image\gpu\sdl\glSpriteParameteriSGIX(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12888) · [LMX adapter: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05621d297c56e77d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSpriteParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L26019)

  **Call shape [`glSpriteParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L26019):**

  ```lm2
  image\gpu\sdl\glSpriteParameterivSGIX(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12889) · [LMX adapter: image.lm2:25978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25978)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92d15f496e5dc9b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStartTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L42167)

  **Call shape [`glStartTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L42167):**

  ```lm2
  image\gpu\sdl\glStartTilingQCOM(input_x input_y input_width input_height input_preserveMask)
  ```

  Source: [SDL_opengles2_gl2ext.h:4014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-4014) · [LMX adapter: image.lm2:42157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42157) · [gl.xml:23591](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23591)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88bdcb0da48a6d6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSubpixelPrecisionBiasNV`](../../docs/core_catalog/bindings/image.lm2#L9386)

  **Call shape [`glSubpixelPrecisionBiasNV`](../../docs/core_catalog/bindings/image.lm2#L9386):**

  ```lm2
  image\gpu\sdl\glSubpixelPrecisionBiasNV(input_xbits input_ybits)
  ```

  Source: [SDL_opengl_glext.h:10088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10088) · [LMX adapter: image.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9380) · [gl.xml:23750](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23750)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9de870c347138979).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
