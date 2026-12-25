# Color, depth and raster state — 2

Color, depth and raster state — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image.gpu\glStencilClearTagEXT`](../../docs/core_catalog/bindings/image.lm2#L28687)

  **Call shape [`glStencilClearTagEXT`](../../docs/core_catalog/bindings/image.lm2#L28687):**

  ```lm2
  image.gpu\sdl\glStencilClearTagEXT(input_stencilTagBits input_stencilClearTag)
  ```

  Source: [SDL_opengl_glext.h:8555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8555) · [LMX adapter: image.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28680) · [gl.xml:23604](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_349acff02622c621).

  <a id="reading-method-capi_349acff02622c621"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilFunc`](../../docs/core_catalog/bindings/image.lm2#L20084)

  Stenciling

  **Call shape [`glStencilFunc`](../../docs/core_catalog/bindings/image.lm2#L20084):**

  ```lm2
  image.gpu\sdl\glStencilFunc(input_func input_ref input_mask)
  ```

  Source: [SDL_opengl.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1267) · [LMX adapter: image.lm2:20071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20071) · [SDL_opengl.h:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1271) · [LMX adapter: image.lm2:20071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20071)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcedef29b0bbc262).

  <a id="reading-method-capi_dcedef29b0bbc262"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L14753)

  **Call shape [`glStencilFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L14753):**

  ```lm2
  image.gpu\sdl\glStencilFuncSeparate(input_face input_func input_ref input_mask)
  ```

  Source: [SDL_opengl_glext.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1043) · [LMX adapter: image.lm2:14739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14739) · [glStencilFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilFuncSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b506428b3421efce).

  <a id="reading-method-capi_b506428b3421efce"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilFuncSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L14767)

  **Call shape [`glStencilFuncSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L14767):**

  ```lm2
  image.gpu\sdl\glStencilFuncSeparateATI(input_frontfunc input_backfunc input_ref input_mask)
  ```

  Source: [SDL_opengl_glext.h:6573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6573) · [LMX adapter: image.lm2:14757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14757) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_634ee5458463a777).

  <a id="reading-method-capi_634ee5458463a777"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilMask`](../../docs/core_catalog/bindings/image.lm2#L9238)

  **Call shape [`glStencilMask`](../../docs/core_catalog/bindings/image.lm2#L9238):**

  ```lm2
  image.gpu\sdl\glStencilMask(input_mask)
  ```

  Source: [SDL_opengl.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1273) · [LMX adapter: image.lm2:9226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9226) · [glStencilMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilMask.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ba503513477260f).

  <a id="reading-method-capi_2ba503513477260f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilMaskSeparate`](../../docs/core_catalog/bindings/image.lm2#L22187)

  **Call shape [`glStencilMaskSeparate`](../../docs/core_catalog/bindings/image.lm2#L22187):**

  ```lm2
  image.gpu\sdl\glStencilMaskSeparate(input_face input_mask)
  ```

  <a id="worked-capi_a0963318e37df099"></a>
  **LMX example · `glStencilMaskSeparate`**

  Count calls to `glStencilMaskSeparate` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glStencilMaskSeparate(face mask)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1044) · [LMX adapter: image.lm2:22178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22178) · [glStencilMaskSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilMaskSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0963318e37df099).

  <a id="reading-method-capi_a0963318e37df099"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilOp`](../../docs/core_catalog/bindings/image.lm2#L5653)

  **Call shape [`glStencilOp`](../../docs/core_catalog/bindings/image.lm2#L5653):**

  ```lm2
  image.gpu\sdl\glStencilOp(input_fail input_zfail input_zpass)
  ```

  Source: [SDL_opengl.h:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1275) · [LMX adapter: image.lm2:5641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5641) · [glStencilOp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilOp.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_215cd45de4aa08da).

  <a id="reading-method-capi_215cd45de4aa08da"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilOpSeparate`](../../docs/core_catalog/bindings/image.lm2#L5604)

  **Call shape [`glStencilOpSeparate`](../../docs/core_catalog/bindings/image.lm2#L5604):**

  ```lm2
  image.gpu\sdl\glStencilOpSeparate(input_face input_sfail input_dpfail input_dppass)
  ```

  Source: [SDL_opengl_glext.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1042) · [LMX adapter: image.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5590) · [glStencilOpSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilOpSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88125d134d51b3b4).

  <a id="reading-method-capi_88125d134d51b3b4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilOpSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L5618)

  **Call shape [`glStencilOpSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L5618):**

  ```lm2
  image.gpu\sdl\glStencilOpSeparateATI(input_face input_sfail input_dpfail input_dppass)
  ```

  Source: [SDL_opengl_glext.h:6572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6572) · [LMX adapter: image.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5590) · [glStencilOpSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilOpSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98fe1563e0d68ab3).

  <a id="reading-method-capi_98fe1563e0d68ab3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilOpValueAMD`](../../docs/core_catalog/bindings/image.lm2#L22198)

  **Call shape [`glStencilOpValueAMD`](../../docs/core_catalog/bindings/image.lm2#L22198):**

  ```lm2
  image.gpu\sdl\glStencilOpValueAMD(input_face input_value)
  ```

  Source: [SDL_opengl_glext.h:6067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6067) · [LMX adapter: image.lm2:22191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22191) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_715f86be713d4b0f).

  <a id="reading-method-capi_715f86be713d4b0f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-raster-state-lighting"></a>
### Lighting and materials

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mode` | Lighting/fog mode and fog coordinate or value. |

- [`image.gpu\glShadeModel`](../../docs/core_catalog/bindings/image.lm2#L5843)

  Lighting

  **Call shape [`glShadeModel`](../../docs/core_catalog/bindings/image.lm2#L5843):**

  ```lm2
  image.gpu\sdl\glShadeModel(input_mode)
  ```

  <a id="worked-capi_1fcba6aaf5014fb6"></a>
  **LMX example · `glShadeModel`**

  Call `glShadeModel` only after a settings change.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glShadeModel(mode)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1192) · [LMX adapter: image.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5787) · [SDL_opengl.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1196) · [LMX adapter: image.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5787)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1fcba6aaf5014fb6).

  <a id="reading-method-capi_1fcba6aaf5014fb6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-raster-state-raster"></a>
### Rasterization and multisampling

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pname`, `index`, `val` | Selected raster/sample-state parameter, index and value or output array. |

- [`image.gpu\glSetMultisamplefvAMD`](../../docs/core_catalog/bindings/image.lm2#L24229)

  **Call shape [`glSetMultisamplefvAMD`](../../docs/core_catalog/bindings/image.lm2#L24229):**

  ```lm2
  image.gpu\sdl\glSetMultisamplefvAMD(input_pname input_index input_val)
  ```

  <a id="worked-capi_28cb27ca66634b1b"></a>
  **LMX example · `glSetMultisamplefvAMD`**

  Call `glSetMultisamplefvAMD` only after a settings change.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glSetMultisamplefvAMD(pname index val)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl_glext.h:6004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6004) · [LMX adapter: image.lm2:24220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24220) · [gl.xml:23428](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23428)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28cb27ca66634b1b).

  <a id="reading-method-capi_28cb27ca66634b1b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\glSecondaryColor3dEXT`](../../docs/core_catalog/bindings/image.lm2#L5211)

  **Call shape [`glSecondaryColor3dEXT`](../../docs/core_catalog/bindings/image.lm2#L5211):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3dEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8359) · [LMX adapter: image.lm2:5197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5197) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5697c9d7fa9a79ed).

  <a id="reading-method-capi_5697c9d7fa9a79ed"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3dv`](../../docs/core_catalog/bindings/image.lm2#L46984)

  **Call shape [`glSecondaryColor3dv`](../../docs/core_catalog/bindings/image.lm2#L46984):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3dv(input_v)
  ```

  Source: [SDL_opengl_glext.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-728) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46974) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7ef31a91bb40ffe).

  <a id="reading-method-capi_c7ef31a91bb40ffe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L46989)

  **Call shape [`glSecondaryColor3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L46989):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3dvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8360) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46974) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd22ac468be9fd47).

  <a id="reading-method-capi_fd22ac468be9fd47"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3f`](../../docs/core_catalog/bindings/image.lm2#L7033)

  **Call shape [`glSecondaryColor3f`](../../docs/core_catalog/bindings/image.lm2#L7033):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3f(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-729) · [LMX adapter: image.lm2:7026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7026) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0eb990846874e456).

  <a id="reading-method-capi_0eb990846874e456"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3fEXT`](../../docs/core_catalog/bindings/image.lm2#L7040)

  **Call shape [`glSecondaryColor3fEXT`](../../docs/core_catalog/bindings/image.lm2#L7040):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3fEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8361) · [LMX adapter: image.lm2:7026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7026) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee1aea88b10776d7).

  <a id="reading-method-capi_ee1aea88b10776d7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3fv`](../../docs/core_catalog/bindings/image.lm2#L47437)

  **Call shape [`glSecondaryColor3fv`](../../docs/core_catalog/bindings/image.lm2#L47437):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3fv(input_v)
  ```

  Source: [SDL_opengl_glext.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-730) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47427) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50abb27f8e0d069c).

  <a id="reading-method-capi_50abb27f8e0d069c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47442)

  **Call shape [`glSecondaryColor3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47442):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3fvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8362) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47427) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb8f402949254571).

  <a id="reading-method-capi_eb8f402949254571"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L7524)

  **Call shape [`glSecondaryColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L7524):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3hNV(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:10615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10615) · [LMX adapter: image.lm2:7510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7510) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22ecd7588b0fe163).

  <a id="reading-method-capi_22ecd7588b0fe163"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47613)

  **Call shape [`glSecondaryColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47613):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10616) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47593) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7387fab40bfb3e96).

  <a id="reading-method-capi_7387fab40bfb3e96"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3i`](../../docs/core_catalog/bindings/image.lm2#L7892)

  **Call shape [`glSecondaryColor3i`](../../docs/core_catalog/bindings/image.lm2#L7892):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3i(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-731) · [LMX adapter: image.lm2:7885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7885) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d67b87501e007c89).

  <a id="reading-method-capi_d67b87501e007c89"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7899)

  **Call shape [`glSecondaryColor3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7899):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3iEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8363) · [LMX adapter: image.lm2:7885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7885) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac5b58597e9d30b8).

  <a id="reading-method-capi_ac5b58597e9d30b8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3iv`](../../docs/core_catalog/bindings/image.lm2#L47692)

  **Call shape [`glSecondaryColor3iv`](../../docs/core_catalog/bindings/image.lm2#L47692):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3iv(input_v)
  ```

  Source: [SDL_opengl_glext.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-732) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47682) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f17d73a6a8780006).

  <a id="reading-method-capi_f17d73a6a8780006"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L47697)

  **Call shape [`glSecondaryColor3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L47697):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3ivEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8364) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47682) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3a83249fd59d058).

  <a id="reading-method-capi_a3a83249fd59d058"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3s`](../../docs/core_catalog/bindings/image.lm2#L8197)

  **Call shape [`glSecondaryColor3s`](../../docs/core_catalog/bindings/image.lm2#L8197):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3s(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-733) · [LMX adapter: image.lm2:8190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8190) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0916cd9cc7ba3c3).

  <a id="reading-method-capi_c0916cd9cc7ba3c3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3sEXT`](../../docs/core_catalog/bindings/image.lm2#L8204)

  **Call shape [`glSecondaryColor3sEXT`](../../docs/core_catalog/bindings/image.lm2#L8204):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3sEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8365) · [LMX adapter: image.lm2:8190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8190) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3c022a9f4938a53).

  <a id="reading-method-capi_f3c022a9f4938a53"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3sv`](../../docs/core_catalog/bindings/image.lm2#L47860)

  **Call shape [`glSecondaryColor3sv`](../../docs/core_catalog/bindings/image.lm2#L47860):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3sv(input_v)
  ```

  Source: [SDL_opengl_glext.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-734) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47850) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f1a75dda308597b).

  <a id="reading-method-capi_9f1a75dda308597b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3svEXT`](../../docs/core_catalog/bindings/image.lm2#L47865)

  **Call shape [`glSecondaryColor3svEXT`](../../docs/core_catalog/bindings/image.lm2#L47865):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3svEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8366) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47850) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59d98091a81cfb7b).

  <a id="reading-method-capi_59d98091a81cfb7b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3ub`](../../docs/core_catalog/bindings/image.lm2#L8536)

  **Call shape [`glSecondaryColor3ub`](../../docs/core_catalog/bindings/image.lm2#L8536):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3ub(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-735) · [LMX adapter: image.lm2:8529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8529) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa4ec0c90d140ee8).

  <a id="reading-method-capi_fa4ec0c90d140ee8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3ubEXT`](../../docs/core_catalog/bindings/image.lm2#L8543)

  **Call shape [`glSecondaryColor3ubEXT`](../../docs/core_catalog/bindings/image.lm2#L8543):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3ubEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8367) · [LMX adapter: image.lm2:8529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8529) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55b779fcf4e148c3).

  <a id="reading-method-capi_55b779fcf4e148c3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L48033)

  **Call shape [`glSecondaryColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L48033):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3ubv(input_v)
  ```

  Source: [SDL_opengl_glext.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-736) · [LMX adapter: image.lm2:48028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48028) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_384f6359ad786681).

  <a id="reading-method-capi_384f6359ad786681"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L48038)

  **Call shape [`glSecondaryColor3ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L48038):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3ubvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8368) · [LMX adapter: image.lm2:48028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48028) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe06901bd4b3d5f9).

  <a id="reading-method-capi_fe06901bd4b3d5f9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9536)

  **Call shape [`glSecondaryColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9536):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3ui(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-737) · [LMX adapter: image.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9529) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c04c104a13f7aa5d).

  <a id="reading-method-capi_c04c104a13f7aa5d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9543)

  **Call shape [`glSecondaryColor3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9543):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3uiEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8369) · [LMX adapter: image.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9529) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb17315c0dd5a0a2).

  <a id="reading-method-capi_fb17315c0dd5a0a2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L48073)

  **Call shape [`glSecondaryColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L48073):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3uiv(input_v)
  ```

  Source: [SDL_opengl_glext.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-738) · [LMX adapter: image.lm2:48068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48068) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e70f7849a02072e9).

  <a id="reading-method-capi_e70f7849a02072e9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L48078)

  **Call shape [`glSecondaryColor3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L48078):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3uivEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8370) · [LMX adapter: image.lm2:48068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48068) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a5e0af2e0b14a57).

  <a id="reading-method-capi_2a5e0af2e0b14a57"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3us`](../../docs/core_catalog/bindings/image.lm2#L9950)

  **Call shape [`glSecondaryColor3us`](../../docs/core_catalog/bindings/image.lm2#L9950):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3us(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-739) · [LMX adapter: image.lm2:9943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9943) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5eba27ef87712d77).

  <a id="reading-method-capi_5eba27ef87712d77"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3usEXT`](../../docs/core_catalog/bindings/image.lm2#L9957)

  **Call shape [`glSecondaryColor3usEXT`](../../docs/core_catalog/bindings/image.lm2#L9957):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3usEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8371) · [LMX adapter: image.lm2:9943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9943) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ccac57d5762a3c9e).

  <a id="reading-method-capi_ccac57d5762a3c9e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3usv`](../../docs/core_catalog/bindings/image.lm2#L48113)

  **Call shape [`glSecondaryColor3usv`](../../docs/core_catalog/bindings/image.lm2#L48113):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3usv(input_v)
  ```

  Source: [SDL_opengl_glext.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-740) · [LMX adapter: image.lm2:48108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48108) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11146f7164637bb6).

  <a id="reading-method-capi_11146f7164637bb6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColor3usvEXT`](../../docs/core_catalog/bindings/image.lm2#L48118)

  **Call shape [`glSecondaryColor3usvEXT`](../../docs/core_catalog/bindings/image.lm2#L48118):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3usvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8372) · [LMX adapter: image.lm2:48108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48108) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0898448d36f9364).

  <a id="reading-method-capi_a0898448d36f9364"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26427)

  **Call shape [`glSecondaryColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26427):**

  ```lm2
  image.gpu\sdl\glSecondaryColorFormatNV(input_size input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11924) · [LMX adapter: image.lm2:26411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26411) · [gl.xml:23311](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_18e1f8baf5543c33).

  <a id="reading-method-capi_18e1f8baf5543c33"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L22563)

  **Call shape [`glSecondaryColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L22563):**

  ```lm2
  image.gpu\sdl\glSecondaryColorP3ui(input_type input_color)
  ```

  Source: [SDL_opengl_glext.h:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1924) · [LMX adapter: image.lm2:22544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22544) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_945a08486802df6c).

  <a id="reading-method-capi_945a08486802df6c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSecondaryColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25935)

  **Call shape [`glSecondaryColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25935):**

  ```lm2
  image.gpu\sdl\glSecondaryColorP3uiv(input_type input_color)
  ```

  Source: [SDL_opengl_glext.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1925) · [LMX adapter: image.lm2:25916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25916) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8f1c849af55d371).

  <a id="reading-method-capi_c8f1c849af55d371"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_color_lerp`](../../docs/core_catalog/bindings/image.lm2#L55040)

  **Call shape [`sg_color_lerp`](../../docs/core_catalog/bindings/image.lm2#L55040):**

  ```lm2
  image.gpu\sokol\sg_color_lerp(input_color_a input_color_b input_amount)
  ```

  **Implementation in header:** [sokol_color.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1114) · [LMX adapter: image.lm2:55032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55032)

  Source: [sokol_color.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-157) · [LMX adapter: image.lm2:55032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55032) · [sokol_color.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-157) · [LMX adapter: image.lm2:55032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55032)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f135ca15f0fa0ae5).

  <a id="reading-method-capi_f135ca15f0fa0ae5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_color_lerp_precise`](../../docs/core_catalog/bindings/image.lm2#L55047)

  **Call shape [`sg_color_lerp_precise`](../../docs/core_catalog/bindings/image.lm2#L55047):**

  ```lm2
  image.gpu\sokol\sg_color_lerp_precise(input_color_a input_color_b input_amount)
  ```

  **Implementation in header:** [sokol_color.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1126) · [LMX adapter: image.lm2:55032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55032)

  Source: [sokol_color.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-158) · [LMX adapter: image.lm2:55032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55032) · [sokol_color.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-158) · [LMX adapter: image.lm2:55032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55032)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_47d704b9cc76d005).

  <a id="reading-method-capi_47d704b9cc76d005"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_color_multiply`](../../docs/core_catalog/bindings/image.lm2#L55027)

  **Call shape [`sg_color_multiply`](../../docs/core_catalog/bindings/image.lm2#L55027):**

  ```lm2
  image.gpu\sokol\sg_color_multiply(input_color input_scale)
  ```

  **Implementation in header:** [sokol_color.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1138) · [LMX adapter: image.lm2:55020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55020)

  Source: [sokol_color.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-159) · [LMX adapter: image.lm2:55020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55020) · [sokol_color.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-159) · [LMX adapter: image.lm2:55020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55020)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_487ac5882f456983).

  <a id="reading-method-capi_487ac5882f456983"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_make_color`](../../docs/core_catalog/bindings/image.lm2#L57880)

  **Call shape [`sg_make_color`](../../docs/core_catalog/bindings/image.lm2#L57880):**

  ```lm2
  image.gpu\sokol\sg_make_color(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_color.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1043) · [LMX adapter: image.lm2:57872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57872)

  Source: [sokol_color.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1043) · [LMX adapter: image.lm2:57872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57872)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_63b3246c7935454a).

  <a id="reading-method-capi_63b3246c7935454a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_make_color_1i`](../../docs/core_catalog/bindings/image.lm2#L57772)

  **Call shape [`sg_make_color_1i`](../../docs/core_catalog/bindings/image.lm2#L57772):**

  ```lm2
  image.gpu\sokol\sg_make_color_1i(input_rgba)
  ```

  <a id="worked-capi_847faeaf4c70010c"></a>
  **LMX example · `sg_make_color_1i`**

  Collect the inputs of `sg_make_color_1i` in one method description.

  ```lm2
  ReadSgMakeColor1i:
      rgba :uint32_t
      return: image.gpu\sokol\sg_color
      run:
          return: image.gpu\sokol\sg_make_color_1i(rgba)
  ```

  Calling `run` yields a `sg_color` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_color.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1105) · [LMX adapter: image.lm2:57767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57767)

  Source: [sokol_color.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-156) · [LMX adapter: image.lm2:57767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57767)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_847faeaf4c70010c).

  <a id="reading-method-capi_847faeaf4c70010c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_make_color_4b`](../../docs/core_catalog/bindings/image.lm2#L57888)

  **Call shape [`sg_make_color_4b`](../../docs/core_catalog/bindings/image.lm2#L57888):**

  ```lm2
  image.gpu\sokol\sg_make_color_4b(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_color.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1096) · [LMX adapter: image.lm2:57872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57872)

  Source: [sokol_color.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-155) · [LMX adapter: image.lm2:57872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57872)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_17b988bbf92b4c34).

  <a id="reading-method-capi_17b988bbf92b4c34"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_c3b`](../../docs/core_catalog/bindings/image.lm2#L57868)

  **Call shape [`sgl_c3b`](../../docs/core_catalog/bindings/image.lm2#L57868):**

  ```lm2
  image.gpu\sokol\sgl_c3b(input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4139) · [LMX adapter: image.lm2:57854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57854)

  Source: [sokol_gl.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-901) · [LMX adapter: image.lm2:57854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57854)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_62abe40058fd790c).

  <a id="reading-method-capi_62abe40058fd790c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_c3f`](../../docs/core_catalog/bindings/image.lm2#L54303)

  **Call shape [`sgl_c3f`](../../docs/core_catalog/bindings/image.lm2#L54303):**

  ```lm2
  image.gpu\sokol\sgl_c3f(input_r input_g input_b)
  ```

  **Implementation in header:** [sokol_gl.h:4125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4125) · [LMX adapter: image.lm2:54290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54290)

  Source: [sokol_gl.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-899) · [LMX adapter: image.lm2:54290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54290)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7f47b2c9c7242c45).

  <a id="reading-method-capi_7f47b2c9c7242c45"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_c4b`](../../docs/core_catalog/bindings/image.lm2#L57919)

  **Call shape [`sgl_c4b`](../../docs/core_catalog/bindings/image.lm2#L57919):**

  ```lm2
  image.gpu\sokol\sgl_c4b(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4146) · [LMX adapter: image.lm2:57904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57904)

  Source: [sokol_gl.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-902) · [LMX adapter: image.lm2:57904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57904)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_be05953a21f7e275).

  <a id="reading-method-capi_be05953a21f7e275"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_c4f`](../../docs/core_catalog/bindings/image.lm2#L54335)

  **Call shape [`sgl_c4f`](../../docs/core_catalog/bindings/image.lm2#L54335):**

  ```lm2
  image.gpu\sokol\sgl_c4f(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [sokol_gl.h:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4132) · [LMX adapter: image.lm2:54320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54320)

  Source: [sokol_gl.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-900) · [LMX adapter: image.lm2:54320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54320)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8118c21883364acc).

  <a id="reading-method-capi_8118c21883364acc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-raster-state-extra-color"></a>
### Color and write masks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `rgba` | Packed current-vertex color. |
| `res`, `in`, `outX`, `outY`, `outZ`, `outW` | Result register, source and component write selectors. |

- [`image.gpu\glWriteMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L40425)

  **Call shape [`glWriteMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L40425):**

  ```lm2
  image.gpu\sdl\glWriteMaskEXT(input_res input_in input_outX input_outY input_outZ input_outW)
  ```

  Source: [SDL_opengl_glext.h:9294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9294) · [LMX adapter: image.lm2:40404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40404) · [gl.xml:29687](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29687)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39fc351cf33824f7).

  <a id="reading-method-capi_39fc351cf33824f7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_c1i`](../../docs/core_catalog/bindings/image.lm2#L57785)

  **Call shape [`sgl_c1i`](../../docs/core_catalog/bindings/image.lm2#L57785):**

  ```lm2
  image.gpu\sokol\sgl_c1i(input_rgba)
  ```

  <a id="worked-capi_f47f52aeae8533b4"></a>
  **LMX example · `sgl_c1i`**

  Count calls to `sgl_c1i` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sokol\sgl_c1i(rgba)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gl.h:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4153) · [LMX adapter: image.lm2:57776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57776)

  Source: [sokol_gl.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-903) · [LMX adapter: image.lm2:57776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57776) · [sokol_gl.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-903) · [LMX adapter: image.lm2:57776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57776)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f47f52aeae8533b4).

  <a id="reading-method-capi_f47f52aeae8533b4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-raster-state-precision"></a>
### Tiles, sprites and subpixel precision

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `width`, `height`, `preserveMask` | Tiled-rendering rectangle and mask of contents preserved at begin/end. |
| `pname`, `param`, `params` | Sprite property and value/array. |
| `xbits`, `ybits` | Subpixel precision bits for each axis. |

- [`image.gpu\glSpriteParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L17664)

  **Call shape [`glSpriteParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L17664):**

  ```lm2
  image.gpu\sdl\glSpriteParameterfSGIX(input_pname input_param)
  ```

  <a id="worked-capi_7e77be3a9512010b"></a>
  **LMX example · `glSpriteParameterfSGIX`**

  Count calls to `glSpriteParameterfSGIX` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glSpriteParameterfSGIX(pname param)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:12886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12886) · [LMX adapter: image.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17605)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e77be3a9512010b).

  <a id="reading-method-capi_7e77be3a9512010b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSpriteParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L25301)

  **Call shape [`glSpriteParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L25301):**

  ```lm2
  image.gpu\sdl\glSpriteParameterfvSGIX(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12887) · [LMX adapter: image.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_109ff5a38a2ac1f1).

  <a id="reading-method-capi_109ff5a38a2ac1f1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSpriteParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L18158)

  **Call shape [`glSpriteParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L18158):**

  ```lm2
  image.gpu\sdl\glSpriteParameteriSGIX(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12888) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05621d297c56e77d).

  <a id="reading-method-capi_05621d297c56e77d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSpriteParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L25533)

  **Call shape [`glSpriteParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L25533):**

  ```lm2
  image.gpu\sdl\glSpriteParameterivSGIX(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12889) · [LMX adapter: image.lm2:25492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25492)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92d15f496e5dc9b2).

  <a id="reading-method-capi_92d15f496e5dc9b2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStartTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L41681)

  **Call shape [`glStartTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L41681):**

  ```lm2
  image.gpu\sdl\glStartTilingQCOM(input_x input_y input_width input_height input_preserveMask)
  ```

  Source: [SDL_opengles2_gl2ext.h:4014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-4014) · [LMX adapter: image.lm2:41671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41671) · [gl.xml:23591](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23591)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88bdcb0da48a6d6c).

  <a id="reading-method-capi_88bdcb0da48a6d6c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSubpixelPrecisionBiasNV`](../../docs/core_catalog/bindings/image.lm2#L9896)

  **Call shape [`glSubpixelPrecisionBiasNV`](../../docs/core_catalog/bindings/image.lm2#L9896):**

  ```lm2
  image.gpu\sdl\glSubpixelPrecisionBiasNV(input_xbits input_ybits)
  ```

  Source: [SDL_opengl_glext.h:10088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10088) · [LMX adapter: image.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9890) · [gl.xml:23750](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23750)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9de870c347138979).

  <a id="reading-method-capi_9de870c347138979"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
