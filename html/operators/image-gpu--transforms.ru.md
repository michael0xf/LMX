# Координаты и преобразования

Координаты и преобразования — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-transforms"></a>
## Координаты и преобразования

Преобразования меняют систему координат; viewport задаёт область вывода, scissor ограничивает запись прямоугольником. Матрицу, размер области и единицы координат выбирайте согласованно.

Значения для viewport 800 × 600 и вложенной области scissor. Эти структуры содержат параметры, которые затем получает графический метод.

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
### Viewport и scissor

- `image\gpu\SDL_SetGPUScissor` — Задать текущее состояние scissor в буфере команд.
- `image\gpu\SDL_SetGPUViewport` — Задать текущее состояние viewport в буфере команд.
- `image\gpu\glMulticastScissorArrayvNVX`
- `image\gpu\glMulticastViewportArrayvNVX`
- `image\gpu\glMulticastViewportPositionWScaleNVX`
- `image\gpu\glScissor`
- `image\gpu\glScissorArrayv`
- `image\gpu\glScissorArrayvNV`
- `image\gpu\glScissorArrayvOES`
- `image\gpu\glScissorExclusiveArrayvNV`
- `image\gpu\glScissorExclusiveNV`
- `image\gpu\glScissorIndexed`
- `image\gpu\glScissorIndexedNV`
- `image\gpu\glScissorIndexedOES`
- `image\gpu\glScissorIndexedv`
- `image\gpu\glScissorIndexedvNV`
- `image\gpu\glScissorIndexedvOES`
- `image\gpu\glViewport`
- `image\gpu\glViewportArrayv`
- `image\gpu\glViewportArrayvNV`
- `image\gpu\glViewportArrayvOES`
- `image\gpu\glViewportIndexedf`
- `image\gpu\glViewportIndexedfNV`
- `image\gpu\glViewportIndexedfOES`
- `image\gpu\glViewportIndexedfv`
- `image\gpu\glViewportIndexedfvNV`
- `image\gpu\glViewportIndexedfvOES`
- `image\gpu\glViewportPositionWScaleNV`
- `image\gpu\scb_apply_viewport`
- `image\gpu\scb_apply_viewportf`
- `image\gpu\sg_apply_viewport`
- `image\gpu\sg_apply_viewportf`
- `image\gpu\sgl_viewport`
- `image\gpu\sgl_viewportf`

<a id="family-transforms-matrix"></a>
### Матрицы и стек преобразований

- `image\gpu\glCurrentPaletteMatrixARB`
- `image\gpu\glGetTrackMatrixivNV`
- `image\gpu\glLoadIdentity`
- `image\gpu\glLoadMatrixd`
- `image\gpu\glLoadMatrixf`
- `image\gpu\glLoadMatrixxOES`
- `image\gpu\glLoadTransposeMatrixd`
- `image\gpu\glLoadTransposeMatrixdARB`
- `image\gpu\glLoadTransposeMatrixf`
- `image\gpu\glLoadTransposeMatrixfARB`
- `image\gpu\glLoadTransposeMatrixxOES`
- `image\gpu\glMatrixFrustumEXT`
- `image\gpu\glMatrixIndexubvARB`
- `image\gpu\glMatrixIndexuivARB`
- `image\gpu\glMatrixIndexusvARB`
- `image\gpu\glMatrixLoad3x2fNV`
- `image\gpu\glMatrixLoad3x3fNV`
- `image\gpu\glMatrixLoadIdentityEXT`
- `image\gpu\glMatrixLoadTranspose3x3fNV`
- `image\gpu\glMatrixLoadTransposedEXT`
- `image\gpu\glMatrixLoadTransposefEXT`
- `image\gpu\glMatrixLoaddEXT`
- `image\gpu\glMatrixLoadfEXT`
- `image\gpu\glMatrixMode`
- `image\gpu\glMatrixMult3x2fNV`
- `image\gpu\glMatrixMult3x3fNV`
- `image\gpu\glMatrixMultTranspose3x3fNV`
- `image\gpu\glMatrixMultTransposedEXT`
- `image\gpu\glMatrixMultTransposefEXT`
- `image\gpu\glMatrixMultdEXT`
- `image\gpu\glMatrixMultfEXT`
- `image\gpu\glMatrixOrthoEXT`
- `image\gpu\glMatrixPopEXT`
- `image\gpu\glMatrixPushEXT`
- `image\gpu\glMatrixRotatedEXT`
- `image\gpu\glMatrixRotatefEXT`
- `image\gpu\glMatrixScaledEXT`
- `image\gpu\glMatrixScalefEXT`
- `image\gpu\glMatrixTranslatedEXT`
- `image\gpu\glMatrixTranslatefEXT`
- `image\gpu\glMultMatrixd`
- `image\gpu\glMultMatrixf`
- `image\gpu\glMultMatrixxOES`
- `image\gpu\glMultTransposeMatrixd`
- `image\gpu\glMultTransposeMatrixdARB`
- `image\gpu\glMultTransposeMatrixf`
- `image\gpu\glMultTransposeMatrixfARB`
- `image\gpu\glMultTransposeMatrixxOES`
- `image\gpu\glPopMatrix`
- `image\gpu\glPushMatrix`
- `image\gpu\glTrackMatrixNV`
- `image\gpu\sgl_load_identity`
- `image\gpu\sgl_load_matrix`
- `image\gpu\sgl_load_transpose_matrix`
- `image\gpu\sgl_matrix_mode_modelview`
- `image\gpu\sgl_matrix_mode_projection`
- `image\gpu\sgl_mult_matrix`
- `image\gpu\sgl_mult_transpose_matrix`
- `image\gpu\sgl_pop_matrix`
- `image\gpu\sgl_push_matrix`
- `image\gpu\glQueryMatrixxOES`

