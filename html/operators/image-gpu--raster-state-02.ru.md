# Цвет, глубина и raster state — 2

Цвет, глубина и raster state — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L62738) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-raster-state"></a>
## Цвет, глубина и raster state

Состояние растеризации определяет, какие фрагменты проходят проверки и как их цвет записывается в результат. Настройки цвета, смешивания, глубины и stencil действуют вместе с выбранной геометрией и целью рисования.

<a id="family-raster-state-depth"></a>
### Глубина и stencil

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `func`, `frontfunc`, `backfunc`, `face` | Функция сравнения depth/stencil и сторона примитива. frontfunc/backfunc задают отдельные проверки двух сторон. |
| `ref`, `mask` | Опорное stencil-значение и маска сравниваемых либо записываемых битов. |
| `sfail`, `dpfail`, `dppass`, `fail`, `zfail`, `zpass` | Действие над stencil при провале stencil-проверки, провале depth-проверки и успешном прохождении обеих. |
| `value`, `stencilClearTag`, `stencilTagBits` | Значение очистки depth/stencil или тег и число его битов для расширения очистки. |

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
### Освещение и материалы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mode` | Модель освещения/тумана и координата или значение тумана. |

- [`image\gpu\glShadeModel`](../../docs/core_catalog/bindings/image.lm2#L30519)

<a id="family-raster-state-raster"></a>
### Растеризация и multisampling

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pname`, `index`, `val` | Выбранный параметр raster/sample state, его индекс и значение или выходной массив. |

- [`image\gpu\glSetMultisamplefvAMD`](../../docs/core_catalog/bindings/image.lm2#L20754)

<a id="family-raster-state-color"></a>
### Цвета и маски записи

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `rgba`, `color`, `v` | Цвет отдельными компонентами, вектором или упакованным значением. В ColorMask компоненты являются разрешениями записи соответствующих каналов. |
| `type` | Цветовая таблица/её свойство и формат передаваемых компонентов. |
| `size`, `stride` | Массив цветов, число/размер записей, шаг в байтах, ёмкость результата и область копирования. |
| `color_a`, `color_b`, `amount`, `scale` | Два исходных цвета, доля интерполяции либо масштаб компонентов цвета. |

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
### Цвет и маски записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `rgba` | Упакованный цвет текущей вершины. |
| `res`, `in`, `outX`, `outY`, `outZ`, `outW` | Регистр результата, источник и маски записи его компонентов. |

- [`image\gpu\glWriteMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L31335)
- [`image\gpu\sgl_c1i`](../../docs/core_catalog/bindings/image.lm2#L65778)

<a id="family-raster-state-precision"></a>
### Плитки, спрайты и субпиксельная точность

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `width`, `height`, `preserveMask` | Прямоугольник плиточного рисования и маска содержимого, сохраняемого при начале/завершении. |
| `pname`, `param`, `params` | Свойство спрайта и его значение/массив. |
| `xbits`, `ybits` | Количество битов субпиксельной точности по каждой оси. |

- [`image\gpu\glSpriteParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L13900)
- [`image\gpu\glSpriteParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16195)
- [`image\gpu\glSpriteParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L8890)
- [`image\gpu\glSpriteParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L16200)
- [`image\gpu\glStartTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L32560)
- [`image\gpu\glSubpixelPrecisionBiasNV`](../../docs/core_catalog/bindings/image.lm2#L32571)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
