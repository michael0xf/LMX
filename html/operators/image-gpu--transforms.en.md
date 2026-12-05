# Coordinates and transformations

Coordinates and transformations — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L27785) — Sets the current scissor state on a command buffer.
- [`image\gpu\SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L27796) — Sets the current viewport state on a command buffer.
- [`image\gpu\glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L18439)
- [`image\gpu\glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L18444)
- [`image\gpu\glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/image.lm2#L19766)
- [`image\gpu\glScissor`](../../docs/core_catalog/bindings/image.lm2#L3595)
- [`image\gpu\glScissorArrayv`](../../docs/core_catalog/bindings/image.lm2#L11329)
- [`image\gpu\glScissorArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L11334)
- [`image\gpu\glScissorArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L11339)
- [`image\gpu\glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L11344)
- [`image\gpu\glScissorExclusiveNV`](../../docs/core_catalog/bindings/image.lm2#L3600)
- [`image\gpu\glScissorIndexed`](../../docs/core_catalog/bindings/image.lm2#L9430)
- [`image\gpu\glScissorIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L9435)
- [`image\gpu\glScissorIndexedOES`](../../docs/core_catalog/bindings/image.lm2#L9440)
- [`image\gpu\glScissorIndexedv`](../../docs/core_catalog/bindings/image.lm2#L15244)
- [`image\gpu\glScissorIndexedvNV`](../../docs/core_catalog/bindings/image.lm2#L15249)
- [`image\gpu\glScissorIndexedvOES`](../../docs/core_catalog/bindings/image.lm2#L15254)
- [`image\gpu\glViewport`](../../docs/core_catalog/bindings/image.lm2#L3605)
- [`image\gpu\glViewportArrayv`](../../docs/core_catalog/bindings/image.lm2#L11349)
- [`image\gpu\glViewportArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L11354)
- [`image\gpu\glViewportArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L11359)
- [`image\gpu\glViewportIndexedf`](../../docs/core_catalog/bindings/image.lm2#L14475)
- [`image\gpu\glViewportIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L14480)
- [`image\gpu\glViewportIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L14485)
- [`image\gpu\glViewportIndexedfv`](../../docs/core_catalog/bindings/image.lm2#L15779)
- [`image\gpu\glViewportIndexedfvNV`](../../docs/core_catalog/bindings/image.lm2#L15784)
- [`image\gpu\glViewportIndexedfvOES`](../../docs/core_catalog/bindings/image.lm2#L15789)
- [`image\gpu\glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/image.lm2#L14769)
- [`image\gpu\scb_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L63727)
- [`image\gpu\scb_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L63620)
- [`image\gpu\sg_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L63562)
- [`image\gpu\sg_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L63329)
- [`image\gpu\sgl_viewport`](../../docs/core_catalog/bindings/image.lm2#L63543)
- [`image\gpu\sgl_viewportf`](../../docs/core_catalog/bindings/image.lm2#L63310)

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

- [`image\gpu\glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/image.lm2#L3308)
- [`image\gpu\glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/image.lm2#L23644)
- [`image\gpu\glLoadIdentity`](../../docs/core_catalog/bindings/image.lm2#L24767)
- [`image\gpu\glLoadMatrixd`](../../docs/core_catalog/bindings/image.lm2#L27483)
- [`image\gpu\glLoadMatrixf`](../../docs/core_catalog/bindings/image.lm2#L27488)
- [`image\gpu\glLoadMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L27493)
- [`image\gpu\glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L24898)
- [`image\gpu\glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L27498)
- [`image\gpu\glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L24903)
- [`image\gpu\glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L27503)
- [`image\gpu\glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L27508)
- [`image\gpu\glMatrixFrustumEXT`](../../docs/core_catalog/bindings/image.lm2#L8682)
- [`image\gpu\glMatrixIndexubvARB`](../../docs/core_catalog/bindings/image.lm2#L5225)
- [`image\gpu\glMatrixIndexuivARB`](../../docs/core_catalog/bindings/image.lm2#L5230)
- [`image\gpu\glMatrixIndexusvARB`](../../docs/core_catalog/bindings/image.lm2#L5235)
- [`image\gpu\glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L15821)
- [`image\gpu\glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L15826)
- [`image\gpu\glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/image.lm2#L30469)
- [`image\gpu\glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L15831)
- [`image\gpu\glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L15868)
- [`image\gpu\glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L15873)
- [`image\gpu\glMatrixLoaddEXT`](../../docs/core_catalog/bindings/image.lm2#L15878)
- [`image\gpu\glMatrixLoadfEXT`](../../docs/core_catalog/bindings/image.lm2#L15883)
- [`image\gpu\glMatrixMode`](../../docs/core_catalog/bindings/image.lm2#L30474)
- [`image\gpu\glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L15836)
- [`image\gpu\glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L15841)
- [`image\gpu\glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L15846)
- [`image\gpu\glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L15888)
- [`image\gpu\glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L15893)
- [`image\gpu\glMatrixMultdEXT`](../../docs/core_catalog/bindings/image.lm2#L15898)
- [`image\gpu\glMatrixMultfEXT`](../../docs/core_catalog/bindings/image.lm2#L15903)
- [`image\gpu\glMatrixOrthoEXT`](../../docs/core_catalog/bindings/image.lm2#L8687)
- [`image\gpu\glMatrixPopEXT`](../../docs/core_catalog/bindings/image.lm2#L30479)
- [`image\gpu\glMatrixPushEXT`](../../docs/core_catalog/bindings/image.lm2#L30484)
- [`image\gpu\glMatrixRotatedEXT`](../../docs/core_catalog/bindings/image.lm2#L8632)
- [`image\gpu\glMatrixRotatefEXT`](../../docs/core_catalog/bindings/image.lm2#L14563)
- [`image\gpu\glMatrixScaledEXT`](../../docs/core_catalog/bindings/image.lm2#L8534)
- [`image\gpu\glMatrixScalefEXT`](../../docs/core_catalog/bindings/image.lm2#L14230)
- [`image\gpu\glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/image.lm2#L8539)
- [`image\gpu\glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/image.lm2#L14235)
- [`image\gpu\glMultMatrixd`](../../docs/core_catalog/bindings/image.lm2#L27513)
- [`image\gpu\glMultMatrixf`](../../docs/core_catalog/bindings/image.lm2#L27518)
- [`image\gpu\glMultMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L27523)
- [`image\gpu\glMultTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L24908)
- [`image\gpu\glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L27528)
- [`image\gpu\glMultTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L24913)
- [`image\gpu\glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L27533)
- [`image\gpu\glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L27538)
- [`image\gpu\glPopMatrix`](../../docs/core_catalog/bindings/image.lm2#L24812)
- [`image\gpu\glPushMatrix`](../../docs/core_catalog/bindings/image.lm2#L24827)
- [`image\gpu\glTrackMatrixNV`](../../docs/core_catalog/bindings/image.lm2#L31663)
- [`image\gpu\sgl_load_identity`](../../docs/core_catalog/bindings/image.lm2#L64597)
- [`image\gpu\sgl_load_matrix`](../../docs/core_catalog/bindings/image.lm2#L64683)
- [`image\gpu\sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L64688)
- [`image\gpu\sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/image.lm2#L64602)
- [`image\gpu\sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/image.lm2#L64607)
- [`image\gpu\sgl_mult_matrix`](../../docs/core_catalog/bindings/image.lm2#L64693)
- [`image\gpu\sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L64698)
- [`image\gpu\sgl_pop_matrix`](../../docs/core_catalog/bindings/image.lm2#L64627)
- [`image\gpu\sgl_push_matrix`](../../docs/core_catalog/bindings/image.lm2#L64637)
- [`image\gpu\glQueryMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L27549)

<a id="family-transforms-projection"></a>
### Projection and coordinate transforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `l`, `r`, `b`, `t` | Left/right and bottom/top projection-volume boundaries. |
| `near_val`, `far_val`, `z_near`, `z_far`, `n`, `f` | Near and far clipping planes. |
| `fov_y`, `aspect` | Vertical field of view and viewport width/height ratio. sgl_perspective uses radians. |
| `angle`, `angle_rad`, `x`, `y`, `z` | Rotation angle/axis, or translation/scale components. angle_rad is radians; glRotate takes degrees. |

- [`image\gpu\glFrustum`](../../docs/core_catalog/bindings/image.lm2#L2920)
- [`image\gpu\glFrustumfOES`](../../docs/core_catalog/bindings/image.lm2#L25695)
- [`image\gpu\glFrustumxOES`](../../docs/core_catalog/bindings/image.lm2#L25700)
- [`image\gpu\glOrtho`](../../docs/core_catalog/bindings/image.lm2#L2925)
- [`image\gpu\glOrthofOES`](../../docs/core_catalog/bindings/image.lm2#L25705)
- [`image\gpu\glOrthoxOES`](../../docs/core_catalog/bindings/image.lm2#L25710)
- [`image\gpu\glRotated`](../../docs/core_catalog/bindings/image.lm2#L2843)
- [`image\gpu\glRotatef`](../../docs/core_catalog/bindings/image.lm2#L24927)
- [`image\gpu\glRotatexOES`](../../docs/core_catalog/bindings/image.lm2#L24932)
- [`image\gpu\glScaled`](../../docs/core_catalog/bindings/image.lm2#L3123)
- [`image\gpu\glScalef`](../../docs/core_catalog/bindings/image.lm2#L26665)
- [`image\gpu\glScalexOES`](../../docs/core_catalog/bindings/image.lm2#L26670)
- [`image\gpu\glTranslated`](../../docs/core_catalog/bindings/image.lm2#L3128)
- [`image\gpu\glTranslatef`](../../docs/core_catalog/bindings/image.lm2#L26675)
- [`image\gpu\glTranslatexOES`](../../docs/core_catalog/bindings/image.lm2#L26680)
- [`image\gpu\sgl_frustum`](../../docs/core_catalog/bindings/image.lm2#L62881)
- [`image\gpu\sgl_ortho`](../../docs/core_catalog/bindings/image.lm2#L62886)
- [`image\gpu\sgl_rotate`](../../docs/core_catalog/bindings/image.lm2#L62794)
- [`image\gpu\sgl_scale`](../../docs/core_catalog/bindings/image.lm2#L63091)
- [`image\gpu\sgl_translate`](../../docs/core_catalog/bindings/image.lm2#L63096)
- [`image\gpu\sgl_perspective`](../../docs/core_catalog/bindings/image.lm2#L62866)

<a id="family-transforms-raster-position"></a>
### Raster-data position

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Raster position as components or an array. RasterPos applies current matrices; WindowPos specifies window coordinates directly. |

- [`image\gpu\glRasterPos2d`](../../docs/core_catalog/bindings/image.lm2#L3086)
- [`image\gpu\glRasterPos2dv`](../../docs/core_catalog/bindings/image.lm2#L28514)
- [`image\gpu\glRasterPos2f`](../../docs/core_catalog/bindings/image.lm2#L26578)
- [`image\gpu\glRasterPos2fv`](../../docs/core_catalog/bindings/image.lm2#L28519)
- [`image\gpu\glRasterPos2i`](../../docs/core_catalog/bindings/image.lm2#L3562)
- [`image\gpu\glRasterPos2iv`](../../docs/core_catalog/bindings/image.lm2#L28524)
- [`image\gpu\glRasterPos2s`](../../docs/core_catalog/bindings/image.lm2#L26583)
- [`image\gpu\glRasterPos2sv`](../../docs/core_catalog/bindings/image.lm2#L28529)
- [`image\gpu\glRasterPos2xOES`](../../docs/core_catalog/bindings/image.lm2#L26588)
- [`image\gpu\glRasterPos2xvOES`](../../docs/core_catalog/bindings/image.lm2#L27087)
- [`image\gpu\glRasterPos3d`](../../docs/core_catalog/bindings/image.lm2#L3118)
- [`image\gpu\glRasterPos3dv`](../../docs/core_catalog/bindings/image.lm2#L28534)
- [`image\gpu\glRasterPos3f`](../../docs/core_catalog/bindings/image.lm2#L26650)
- [`image\gpu\glRasterPos3fv`](../../docs/core_catalog/bindings/image.lm2#L28539)
- [`image\gpu\glRasterPos3i`](../../docs/core_catalog/bindings/image.lm2#L3617)
- [`image\gpu\glRasterPos3iv`](../../docs/core_catalog/bindings/image.lm2#L28544)
- [`image\gpu\glRasterPos3s`](../../docs/core_catalog/bindings/image.lm2#L26655)
- [`image\gpu\glRasterPos3sv`](../../docs/core_catalog/bindings/image.lm2#L28549)
- [`image\gpu\glRasterPos3xOES`](../../docs/core_catalog/bindings/image.lm2#L26660)
- [`image\gpu\glRasterPos3xvOES`](../../docs/core_catalog/bindings/image.lm2#L27092)
- [`image\gpu\glRasterPos4d`](../../docs/core_catalog/bindings/image.lm2#L3161)
- [`image\gpu\glRasterPos4dv`](../../docs/core_catalog/bindings/image.lm2#L28554)
- [`image\gpu\glRasterPos4f`](../../docs/core_catalog/bindings/image.lm2#L26743)
- [`image\gpu\glRasterPos4fv`](../../docs/core_catalog/bindings/image.lm2#L28559)
- [`image\gpu\glRasterPos4i`](../../docs/core_catalog/bindings/image.lm2#L3650)
- [`image\gpu\glRasterPos4iv`](../../docs/core_catalog/bindings/image.lm2#L28564)
- [`image\gpu\glRasterPos4s`](../../docs/core_catalog/bindings/image.lm2#L26748)
- [`image\gpu\glRasterPos4sv`](../../docs/core_catalog/bindings/image.lm2#L28569)
- [`image\gpu\glRasterPos4xOES`](../../docs/core_catalog/bindings/image.lm2#L26753)
- [`image\gpu\glRasterPos4xvOES`](../../docs/core_catalog/bindings/image.lm2#L27097)

<a id="family-transforms-camera"></a>
### Camera, angles and aspect-fit regions

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `eye_x`, `eye_y`, `eye_z`, `center_x`, `center_y`, `center_z`, `up_x`, `up_y`, `up_z` | Camera position, look-at point and up vector for a view matrix. |
| `deg`, `rad` | Angle to convert between degrees and radians. |
| `width`, `height`, `desc` | Source dimensions and fit-to-target settings. |

- [`image\gpu\sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L62941)
- [`image\gpu\sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L62853)
- [`image\gpu\sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L62804)
- [`image\gpu\slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L63575)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
