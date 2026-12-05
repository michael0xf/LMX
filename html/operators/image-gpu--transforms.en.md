# Coordinates and transformations

Coordinates and transformations — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\SDL_SetGPUScissor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54399) — Sets the current scissor state on a command buffer.
- [`image\gpu\SDL_SetGPUViewport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54454) — Sets the current viewport state on a command buffer.
- [`image\gpu\glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85521)
- [`image\gpu\glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85536)
- [`image\gpu\glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85551)
- [`image\gpu\glScissor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93097)
- [`image\gpu\glScissorArrayv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93112)
- [`image\gpu\glScissorArrayvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93126)
- [`image\gpu\glScissorArrayvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93140)
- [`image\gpu\glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93154)
- [`image\gpu\glScissorExclusiveNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93168)
- [`image\gpu\glScissorIndexed`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93183)
- [`image\gpu\glScissorIndexedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93199)
- [`image\gpu\glScissorIndexedOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93215)
- [`image\gpu\glScissorIndexedv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93231)
- [`image\gpu\glScissorIndexedvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93244)
- [`image\gpu\glScissorIndexedvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93257)
- [`image\gpu\glViewport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105798)
- [`image\gpu\glViewportArrayv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105813)
- [`image\gpu\glViewportArrayvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105827)
- [`image\gpu\glViewportArrayvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105841)
- [`image\gpu\glViewportIndexedf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105855)
- [`image\gpu\glViewportIndexedfNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105871)
- [`image\gpu\glViewportIndexedfOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105887)
- [`image\gpu\glViewportIndexedfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105903)
- [`image\gpu\glViewportIndexedfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105916)
- [`image\gpu\glViewportIndexedfvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105929)
- [`image\gpu\glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105942)
- [`image\gpu\scb_apply_viewport`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4889)
- [`image\gpu\scb_apply_viewportf`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4906)
- [`image\gpu\sg_apply_viewport`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5978)
- [`image\gpu\sg_apply_viewportf`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5994)
- [`image\gpu\sgl_viewport`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8980)
- [`image\gpu\sgl_viewportf`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8996)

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

- [`image\gpu\glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67425)
- [`image\gpu\glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78140)
- [`image\gpu\glLoadIdentity`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81663)
- [`image\gpu\glLoadMatrixd`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81686)
- [`image\gpu\glLoadMatrixf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81698)
- [`image\gpu\glLoadMatrixxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81710)
- [`image\gpu\glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81749)
- [`image\gpu\glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81761)
- [`image\gpu\glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81773)
- [`image\gpu\glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81785)
- [`image\gpu\glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81797)
- [`image\gpu\glMatrixFrustumEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82553)
- [`image\gpu\glMatrixIndexubvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82586)
- [`image\gpu\glMatrixIndexuivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82599)
- [`image\gpu\glMatrixIndexusvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82612)
- [`image\gpu\glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82625)
- [`image\gpu\glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82638)
- [`image\gpu\glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82651)
- [`image\gpu\glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82663)
- [`image\gpu\glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82676)
- [`image\gpu\glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82689)
- [`image\gpu\glMatrixLoaddEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82702)
- [`image\gpu\glMatrixLoadfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82715)
- [`image\gpu\glMatrixMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82728)
- [`image\gpu\glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82740)
- [`image\gpu\glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82753)
- [`image\gpu\glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82766)
- [`image\gpu\glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82779)
- [`image\gpu\glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82792)
- [`image\gpu\glMatrixMultdEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82805)
- [`image\gpu\glMatrixMultfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82818)
- [`image\gpu\glMatrixOrthoEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82831)
- [`image\gpu\glMatrixPopEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82849)
- [`image\gpu\glMatrixPushEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82861)
- [`image\gpu\glMatrixRotatedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82873)
- [`image\gpu\glMatrixRotatefEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82889)
- [`image\gpu\glMatrixScaledEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82905)
- [`image\gpu\glMatrixScalefEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82920)
- [`image\gpu\glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82935)
- [`image\gpu\glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82950)
- [`image\gpu\glMultMatrixd`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83103)
- [`image\gpu\glMultMatrixf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83115)
- [`image\gpu\glMultMatrixxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83127)
- [`image\gpu\glMultTransposeMatrixd`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83139)
- [`image\gpu\glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83151)
- [`image\gpu\glMultTransposeMatrixf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83163)
- [`image\gpu\glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83175)
- [`image\gpu\glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83187)
- [`image\gpu\glPopMatrix`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88125)
- [`image\gpu\glPushMatrix`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91260)
- [`image\gpu\glTrackMatrixNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98378)
- [`image\gpu\sgl_load_identity`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8166)
- [`image\gpu\sgl_load_matrix`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8177)
- [`image\gpu\sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8201)
- [`image\gpu\sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8257)
- [`image\gpu\sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8268)
- [`image\gpu\sgl_mult_matrix`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8290)
- [`image\gpu\sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8302)
- [`image\gpu\sgl_pop_matrix`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8380)
- [`image\gpu\sgl_push_matrix`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8402)
- [`image\gpu\glQueryMatrixxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91309)

