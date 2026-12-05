# Координаты и преобразования

Координаты и преобразования — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L62738) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L27785) — Задать текущее состояние scissor в буфере команд.
- [`image\gpu\SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L27796) — Задать текущее состояние viewport в буфере команд.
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
### Матрицы и стек преобразований

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `m`, `matrix`, `transform` | Матрица преобразования; варианты Load заменяют текущую матрицу, Mult умножают её на переданную. |
| `mode`, `matrixMode`, `target`, `index`, `indices`, `size`, `address` | Выбор матричного стека/палитры, индекс или массив индексов и адрес матрицы для запроса. |
| `x`, `y`, `z`, `angle` | Перенос/масштаб по осям либо ось и угол поворота. В glRotate угол задаётся в градусах. |
| `left`, `right`, `bottom`, `top`, `zNear`, `zFar` | Границы проекционного объёма. |
| `pname`, `params`, `mantissa`, `exponent` | Выбранная матрица/свойство и выходные компоненты; запрос fixed-point матрицы возвращает мантиссы и показатели отдельно. |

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
### Проекция и преобразование координат

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `l`, `r`, `b`, `t` | Границы левой/правой, нижней/верхней плоскостей проекционного объёма. |
| `near_val`, `far_val`, `z_near`, `z_far`, `n`, `f` | Ближняя и дальняя плоскости отсечения. |
| `fov_y`, `aspect` | Вертикальный угол обзора и отношение ширины viewport к высоте. В sgl_perspective угол задаётся в радианах. |
| `angle`, `angle_rad`, `x`, `y`, `z` | Угол и ось поворота либо компоненты переноса/масштаба. angle_rad — радианы; glRotate принимает градусы. |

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
### Положение растровых данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Растровая позиция отдельными компонентами или массивом. RasterPos преобразует координаты текущими матрицами; WindowPos задаёт оконные координаты непосредственно. |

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
### Камера, углы и вписывание области

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `eye_x`, `eye_y`, `eye_z`, `center_x`, `center_y`, `center_z`, `up_x`, `up_y`, `up_z` | Положение камеры, точка взгляда и вектор «вверх» для построения матрицы вида. |
| `deg`, `rad` | Угол для перевода градусов в радианы или обратно. |
| `width`, `height`, `desc` | Размеры исходной области и настройки вписывания в цель рисования. |

- [`image\gpu\sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L62941)
- [`image\gpu\sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L62853)
- [`image\gpu\sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L62804)
- [`image\gpu\slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L63575)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