<a id="family-transforms-projection"></a>
### Проекция и преобразование координат

- `image\gpu\glFrustum`
- `image\gpu\glFrustumfOES`
- `image\gpu\glFrustumxOES`
- `image\gpu\glOrtho`
- `image\gpu\glOrthofOES`
- `image\gpu\glOrthoxOES`
- `image\gpu\glRotated`
- `image\gpu\glRotatef`
- `image\gpu\glRotatexOES`
- `image\gpu\glScaled`
- `image\gpu\glScalef`
- `image\gpu\glScalexOES`
- `image\gpu\glTranslated`
- `image\gpu\glTranslatef`
- `image\gpu\glTranslatexOES`
- `image\gpu\sgl_frustum`
- `image\gpu\sgl_ortho`
- `image\gpu\sgl_rotate`
- `image\gpu\sgl_scale`
- `image\gpu\sgl_translate`
- `image\gpu\sgl_perspective`

<a id="family-transforms-raster-position"></a>
### Положение растровых данных

- `image\gpu\glRasterPos2d`
- `image\gpu\glRasterPos2dv`
- `image\gpu\glRasterPos2f`
- `image\gpu\glRasterPos2fv`
- `image\gpu\glRasterPos2i`
- `image\gpu\glRasterPos2iv`
- `image\gpu\glRasterPos2s`
- `image\gpu\glRasterPos2sv`
- `image\gpu\glRasterPos2xOES`
- `image\gpu\glRasterPos2xvOES`
- `image\gpu\glRasterPos3d`
- `image\gpu\glRasterPos3dv`
- `image\gpu\glRasterPos3f`
- `image\gpu\glRasterPos3fv`
- `image\gpu\glRasterPos3i`
- `image\gpu\glRasterPos3iv`
- `image\gpu\glRasterPos3s`
- `image\gpu\glRasterPos3sv`
- `image\gpu\glRasterPos3xOES`
- `image\gpu\glRasterPos3xvOES`
- `image\gpu\glRasterPos4d`
- `image\gpu\glRasterPos4dv`
- `image\gpu\glRasterPos4f`
- `image\gpu\glRasterPos4fv`
- `image\gpu\glRasterPos4i`
- `image\gpu\glRasterPos4iv`
- `image\gpu\glRasterPos4s`
- `image\gpu\glRasterPos4sv`
- `image\gpu\glRasterPos4xOES`
- `image\gpu\glRasterPos4xvOES`

<a id="family-transforms-camera"></a>
### Камера, углы и вписывание области

- `image\gpu\sgl_deg`
- `image\gpu\sgl_lookat`
- `image\gpu\sgl_rad`
- `image\gpu\slbx_letterbox`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
