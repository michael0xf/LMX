# Координаты и преобразования

Координаты и преобразования — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L70158) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L78079) — Задать текущее состояние scissor в буфере команд.
- [`image\gpu\SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L78083) — Задать текущее состояние viewport в буфере команд.
- [`image\gpu\glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L79992)
- [`image\gpu\glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L79993)
- [`image\gpu\glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/image.lm2#L79994)
- [`image\gpu\glScissor`](../../docs/core_catalog/bindings/image.lm2#L80512)
- [`image\gpu\glScissorArrayv`](../../docs/core_catalog/bindings/image.lm2#L80513)
- [`image\gpu\glScissorArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L80514)
- [`image\gpu\glScissorArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L80515)
- [`image\gpu\glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L80516)
- [`image\gpu\glScissorExclusiveNV`](../../docs/core_catalog/bindings/image.lm2#L80517)
- [`image\gpu\glScissorIndexed`](../../docs/core_catalog/bindings/image.lm2#L80518)
- [`image\gpu\glScissorIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L80519)
- [`image\gpu\glScissorIndexedOES`](../../docs/core_catalog/bindings/image.lm2#L80520)
- [`image\gpu\glScissorIndexedv`](../../docs/core_catalog/bindings/image.lm2#L80521)
- [`image\gpu\glScissorIndexedvNV`](../../docs/core_catalog/bindings/image.lm2#L80522)
- [`image\gpu\glScissorIndexedvOES`](../../docs/core_catalog/bindings/image.lm2#L80523)
- [`image\gpu\glViewport`](../../docs/core_catalog/bindings/image.lm2#L81399)
- [`image\gpu\glViewportArrayv`](../../docs/core_catalog/bindings/image.lm2#L81400)
- [`image\gpu\glViewportArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L81401)
- [`image\gpu\glViewportArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L81402)
- [`image\gpu\glViewportIndexedf`](../../docs/core_catalog/bindings/image.lm2#L81403)
- [`image\gpu\glViewportIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L81404)
- [`image\gpu\glViewportIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L81405)
- [`image\gpu\glViewportIndexedfv`](../../docs/core_catalog/bindings/image.lm2#L81406)
- [`image\gpu\glViewportIndexedfvNV`](../../docs/core_catalog/bindings/image.lm2#L81407)
- [`image\gpu\glViewportIndexedfvOES`](../../docs/core_catalog/bindings/image.lm2#L81408)
- [`image\gpu\glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/image.lm2#L81409)
- [`image\gpu\scb_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L81558)
- [`image\gpu\scb_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L81559)
- [`image\gpu\sg_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L81650)
- [`image\gpu\sg_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L81651)
- [`image\gpu\sgl_viewport`](../../docs/core_catalog/bindings/image.lm2#L81887)
- [`image\gpu\sgl_viewportf`](../../docs/core_catalog/bindings/image.lm2#L81888)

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

- [`image\gpu\glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/image.lm2#L78708)
- [`image\gpu\glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/image.lm2#L79468)
- [`image\gpu\glLoadIdentity`](../../docs/core_catalog/bindings/image.lm2#L79724)
- [`image\gpu\glLoadMatrixd`](../../docs/core_catalog/bindings/image.lm2#L79726)
- [`image\gpu\glLoadMatrixf`](../../docs/core_catalog/bindings/image.lm2#L79727)
- [`image\gpu\glLoadMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L79728)
- [`image\gpu\glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L79731)
- [`image\gpu\glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L79732)
- [`image\gpu\glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L79733)
- [`image\gpu\glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L79734)
- [`image\gpu\glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L79735)
- [`image\gpu\glMatrixFrustumEXT`](../../docs/core_catalog/bindings/image.lm2#L79786)
- [`image\gpu\glMatrixIndexubvARB`](../../docs/core_catalog/bindings/image.lm2#L79788)
- [`image\gpu\glMatrixIndexuivARB`](../../docs/core_catalog/bindings/image.lm2#L79789)
- [`image\gpu\glMatrixIndexusvARB`](../../docs/core_catalog/bindings/image.lm2#L79790)
- [`image\gpu\glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L79791)
- [`image\gpu\glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L79792)
- [`image\gpu\glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/image.lm2#L79793)
- [`image\gpu\glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L79794)
- [`image\gpu\glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L79795)
- [`image\gpu\glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L79796)
- [`image\gpu\glMatrixLoaddEXT`](../../docs/core_catalog/bindings/image.lm2#L79797)
- [`image\gpu\glMatrixLoadfEXT`](../../docs/core_catalog/bindings/image.lm2#L79798)
- [`image\gpu\glMatrixMode`](../../docs/core_catalog/bindings/image.lm2#L79799)
- [`image\gpu\glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L79800)
- [`image\gpu\glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L79801)
- [`image\gpu\glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L79802)
- [`image\gpu\glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L79803)
- [`image\gpu\glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L79804)
- [`image\gpu\glMatrixMultdEXT`](../../docs/core_catalog/bindings/image.lm2#L79805)
- [`image\gpu\glMatrixMultfEXT`](../../docs/core_catalog/bindings/image.lm2#L79806)
- [`image\gpu\glMatrixOrthoEXT`](../../docs/core_catalog/bindings/image.lm2#L79807)
- [`image\gpu\glMatrixPopEXT`](../../docs/core_catalog/bindings/image.lm2#L79808)
- [`image\gpu\glMatrixPushEXT`](../../docs/core_catalog/bindings/image.lm2#L79809)
- [`image\gpu\glMatrixRotatedEXT`](../../docs/core_catalog/bindings/image.lm2#L79810)
- [`image\gpu\glMatrixRotatefEXT`](../../docs/core_catalog/bindings/image.lm2#L79811)
- [`image\gpu\glMatrixScaledEXT`](../../docs/core_catalog/bindings/image.lm2#L79812)
- [`image\gpu\glMatrixScalefEXT`](../../docs/core_catalog/bindings/image.lm2#L79813)
- [`image\gpu\glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/image.lm2#L79814)
- [`image\gpu\glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/image.lm2#L79815)
- [`image\gpu\glMultMatrixd`](../../docs/core_catalog/bindings/image.lm2#L79827)
- [`image\gpu\glMultMatrixf`](../../docs/core_catalog/bindings/image.lm2#L79828)
- [`image\gpu\glMultMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L79829)
- [`image\gpu\glMultTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L79830)
- [`image\gpu\glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L79831)
- [`image\gpu\glMultTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L79832)
- [`image\gpu\glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L79833)
- [`image\gpu\glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L79834)
- [`image\gpu\glPopMatrix`](../../docs/core_catalog/bindings/image.lm2#L80175)
- [`image\gpu\glPushMatrix`](../../docs/core_catalog/bindings/image.lm2#L80380)
- [`image\gpu\glTrackMatrixNV`](../../docs/core_catalog/bindings/image.lm2#L80867)
- [`image\gpu\sgl_load_identity`](../../docs/core_catalog/bindings/image.lm2#L81831)
- [`image\gpu\sgl_load_matrix`](../../docs/core_catalog/bindings/image.lm2#L81832)
- [`image\gpu\sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L81834)
- [`image\gpu\sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/image.lm2#L81838)
- [`image\gpu\sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/image.lm2#L81839)
- [`image\gpu\sgl_mult_matrix`](../../docs/core_catalog/bindings/image.lm2#L81841)
- [`image\gpu\sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L81842)
- [`image\gpu\sgl_pop_matrix`](../../docs/core_catalog/bindings/image.lm2#L81848)
- [`image\gpu\sgl_push_matrix`](../../docs/core_catalog/bindings/image.lm2#L81850)
- [`image\gpu\glQueryMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L80384)

<a id="family-transforms-projection"></a>
### Проекция и преобразование координат

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `l`, `r`, `b`, `t` | Границы левой/правой, нижней/верхней плоскостей проекционного объёма. |
| `near_val`, `far_val`, `z_near`, `z_far`, `n`, `f` | Ближняя и дальняя плоскости отсечения. |
| `fov_y`, `aspect` | Вертикальный угол обзора и отношение ширины viewport к высоте. В sgl_perspective угол задаётся в радианах. |
| `angle`, `angle_rad`, `x`, `y`, `z` | Угол и ось поворота либо компоненты переноса/масштаба. angle_rad — радианы; glRotate принимает градусы. |

- [`image\gpu\glFrustum`](../../docs/core_catalog/bindings/image.lm2#L79048)
- [`image\gpu\glFrustumfOES`](../../docs/core_catalog/bindings/image.lm2#L79049)
- [`image\gpu\glFrustumxOES`](../../docs/core_catalog/bindings/image.lm2#L79050)
- [`image\gpu\glOrtho`](../../docs/core_catalog/bindings/image.lm2#L80087)
- [`image\gpu\glOrthofOES`](../../docs/core_catalog/bindings/image.lm2#L80088)
- [`image\gpu\glOrthoxOES`](../../docs/core_catalog/bindings/image.lm2#L80089)
- [`image\gpu\glRotated`](../../docs/core_catalog/bindings/image.lm2#L80487)
- [`image\gpu\glRotatef`](../../docs/core_catalog/bindings/image.lm2#L80488)
- [`image\gpu\glRotatexOES`](../../docs/core_catalog/bindings/image.lm2#L80489)
- [`image\gpu\glScaled`](../../docs/core_catalog/bindings/image.lm2#L80509)
- [`image\gpu\glScalef`](../../docs/core_catalog/bindings/image.lm2#L80510)
- [`image\gpu\glScalexOES`](../../docs/core_catalog/bindings/image.lm2#L80511)
- [`image\gpu\glTranslated`](../../docs/core_catalog/bindings/image.lm2#L80876)
- [`image\gpu\glTranslatef`](../../docs/core_catalog/bindings/image.lm2#L80877)
- [`image\gpu\glTranslatexOES`](../../docs/core_catalog/bindings/image.lm2#L80878)
- [`image\gpu\sgl_frustum`](../../docs/core_catalog/bindings/image.lm2#L81827)
- [`image\gpu\sgl_ortho`](../../docs/core_catalog/bindings/image.lm2#L81845)
- [`image\gpu\sgl_rotate`](../../docs/core_catalog/bindings/image.lm2#L81853)
- [`image\gpu\sgl_scale`](../../docs/core_catalog/bindings/image.lm2#L81854)
- [`image\gpu\sgl_translate`](../../docs/core_catalog/bindings/image.lm2#L81862)
- [`image\gpu\sgl_perspective`](../../docs/core_catalog/bindings/image.lm2#L81846)

<a id="family-transforms-raster-position"></a>
### Положение растровых данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Растровая позиция отдельными компонентами или массивом. RasterPos преобразует координаты текущими матрицами; WindowPos задаёт оконные координаты непосредственно. |

- [`image\gpu\glRasterPos2d`](../../docs/core_catalog/bindings/image.lm2#L80388)
- [`image\gpu\glRasterPos2dv`](../../docs/core_catalog/bindings/image.lm2#L80389)
- [`image\gpu\glRasterPos2f`](../../docs/core_catalog/bindings/image.lm2#L80390)
- [`image\gpu\glRasterPos2fv`](../../docs/core_catalog/bindings/image.lm2#L80391)
- [`image\gpu\glRasterPos2i`](../../docs/core_catalog/bindings/image.lm2#L80392)
- [`image\gpu\glRasterPos2iv`](../../docs/core_catalog/bindings/image.lm2#L80393)
- [`image\gpu\glRasterPos2s`](../../docs/core_catalog/bindings/image.lm2#L80394)
- [`image\gpu\glRasterPos2sv`](../../docs/core_catalog/bindings/image.lm2#L80395)
- [`image\gpu\glRasterPos2xOES`](../../docs/core_catalog/bindings/image.lm2#L80396)
- [`image\gpu\glRasterPos2xvOES`](../../docs/core_catalog/bindings/image.lm2#L80397)
- [`image\gpu\glRasterPos3d`](../../docs/core_catalog/bindings/image.lm2#L80398)
- [`image\gpu\glRasterPos3dv`](../../docs/core_catalog/bindings/image.lm2#L80399)
- [`image\gpu\glRasterPos3f`](../../docs/core_catalog/bindings/image.lm2#L80400)
- [`image\gpu\glRasterPos3fv`](../../docs/core_catalog/bindings/image.lm2#L80401)
- [`image\gpu\glRasterPos3i`](../../docs/core_catalog/bindings/image.lm2#L80402)
- [`image\gpu\glRasterPos3iv`](../../docs/core_catalog/bindings/image.lm2#L80403)
- [`image\gpu\glRasterPos3s`](../../docs/core_catalog/bindings/image.lm2#L80404)
- [`image\gpu\glRasterPos3sv`](../../docs/core_catalog/bindings/image.lm2#L80405)
- [`image\gpu\glRasterPos3xOES`](../../docs/core_catalog/bindings/image.lm2#L80406)
- [`image\gpu\glRasterPos3xvOES`](../../docs/core_catalog/bindings/image.lm2#L80407)
- [`image\gpu\glRasterPos4d`](../../docs/core_catalog/bindings/image.lm2#L80408)
- [`image\gpu\glRasterPos4dv`](../../docs/core_catalog/bindings/image.lm2#L80409)
- [`image\gpu\glRasterPos4f`](../../docs/core_catalog/bindings/image.lm2#L80410)
- [`image\gpu\glRasterPos4fv`](../../docs/core_catalog/bindings/image.lm2#L80411)
- [`image\gpu\glRasterPos4i`](../../docs/core_catalog/bindings/image.lm2#L80412)
- [`image\gpu\glRasterPos4iv`](../../docs/core_catalog/bindings/image.lm2#L80413)
- [`image\gpu\glRasterPos4s`](../../docs/core_catalog/bindings/image.lm2#L80414)
- [`image\gpu\glRasterPos4sv`](../../docs/core_catalog/bindings/image.lm2#L80415)
- [`image\gpu\glRasterPos4xOES`](../../docs/core_catalog/bindings/image.lm2#L80416)
- [`image\gpu\glRasterPos4xvOES`](../../docs/core_catalog/bindings/image.lm2#L80417)

<a id="family-transforms-camera"></a>
### Камера, углы и вписывание области

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `eye_x`, `eye_y`, `eye_z`, `center_x`, `center_y`, `center_z`, `up_x`, `up_y`, `up_z` | Положение камеры, точка взгляда и вектор «вверх» для построения матрицы вида. |
| `deg`, `rad` | Угол для перевода градусов в радианы или обратно. |
| `width`, `height`, `desc` | Размеры исходной области и настройки вписывания в цель рисования. |

- [`image\gpu\sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L81818)
- [`image\gpu\sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L81835)
- [`image\gpu\sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L81852)
- [`image\gpu\slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L81891)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