<a id="family-transforms-projection"></a>
### Projection and coordinate transforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `l`, `r`, `b`, `t` | Left/right and bottom/top projection-volume boundaries. |
| `near_val`, `far_val`, `z_near`, `z_far`, `n`, `f` | Near and far clipping planes. |
| `fov_y`, `aspect` | Vertical field of view and viewport width/height ratio. sgl_perspective uses radians. |
| `angle`, `angle_rad`, `x`, `y`, `z` | Rotation angle/axis, or translation/scale components. angle_rad is radians; glRotate takes degrees. |

- [`image\gpu\glFrustum`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72108)
- [`image\gpu\glFrustumfOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72125)
- [`image\gpu\glFrustumxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72142)
- [`image\gpu\glOrtho`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86916)
- [`image\gpu\glOrthofOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86933)
- [`image\gpu\glOrthoxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86950)
- [`image\gpu\glRotated`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92754)
- [`image\gpu\glRotatef`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92769)
- [`image\gpu\glRotatexOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92784)
- [`image\gpu\glScaled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93055)
- [`image\gpu\glScalef`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93069)
- [`image\gpu\glScalexOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93083)
- [`image\gpu\glTranslated`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98513)
- [`image\gpu\glTranslatef`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98527)
- [`image\gpu\glTranslatexOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98541)
- [`image\gpu\sgl_frustum`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8115)
- [`image\gpu\sgl_ortho`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8336)
- [`image\gpu\sgl_rotate`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8436)
- [`image\gpu\sgl_scale`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8451)
- [`image\gpu\sgl_translate`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8558)
- [`image\gpu\sgl_perspective`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8353)

<a id="family-transforms-raster-position"></a>
### Raster-data position

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Raster position as components or an array. RasterPos applies current matrices; WindowPos specifies window coordinates directly. |

- [`image\gpu\glRasterPos2d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91365)
- [`image\gpu\glRasterPos2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91378)
- [`image\gpu\glRasterPos2f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91390)
- [`image\gpu\glRasterPos2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91403)
- [`image\gpu\glRasterPos2i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91415)
- [`image\gpu\glRasterPos2iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91428)
- [`image\gpu\glRasterPos2s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91440)
- [`image\gpu\glRasterPos2sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91453)
- [`image\gpu\glRasterPos2xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91465)
- [`image\gpu\glRasterPos2xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91478)
- [`image\gpu\glRasterPos3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91490)
- [`image\gpu\glRasterPos3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91504)
- [`image\gpu\glRasterPos3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91516)
- [`image\gpu\glRasterPos3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91530)
- [`image\gpu\glRasterPos3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91542)
- [`image\gpu\glRasterPos3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91556)
- [`image\gpu\glRasterPos3s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91568)
- [`image\gpu\glRasterPos3sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91582)
- [`image\gpu\glRasterPos3xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91594)
- [`image\gpu\glRasterPos3xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91608)
- [`image\gpu\glRasterPos4d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91620)
- [`image\gpu\glRasterPos4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91635)
- [`image\gpu\glRasterPos4f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91647)
- [`image\gpu\glRasterPos4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91662)
- [`image\gpu\glRasterPos4i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91674)
- [`image\gpu\glRasterPos4iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91689)
- [`image\gpu\glRasterPos4s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91701)
- [`image\gpu\glRasterPos4sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91716)
- [`image\gpu\glRasterPos4xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91728)
- [`image\gpu\glRasterPos4xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91743)

<a id="family-transforms-camera"></a>
### Camera, angles and aspect-fit regions

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `eye_x`, `eye_y`, `eye_z`, `center_x`, `center_y`, `center_z`, `up_x`, `up_y`, `up_z` | Camera position, look-at point and up vector for a view matrix. |
| `deg`, `rad` | Angle to convert between degrees and radians. |
| `width`, `height`, `desc` | Source dimensions and fit-to-target settings. |

- [`image\gpu\sgl_deg`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8012)
- [`image\gpu\sgl_lookat`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8213)
- [`image\gpu\sgl_rad`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8424)
- [`image\gpu\slbx_letterbox`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9034)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
