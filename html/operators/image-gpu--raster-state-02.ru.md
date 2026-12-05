# Цвет, глубина и raster state — 2

Цвет, глубина и raster state — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-raster-state"></a>
## Цвет, глубина и raster state

Состояние растеризации определяет, какие фрагменты проходят проверки и как их цвет записывается в результат. Настройки цвета, смешивания, глубины и stencil действуют вместе с выбранной геометрией и целью рисования.

<a id="family-raster-state-depth"></a>
### Глубина и stencil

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
### Освещение и материалы

- `image\gpu\glShadeModel`

<a id="family-raster-state-raster"></a>
### Растеризация и multisampling

- `image\gpu\glSetMultisamplefvAMD`

<a id="family-raster-state-color"></a>
### Цвета и маски записи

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
### Цвет и маски записи

- `image\gpu\glWriteMaskEXT`
- `image\gpu\sgl_c1i`

<a id="family-raster-state-precision"></a>
### Плитки, спрайты и субпиксельная точность

- `image\gpu\glSpriteParameterfSGIX`
- `image\gpu\glSpriteParameterfvSGIX`
- `image\gpu\glSpriteParameteriSGIX`
- `image\gpu\glSpriteParameterivSGIX`
- `image\gpu\glStartTilingQCOM`
- `image\gpu\glSubpixelPrecisionBiasNV`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
