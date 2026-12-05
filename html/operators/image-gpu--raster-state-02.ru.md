# Цвет, глубина и raster state — 2

Цвет, глубина и raster state — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `func`, `frontfunc`, `backfunc`, `face` | Функция сравнения depth/stencil и сторона примитива. frontfunc/backfunc задают отдельные проверки двух сторон. |
| `ref`, `mask` | Опорное stencil-значение и маска сравниваемых либо записываемых битов. |
| `sfail`, `dpfail`, `dppass`, `fail`, `zfail`, `zpass` | Действие над stencil при провале stencil-проверки, провале depth-проверки и успешном прохождении обеих. |
| `value`, `stencilClearTag`, `stencilTagBits` | Значение очистки depth/stencil или тег и число его битов для расширения очистки. |

- [`image\gpu\glStencilClearTagEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94374)
- [`image\gpu\glStencilFunc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94420)
- [`image\gpu\glStencilFuncSeparate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94434)
- [`image\gpu\glStencilFuncSeparateATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94449)
- [`image\gpu\glStencilMask`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94464)
- [`image\gpu\glStencilMaskSeparate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94476)
- [`image\gpu\glStencilOp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94489)
- [`image\gpu\glStencilOpSeparate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94503)
- [`image\gpu\glStencilOpSeparateATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94518)
- [`image\gpu\glStencilOpValueAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94533)

<a id="family-raster-state-lighting"></a>
### Освещение и материалы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mode` | Модель освещения/тумана и координата или значение тумана. |

- [`image\gpu\glShadeModel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93973)

<a id="family-raster-state-raster"></a>
### Растеризация и multisampling

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pname`, `index`, `val` | Выбранный параметр raster/sample state, его индекс и значение или выходной массив. |

- [`image\gpu\glSetMultisamplefvAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93959)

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

- [`image\gpu\glSecondaryColor3dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93336)
- [`image\gpu\glSecondaryColor3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93350)
- [`image\gpu\glSecondaryColor3dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93362)
- [`image\gpu\glSecondaryColor3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93374)
- [`image\gpu\glSecondaryColor3fEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93388)
- [`image\gpu\glSecondaryColor3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93402)
- [`image\gpu\glSecondaryColor3fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93414)
- [`image\gpu\glSecondaryColor3hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93426)
- [`image\gpu\glSecondaryColor3hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93440)
- [`image\gpu\glSecondaryColor3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93452)
- [`image\gpu\glSecondaryColor3iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93466)
- [`image\gpu\glSecondaryColor3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93480)
- [`image\gpu\glSecondaryColor3ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93492)
- [`image\gpu\glSecondaryColor3s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93504)
- [`image\gpu\glSecondaryColor3sEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93518)
- [`image\gpu\glSecondaryColor3sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93532)
- [`image\gpu\glSecondaryColor3svEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93544)
- [`image\gpu\glSecondaryColor3ub`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93556)
- [`image\gpu\glSecondaryColor3ubEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93570)
- [`image\gpu\glSecondaryColor3ubv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93584)
- [`image\gpu\glSecondaryColor3ubvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93596)
- [`image\gpu\glSecondaryColor3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93608)
- [`image\gpu\glSecondaryColor3uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93622)
- [`image\gpu\glSecondaryColor3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93636)
- [`image\gpu\glSecondaryColor3uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93648)
- [`image\gpu\glSecondaryColor3us`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93660)
- [`image\gpu\glSecondaryColor3usEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93674)
- [`image\gpu\glSecondaryColor3usv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93688)
- [`image\gpu\glSecondaryColor3usvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93700)
- [`image\gpu\glSecondaryColorFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93712)
- [`image\gpu\glSecondaryColorP3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93726)
- [`image\gpu\glSecondaryColorP3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93739)
- [`image\gpu\sg_color_lerp`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6022)
- [`image\gpu\sg_color_lerp_precise`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6036)
- [`image\gpu\sg_color_multiply`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6050)
- [`image\gpu\sg_make_color`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6696)
- [`image\gpu\sg_make_color_1i`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6711)
- [`image\gpu\sg_make_color_4b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6723)
- [`image\gpu\sgl_c3b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7882)
- [`image\gpu\sgl_c3f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7896)
- [`image\gpu\sgl_c4b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7910)
- [`image\gpu\sgl_c4f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7925)

<a id="family-raster-state-extra-color"></a>
### Цвет и маски записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `rgba` | Упакованный цвет текущей вершины. |
| `res`, `in`, `outX`, `outY`, `outZ`, `outW` | Регистр результата, источник и маски записи его компонентов. |

- [`image\gpu\glWriteMaskEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106912)
- [`image\gpu\sgl_c1i`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7870)

<a id="family-raster-state-precision"></a>
### Плитки, спрайты и субпиксельная точность

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `width`, `height`, `preserveMask` | Прямоугольник плиточного рисования и маска содержимого, сохраняемого при начале/завершении. |
| `pname`, `param`, `params` | Свойство спрайта и его значение/массив. |
| `xbits`, `ybits` | Количество битов субпиксельной точности по каждой оси. |

- [`image\gpu\glSpriteParameterfSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94282)
- [`image\gpu\glSpriteParameterfvSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94295)
- [`image\gpu\glSpriteParameteriSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94308)
- [`image\gpu\glSpriteParameterivSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94321)
- [`image\gpu\glStartTilingQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94345)
- [`image\gpu\glSubpixelPrecisionBiasNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94674)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
