# Координаты и преобразования

Координаты и преобразования — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `width`, `height`, `w`, `h`, `left`, `bottom`, `v`, `viewport`, `scissor` | Начало и размеры viewport/scissor, отдельно или в структуре/массиве. Они задаются в координатах цели рисования. |
| `first`, `count`, `index`, `gpu` | Первый viewport, число последовательных областей, индекс одной области или GPU. |
| `render_pass`, `cb`, `origin_top_left` | Графический проход/командный буфер и выбор начала координат в левом верхнем углу. |
| `xcoeff`, `ycoeff` | Коэффициенты коррекции viewport по двум осям. |

- [`image\gpu\SDL_SetGPUScissor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54399) — Задать текущее состояние scissor в буфере команд.
- [`image\gpu\SDL_SetGPUViewport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54454) — Задать текущее состояние viewport в буфере команд.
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
### Матрицы и стек преобразований

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `m`, `matrix`, `transform` | Матрица преобразования; варианты Load заменяют текущую матрицу, Mult умножают её на переданную. |
| `mode`, `matrixMode`, `target`, `index`, `indices`, `size`, `address` | Выбор матричного стека/палитры, индекс или массив индексов и адрес матрицы для запроса. |
| `x`, `y`, `z`, `angle` | Перенос/масштаб по осям либо ось и угол поворота. В glRotate угол задаётся в градусах. |
| `left`, `right`, `bottom`, `top`, `zNear`, `zFar` | Границы проекционного объёма. |
| `pname`, `params`, `mantissa`, `exponent` | Выбранная матрица/свойство и выходные компоненты; запрос fixed-point матрицы возвращает мантиссы и показатели отдельно. |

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
### Проекция и преобразование координат

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `l`, `r`, `b`, `t` | Границы левой/правой, нижней/верхней плоскостей проекционного объёма. |
| `near_val`, `far_val`, `z_near`, `z_far`, `n`, `f` | Ближняя и дальняя плоскости отсечения. |
| `fov_y`, `aspect` | Вертикальный угол обзора и отношение ширины viewport к высоте. В sgl_perspective угол задаётся в радианах. |
| `angle`, `angle_rad`, `x`, `y`, `z` | Угол и ось поворота либо компоненты переноса/масштаба. angle_rad — радианы; glRotate принимает градусы. |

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
### Положение растровых данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Растровая позиция отдельными компонентами или массивом. RasterPos преобразует координаты текущими матрицами; WindowPos задаёт оконные координаты непосредственно. |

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
### Камера, углы и вписывание области

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `eye_x`, `eye_y`, `eye_z`, `center_x`, `center_y`, `center_z`, `up_x`, `up_y`, `up_z` | Положение камеры, точка взгляда и вектор «вверх» для построения матрицы вида. |
| `deg`, `rad` | Угол для перевода градусов в радианы или обратно. |
| `width`, `height`, `desc` | Размеры исходной области и настройки вписывания в цель рисования. |

- [`image\gpu\sgl_deg`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8012)
- [`image\gpu\sgl_lookat`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8213)
- [`image\gpu\sgl_rad`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8424)
- [`image\gpu\slbx_letterbox`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9034)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
