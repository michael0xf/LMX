# Color, depth and raster state — 2

Color, depth and raster state — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glStencilClearTagEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94374)
- [`image\gpu\glStencilFunc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94420)
- [`image\gpu\glStencilFuncSeparate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94434)
- [`image\gpu\glStencilFuncSeparateATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94449)
- [`image\gpu\glStencilMask`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94464)
- [`image\gpu\glStencilMaskSeparate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94476)
- [`image\gpu\glStencilOp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94489)
- [`image\gpu\glStencilOpSeparate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94503)
- [`image\gpu\glStencilOpSeparateATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94518)
- [`image\gpu\glStencilOpValueAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94533)

<a id="family-raster-state-lighting"></a>
### Lighting and materials

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mode` | Lighting/fog mode and fog coordinate or value. |

- [`image\gpu\glShadeModel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93973)

<a id="family-raster-state-raster"></a>
### Rasterization and multisampling

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pname`, `index`, `val` | Selected raster/sample-state parameter, index and value or output array. |

- [`image\gpu\glSetMultisamplefvAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93959)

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

- [`image\gpu\glSecondaryColor3dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93336)
- [`image\gpu\glSecondaryColor3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93350)
- [`image\gpu\glSecondaryColor3dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93362)
- [`image\gpu\glSecondaryColor3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93374)
- [`image\gpu\glSecondaryColor3fEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93388)
- [`image\gpu\glSecondaryColor3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93402)
- [`image\gpu\glSecondaryColor3fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93414)
- [`image\gpu\glSecondaryColor3hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93426)
- [`image\gpu\glSecondaryColor3hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93440)
- [`image\gpu\glSecondaryColor3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93452)
- [`image\gpu\glSecondaryColor3iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93466)
- [`image\gpu\glSecondaryColor3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93480)
- [`image\gpu\glSecondaryColor3ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93492)
- [`image\gpu\glSecondaryColor3s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93504)
- [`image\gpu\glSecondaryColor3sEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93518)
- [`image\gpu\glSecondaryColor3sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93532)
- [`image\gpu\glSecondaryColor3svEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93544)
- [`image\gpu\glSecondaryColor3ub`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93556)
- [`image\gpu\glSecondaryColor3ubEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93570)
- [`image\gpu\glSecondaryColor3ubv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93584)
- [`image\gpu\glSecondaryColor3ubvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93596)
- [`image\gpu\glSecondaryColor3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93608)
- [`image\gpu\glSecondaryColor3uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93622)
- [`image\gpu\glSecondaryColor3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93636)
- [`image\gpu\glSecondaryColor3uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93648)
- [`image\gpu\glSecondaryColor3us`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93660)
- [`image\gpu\glSecondaryColor3usEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93674)
- [`image\gpu\glSecondaryColor3usv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93688)
- [`image\gpu\glSecondaryColor3usvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93700)
- [`image\gpu\glSecondaryColorFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93712)
- [`image\gpu\glSecondaryColorP3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93726)
- [`image\gpu\glSecondaryColorP3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93739)
- [`image\gpu\sg_color_lerp`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6022)
- [`image\gpu\sg_color_lerp_precise`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6036)
- [`image\gpu\sg_color_multiply`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6050)
- [`image\gpu\sg_make_color`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6696)
- [`image\gpu\sg_make_color_1i`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6711)
- [`image\gpu\sg_make_color_4b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6723)
- [`image\gpu\sgl_c3b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7882)
- [`image\gpu\sgl_c3f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7896)
- [`image\gpu\sgl_c4b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7910)
- [`image\gpu\sgl_c4f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7925)

<a id="family-raster-state-extra-color"></a>
### Color and write masks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `rgba` | Packed current-vertex color. |
| `res`, `in`, `outX`, `outY`, `outZ`, `outW` | Result register, source and component write selectors. |

- [`image\gpu\glWriteMaskEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106912)
- [`image\gpu\sgl_c1i`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7870)

<a id="family-raster-state-precision"></a>
### Tiles, sprites and subpixel precision

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `width`, `height`, `preserveMask` | Tiled-rendering rectangle and mask of contents preserved at begin/end. |
| `pname`, `param`, `params` | Sprite property and value/array. |
| `xbits`, `ybits` | Subpixel precision bits for each axis. |

- [`image\gpu\glSpriteParameterfSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94282)
- [`image\gpu\glSpriteParameterfvSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94295)
- [`image\gpu\glSpriteParameteriSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94308)
- [`image\gpu\glSpriteParameterivSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94321)
- [`image\gpu\glStartTilingQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94345)
- [`image\gpu\glSubpixelPrecisionBiasNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94674)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
