# Color, depth and raster state — 2

Color, depth and raster state — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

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

- `image\gpu\glStencilClearTagEXT`
- `image\gpu\glStencilFunc`
- `image\gpu\glStencilFuncSeparate`
- `image\gpu\glStencilFuncSeparateATI`
- `image\gpu\glStencilMask`
- `image\gpu\glStencilMaskSeparate`
- `image\gpu\glStencilOp`
- `image\gpu\glStencilOpSeparate`
- `image\gpu\glStencilOpSeparateATI`
- `image\gpu\glStencilOpValueAMD`

<a id="family-raster-state-lighting"></a>
### Lighting and materials

- `image\gpu\glShadeModel`

<a id="family-raster-state-raster"></a>
### Rasterization and multisampling

- `image\gpu\glSetMultisamplefvAMD`

<a id="family-raster-state-color"></a>
### Colors and write masks

- `image\gpu\glSecondaryColor3dEXT`
- `image\gpu\glSecondaryColor3dv`
- `image\gpu\glSecondaryColor3dvEXT`
- `image\gpu\glSecondaryColor3f`
- `image\gpu\glSecondaryColor3fEXT`
- `image\gpu\glSecondaryColor3fv`
- `image\gpu\glSecondaryColor3fvEXT`
- `image\gpu\glSecondaryColor3hNV`
- `image\gpu\glSecondaryColor3hvNV`
- `image\gpu\glSecondaryColor3i`
- `image\gpu\glSecondaryColor3iEXT`
- `image\gpu\glSecondaryColor3iv`
- `image\gpu\glSecondaryColor3ivEXT`
- `image\gpu\glSecondaryColor3s`
- `image\gpu\glSecondaryColor3sEXT`
- `image\gpu\glSecondaryColor3sv`
- `image\gpu\glSecondaryColor3svEXT`
- `image\gpu\glSecondaryColor3ub`
- `image\gpu\glSecondaryColor3ubEXT`
- `image\gpu\glSecondaryColor3ubv`
- `image\gpu\glSecondaryColor3ubvEXT`
- `image\gpu\glSecondaryColor3ui`
- `image\gpu\glSecondaryColor3uiEXT`
- `image\gpu\glSecondaryColor3uiv`
- `image\gpu\glSecondaryColor3uivEXT`
- `image\gpu\glSecondaryColor3us`
- `image\gpu\glSecondaryColor3usEXT`
- `image\gpu\glSecondaryColor3usv`
- `image\gpu\glSecondaryColor3usvEXT`
- `image\gpu\glSecondaryColorFormatNV`
- `image\gpu\glSecondaryColorP3ui`
- `image\gpu\glSecondaryColorP3uiv`
- `image\gpu\sg_color_lerp`
- `image\gpu\sg_color_lerp_precise`
- `image\gpu\sg_color_multiply`
- `image\gpu\sg_make_color`
- `image\gpu\sg_make_color_1i`
- `image\gpu\sg_make_color_4b`
- `image\gpu\sgl_c3b`
- `image\gpu\sgl_c3f`
- `image\gpu\sgl_c4b`
- `image\gpu\sgl_c4f`

<a id="family-raster-state-extra-color"></a>
### Color and write masks

- `image\gpu\glWriteMaskEXT`
- `image\gpu\sgl_c1i`

<a id="family-raster-state-precision"></a>
### Tiles, sprites and subpixel precision

- `image\gpu\glSpriteParameterfSGIX`
- `image\gpu\glSpriteParameterfvSGIX`
- `image\gpu\glSpriteParameteriSGIX`
- `image\gpu\glSpriteParameterivSGIX`
- `image\gpu\glStartTilingQCOM`
- `image\gpu\glSubpixelPrecisionBiasNV`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
