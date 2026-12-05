# Color, depth and raster state — 2

Color, depth and raster state — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glStencilClearTagEXT`](../../docs/core_catalog/bindings/image.lm2#L5560)
- [`image\gpu\glStencilFunc`](../../docs/core_catalog/bindings/image.lm2#L12423)
- [`image\gpu\glStencilFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L18993)
- [`image\gpu\glStencilFuncSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L19006)
- [`image\gpu\glStencilMask`](../../docs/core_catalog/bindings/image.lm2#L30377)
- [`image\gpu\glStencilMaskSeparate`](../../docs/core_catalog/bindings/image.lm2#L29662)
- [`image\gpu\glStencilOp`](../../docs/core_catalog/bindings/image.lm2#L29754)
- [`image\gpu\glStencilOpSeparate`](../../docs/core_catalog/bindings/image.lm2#L29711)
- [`image\gpu\glStencilOpSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L29716)
- [`image\gpu\glStencilOpValueAMD`](../../docs/core_catalog/bindings/image.lm2#L29732)

<a id="family-raster-state-lighting"></a>
### Lighting and materials

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mode` | Lighting/fog mode and fog coordinate or value. |

- [`image\gpu\glShadeModel`](../../docs/core_catalog/bindings/image.lm2#L30519)

<a id="family-raster-state-raster"></a>
### Rasterization and multisampling

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pname`, `index`, `val` | Selected raster/sample-state parameter, index and value or output array. |

- [`image\gpu\glSetMultisamplefvAMD`](../../docs/core_catalog/bindings/image.lm2#L20754)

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

- [`image\gpu\glSecondaryColor3dEXT`](../../docs/core_catalog/bindings/image.lm2#L2970)
- [`image\gpu\glSecondaryColor3dv`](../../docs/core_catalog/bindings/image.lm2#L28584)
- [`image\gpu\glSecondaryColor3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L28589)
- [`image\gpu\glSecondaryColor3f`](../../docs/core_catalog/bindings/image.lm2#L25947)
- [`image\gpu\glSecondaryColor3fEXT`](../../docs/core_catalog/bindings/image.lm2#L25952)
- [`image\gpu\glSecondaryColor3fv`](../../docs/core_catalog/bindings/image.lm2#L28594)
- [`image\gpu\glSecondaryColor3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L28599)
- [`image\gpu\glSecondaryColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L32623)
- [`image\gpu\glSecondaryColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L28604)
- [`image\gpu\glSecondaryColor3i`](../../docs/core_catalog/bindings/image.lm2#L3442)
- [`image\gpu\glSecondaryColor3iEXT`](../../docs/core_catalog/bindings/image.lm2#L3447)
- [`image\gpu\glSecondaryColor3iv`](../../docs/core_catalog/bindings/image.lm2#L28609)
- [`image\gpu\glSecondaryColor3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L28614)
- [`image\gpu\glSecondaryColor3s`](../../docs/core_catalog/bindings/image.lm2#L25957)
- [`image\gpu\glSecondaryColor3sEXT`](../../docs/core_catalog/bindings/image.lm2#L25962)
- [`image\gpu\glSecondaryColor3sv`](../../docs/core_catalog/bindings/image.lm2#L28619)
- [`image\gpu\glSecondaryColor3svEXT`](../../docs/core_catalog/bindings/image.lm2#L28624)
- [`image\gpu\glSecondaryColor3ub`](../../docs/core_catalog/bindings/image.lm2#L25967)
- [`image\gpu\glSecondaryColor3ubEXT`](../../docs/core_catalog/bindings/image.lm2#L25972)
- [`image\gpu\glSecondaryColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L28629)
- [`image\gpu\glSecondaryColor3ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L28634)
- [`image\gpu\glSecondaryColor3ui`](../../docs/core_catalog/bindings/image.lm2#L31252)
- [`image\gpu\glSecondaryColor3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L31257)
- [`image\gpu\glSecondaryColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L28639)
- [`image\gpu\glSecondaryColor3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L28644)
- [`image\gpu\glSecondaryColor3us`](../../docs/core_catalog/bindings/image.lm2#L25977)
- [`image\gpu\glSecondaryColor3usEXT`](../../docs/core_catalog/bindings/image.lm2#L25982)
- [`image\gpu\glSecondaryColor3usv`](../../docs/core_catalog/bindings/image.lm2#L28649)
- [`image\gpu\glSecondaryColor3usvEXT`](../../docs/core_catalog/bindings/image.lm2#L28654)
- [`image\gpu\glSecondaryColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L5578)
- [`image\gpu\glSecondaryColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L32287)
- [`image\gpu\glSecondaryColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L16697)
- [`image\gpu\sg_color_lerp`](../../docs/core_catalog/bindings/image.lm2#L63944)
- [`image\gpu\sg_color_lerp_precise`](../../docs/core_catalog/bindings/image.lm2#L63949)
- [`image\gpu\sg_color_multiply`](../../docs/core_catalog/bindings/image.lm2#L63919)
- [`image\gpu\sg_make_color`](../../docs/core_catalog/bindings/image.lm2#L65876)
- [`image\gpu\sg_make_color_1i`](../../docs/core_catalog/bindings/image.lm2#L65773)
- [`image\gpu\sg_make_color_4b`](../../docs/core_catalog/bindings/image.lm2#L65881)
- [`image\gpu\sgl_c3b`](../../docs/core_catalog/bindings/image.lm2#L65853)
- [`image\gpu\sgl_c3f`](../../docs/core_catalog/bindings/image.lm2#L62903)
- [`image\gpu\sgl_c4b`](../../docs/core_catalog/bindings/image.lm2#L65886)
- [`image\gpu\sgl_c4f`](../../docs/core_catalog/bindings/image.lm2#L62926)

<a id="family-raster-state-extra-color"></a>
### Color and write masks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `rgba` | Packed current-vertex color. |
| `res`, `in`, `outX`, `outY`, `outZ`, `outW` | Result register, source and component write selectors. |

- [`image\gpu\glWriteMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L31335)
- [`image\gpu\sgl_c1i`](../../docs/core_catalog/bindings/image.lm2#L65778)

<a id="family-raster-state-precision"></a>
### Tiles, sprites and subpixel precision

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `width`, `height`, `preserveMask` | Tiled-rendering rectangle and mask of contents preserved at begin/end. |
| `pname`, `param`, `params` | Sprite property and value/array. |
| `xbits`, `ybits` | Subpixel precision bits for each axis. |

- [`image\gpu\glSpriteParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L13900)
- [`image\gpu\glSpriteParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16195)
- [`image\gpu\glSpriteParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L8890)
- [`image\gpu\glSpriteParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L16200)
- [`image\gpu\glStartTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L32560)
- [`image\gpu\glSubpixelPrecisionBiasNV`](../../docs/core_catalog/bindings/image.lm2#L32571)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
