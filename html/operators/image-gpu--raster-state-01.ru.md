# Цвет, глубина и raster state — 1

Цвет, глубина и raster state — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-raster-state"></a>
## Цвет, глубина и raster state

Состояние растеризации определяет, какие фрагменты проходят проверки и как их цвет записывается в результат. Настройки цвета, смешивания, глубины и stencil действуют вместе с выбранной геометрией и целью рисования.

<a id="family-raster-state-depth"></a>
### Глубина и stencil

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `func`, `face` | Функция сравнения depth/stencil и сторона примитива. frontfunc/backfunc задают отдельные проверки двух сторон. |
| `reference` | Опорное stencil-значение и маска сравниваемых либо записываемых битов. |
| `near_val`, `far_val`, `zNear`, `zFar`, `zmin`, `zmax`, `n`, `f`, `v` | Ближняя/дальняя границы отображаемого диапазона глубины или массив таких диапазонов. |
| `first`, `count`, `index` | Первый viewport, число диапазонов и индекс отдельного viewport. |
| `d`, `depth`, `s` | Значение очистки depth/stencil или тег и число его битов для расширения очистки. |
| `flag`, `render_pass` | Разрешение записи depth либо проход SDL, для которого задаётся stencil-reference. |

- [`image\gpu\SetGPUStencilReference`](../../docs/core_catalog/bindings/image.lm2#L78080) — Задать текущее опорное значение stencil в буфере команд.
- [`image\gpu\glActiveStencilFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L78287)
- [`image\gpu\glClearDepth`](../../docs/core_catalog/bindings/image.lm2#L78468)
- [`image\gpu\glClearDepthdNV`](../../docs/core_catalog/bindings/image.lm2#L78469)
- [`image\gpu\glClearDepthf`](../../docs/core_catalog/bindings/image.lm2#L78470)
- [`image\gpu\glClearDepthfOES`](../../docs/core_catalog/bindings/image.lm2#L78471)
- [`image\gpu\glClearDepthxOES`](../../docs/core_catalog/bindings/image.lm2#L78472)
- [`image\gpu\glClearStencil`](../../docs/core_catalog/bindings/image.lm2#L78483)
- [`image\gpu\glDepthBoundsEXT`](../../docs/core_catalog/bindings/image.lm2#L78767)
- [`image\gpu\glDepthBoundsdNV`](../../docs/core_catalog/bindings/image.lm2#L78768)
- [`image\gpu\glDepthFunc`](../../docs/core_catalog/bindings/image.lm2#L78769)
- [`image\gpu\glDepthMask`](../../docs/core_catalog/bindings/image.lm2#L78770)
- [`image\gpu\glDepthRange`](../../docs/core_catalog/bindings/image.lm2#L78771)
- [`image\gpu\glDepthRangeArraydvNV`](../../docs/core_catalog/bindings/image.lm2#L78772)
- [`image\gpu\glDepthRangeArrayfvNV`](../../docs/core_catalog/bindings/image.lm2#L78773)
- [`image\gpu\glDepthRangeArrayfvOES`](../../docs/core_catalog/bindings/image.lm2#L78774)
- [`image\gpu\glDepthRangeArrayv`](../../docs/core_catalog/bindings/image.lm2#L78775)
- [`image\gpu\glDepthRangeIndexed`](../../docs/core_catalog/bindings/image.lm2#L78776)
- [`image\gpu\glDepthRangeIndexeddNV`](../../docs/core_catalog/bindings/image.lm2#L78777)
- [`image\gpu\glDepthRangeIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L78778)
- [`image\gpu\glDepthRangeIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L78779)
- [`image\gpu\glDepthRangedNV`](../../docs/core_catalog/bindings/image.lm2#L78780)
- [`image\gpu\glDepthRangef`](../../docs/core_catalog/bindings/image.lm2#L78781)
- [`image\gpu\glDepthRangefOES`](../../docs/core_catalog/bindings/image.lm2#L78782)
- [`image\gpu\glDepthRangexOES`](../../docs/core_catalog/bindings/image.lm2#L78783)
- [`image\gpu\glResolveDepthValuesNV`](../../docs/core_catalog/bindings/image.lm2#L80483)

<a id="family-raster-state-blend"></a>
### Смешивание и alpha

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `func`, `ref` | Функция alpha-test и опорное значение alpha. |
| `mode`, `factor` | Режим смешивания/сочетания alpha и коэффициент выбранной операции. |

- [`image\gpu\glAlphaFunc`](../../docs/core_catalog/bindings/image.lm2#L78294)
- [`image\gpu\glAlphaFuncQCOM`](../../docs/core_catalog/bindings/image.lm2#L78295)
- [`image\gpu\glAlphaFuncxOES`](../../docs/core_catalog/bindings/image.lm2#L78296)
- [`image\gpu\glAlphaToCoverageDitherControlNV`](../../docs/core_catalog/bindings/image.lm2#L78297)
- [`image\gpu\glGlobalAlphaFactorbSUN`](../../docs/core_catalog/bindings/image.lm2#L79585)
- [`image\gpu\glGlobalAlphaFactordSUN`](../../docs/core_catalog/bindings/image.lm2#L79586)
- [`image\gpu\glGlobalAlphaFactorfSUN`](../../docs/core_catalog/bindings/image.lm2#L79587)
- [`image\gpu\glGlobalAlphaFactoriSUN`](../../docs/core_catalog/bindings/image.lm2#L79588)
- [`image\gpu\glGlobalAlphaFactorsSUN`](../../docs/core_catalog/bindings/image.lm2#L79589)
- [`image\gpu\glGlobalAlphaFactorubSUN`](../../docs/core_catalog/bindings/image.lm2#L79590)
- [`image\gpu\glGlobalAlphaFactoruiSUN`](../../docs/core_catalog/bindings/image.lm2#L79591)
- [`image\gpu\glGlobalAlphaFactorusSUN`](../../docs/core_catalog/bindings/image.lm2#L79592)

<a id="family-raster-state-lighting"></a>
### Освещение и материалы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `light`, `face`, `pname`, `param`, `params` | Номер источника света или сторона материала, свойство и его значение/массив компонентов. |
| `mode`, `coord`, `fog`, `value` | Модель освещения/тумана и координата или значение тумана. |
| `points`, `type`, `stride`, `n` | Массив координат тумана, тип компонентов и шаг в байтах; n задаёт число элементов таблицы функции тумана. |
| `device`, `allowed_frames_in_flight` | Устройство SDL и разрешённое число незавершённых кадров, ограничивающее задержку показа. |

- [`image\gpu\SetGPUAllowedFramesInFlight`](../../docs/core_catalog/bindings/image.lm2#L78074) — Задать максимальное число одновременно обрабатываемых кадров.
- [`image\gpu\glBindLightParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L78352)
- [`image\gpu\glBindMaterialParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L78353)
- [`image\gpu\glColorMaterial`](../../docs/core_catalog/bindings/image.lm2#L78557)
- [`image\gpu\glFogCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L78971)
- [`image\gpu\glFogCoordd`](../../docs/core_catalog/bindings/image.lm2#L78975)
- [`image\gpu\glFogCoorddEXT`](../../docs/core_catalog/bindings/image.lm2#L78976)
- [`image\gpu\glFogCoorddv`](../../docs/core_catalog/bindings/image.lm2#L78977)
- [`image\gpu\glFogCoorddvEXT`](../../docs/core_catalog/bindings/image.lm2#L78978)
- [`image\gpu\glFogCoordf`](../../docs/core_catalog/bindings/image.lm2#L78979)
- [`image\gpu\glFogCoordfEXT`](../../docs/core_catalog/bindings/image.lm2#L78980)
- [`image\gpu\glFogCoordfv`](../../docs/core_catalog/bindings/image.lm2#L78981)
- [`image\gpu\glFogCoordfvEXT`](../../docs/core_catalog/bindings/image.lm2#L78982)
- [`image\gpu\glFogCoordhNV`](../../docs/core_catalog/bindings/image.lm2#L78983)
- [`image\gpu\glFogCoordhvNV`](../../docs/core_catalog/bindings/image.lm2#L78984)
- [`image\gpu\glFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L78985)
- [`image\gpu\glFogf`](../../docs/core_catalog/bindings/image.lm2#L78986)
- [`image\gpu\glFogfv`](../../docs/core_catalog/bindings/image.lm2#L78987)
- [`image\gpu\glFogi`](../../docs/core_catalog/bindings/image.lm2#L78988)
- [`image\gpu\glFogiv`](../../docs/core_catalog/bindings/image.lm2#L78989)
- [`image\gpu\glFogxOES`](../../docs/core_catalog/bindings/image.lm2#L78990)
- [`image\gpu\glFogxvOES`](../../docs/core_catalog/bindings/image.lm2#L78991)
- [`image\gpu\glFragmentColorMaterialSGIX`](../../docs/core_catalog/bindings/image.lm2#L78992)
- [`image\gpu\glFragmentLightModelfSGIX`](../../docs/core_catalog/bindings/image.lm2#L78994)
- [`image\gpu\glFragmentLightModelfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L78995)
- [`image\gpu\glFragmentLightModeliSGIX`](../../docs/core_catalog/bindings/image.lm2#L78996)
- [`image\gpu\glFragmentLightModelivSGIX`](../../docs/core_catalog/bindings/image.lm2#L78997)
- [`image\gpu\glFragmentLightfSGIX`](../../docs/core_catalog/bindings/image.lm2#L78998)
- [`image\gpu\glFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L78999)
- [`image\gpu\glFragmentLightiSGIX`](../../docs/core_catalog/bindings/image.lm2#L79000)
- [`image\gpu\glFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L79001)
- [`image\gpu\glFragmentMaterialfSGIX`](../../docs/core_catalog/bindings/image.lm2#L79002)
- [`image\gpu\glFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L79003)
- [`image\gpu\glFragmentMaterialiSGIX`](../../docs/core_catalog/bindings/image.lm2#L79004)
- [`image\gpu\glFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L79005)
- [`image\gpu\glGetFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L79176)
- [`image\gpu\glGetFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L79181)
- [`image\gpu\glGetFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L79182)
- [`image\gpu\glGetFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L79183)
- [`image\gpu\glGetFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L79184)
- [`image\gpu\glGetLightfv`](../../docs/core_catalog/bindings/image.lm2#L79227)
- [`image\gpu\glGetLightiv`](../../docs/core_catalog/bindings/image.lm2#L79228)
- [`image\gpu\glGetLightxOES`](../../docs/core_catalog/bindings/image.lm2#L79229)
- [`image\gpu\glGetMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L79244)
- [`image\gpu\glGetMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L79245)
- [`image\gpu\glGetMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L79246)
- [`image\gpu\glLightEnviSGIX`](../../docs/core_catalog/bindings/image.lm2#L79700)
- [`image\gpu\glLightModelf`](../../docs/core_catalog/bindings/image.lm2#L79701)
- [`image\gpu\glLightModelfv`](../../docs/core_catalog/bindings/image.lm2#L79702)
- [`image\gpu\glLightModeli`](../../docs/core_catalog/bindings/image.lm2#L79703)
- [`image\gpu\glLightModeliv`](../../docs/core_catalog/bindings/image.lm2#L79704)
- [`image\gpu\glLightModelxOES`](../../docs/core_catalog/bindings/image.lm2#L79705)
- [`image\gpu\glLightModelxvOES`](../../docs/core_catalog/bindings/image.lm2#L79706)
- [`image\gpu\glLightf`](../../docs/core_catalog/bindings/image.lm2#L79707)
- [`image\gpu\glLightfv`](../../docs/core_catalog/bindings/image.lm2#L79708)
- [`image\gpu\glLighti`](../../docs/core_catalog/bindings/image.lm2#L79709)
- [`image\gpu\glLightiv`](../../docs/core_catalog/bindings/image.lm2#L79710)
- [`image\gpu\glLightxOES`](../../docs/core_catalog/bindings/image.lm2#L79711)
- [`image\gpu\glLightxvOES`](../../docs/core_catalog/bindings/image.lm2#L79712)
- [`image\gpu\glMaterialf`](../../docs/core_catalog/bindings/image.lm2#L79780)
- [`image\gpu\glMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L79781)
- [`image\gpu\glMateriali`](../../docs/core_catalog/bindings/image.lm2#L79782)
- [`image\gpu\glMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L79783)
- [`image\gpu\glMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L79784)
- [`image\gpu\glMaterialxvOES`](../../docs/core_catalog/bindings/image.lm2#L79785)

<a id="family-raster-state-raster"></a>
### Растеризация и multisampling

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `factor`, `units`, `clamp`, `bias` | В PolygonOffset — масштаб смещения глубины, постоянная часть и ограничение. В LineStipple factor задаёт число повторений каждого бита 16-битного шаблона линии. |
| `face`, `mode`, `width` | Сторона/режим отображения полигонов либо ширина линии. |
| `mask`, `maskNumber`, `invert`, `value`, `samples`, `fixedsamplelocations` | Маска отсчётов и её номер, инверсия/доля покрытия, число отсчётов и фиксированность их расположения. |
| `pname`, `param`, `params`, `target`, `index`, `val`, `v` | Выбранный параметр raster/sample state, его индекс и значение или выходной массив. |
| `plane`, `equation`, `color`, `depth`, `origin`, `interp`, `pattern` | Плоскость и её уравнение, режим цветовой/depth-интерполяции, начало координат или растровый шаблон. |
| `bufSize`, `internalformat`, `count`, `n`, `components`, `dst`, `swizzle`, `operation` | Ёмкость/формат массива, число компонентов и настройки перестановки/операции для выбранного расширения. |

- [`image\gpu\glClipControl`](../../docs/core_catalog/bindings/image.lm2#L78495)
- [`image\gpu\glClipControlEXT`](../../docs/core_catalog/bindings/image.lm2#L78496)
- [`image\gpu\glClipPlane`](../../docs/core_catalog/bindings/image.lm2#L78497)
- [`image\gpu\glClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L78498)
- [`image\gpu\glClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L78499)
- [`image\gpu\glCoverageMaskNV`](../../docs/core_catalog/bindings/image.lm2#L78678)
- [`image\gpu\glCoverageModulationNV`](../../docs/core_catalog/bindings/image.lm2#L78679)
- [`image\gpu\glCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L78680)
- [`image\gpu\glCoverageOperationNV`](../../docs/core_catalog/bindings/image.lm2#L78681)
- [`image\gpu\glCullFace`](../../docs/core_catalog/bindings/image.lm2#L78705)
- [`image\gpu\glCullParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L78706)
- [`image\gpu\glCullParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L78707)
- [`image\gpu\glFragmentCoverageColorNV`](../../docs/core_catalog/bindings/image.lm2#L78993)
- [`image\gpu\glFrontFace`](../../docs/core_catalog/bindings/image.lm2#L79047)
- [`image\gpu\glGetClipPlane`](../../docs/core_catalog/bindings/image.lm2#L79121)
- [`image\gpu\glGetClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L79122)
- [`image\gpu\glGetClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L79123)
- [`image\gpu\glGetCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L79152)
- [`image\gpu\glGetInternalformatSampleivNV`](../../docs/core_catalog/bindings/image.lm2#L79221)
- [`image\gpu\glGetMultisamplefv`](../../docs/core_catalog/bindings/image.lm2#L79267)
- [`image\gpu\glGetMultisamplefvNV`](../../docs/core_catalog/bindings/image.lm2#L79268)
- [`image\gpu\glGetPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L79341)
- [`image\gpu\glGetnPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L79564)
- [`image\gpu\glGetnPolygonStippleARB`](../../docs/core_catalog/bindings/image.lm2#L79565)
- [`image\gpu\glMinSampleShading`](../../docs/core_catalog/bindings/image.lm2#L79822)
- [`image\gpu\glMinSampleShadingARB`](../../docs/core_catalog/bindings/image.lm2#L79823)
- [`image\gpu\glMinSampleShadingOES`](../../docs/core_catalog/bindings/image.lm2#L79824)
- [`image\gpu\glPolygonMode`](../../docs/core_catalog/bindings/image.lm2#L80162)
- [`image\gpu\glPolygonModeNV`](../../docs/core_catalog/bindings/image.lm2#L80163)
- [`image\gpu\glPolygonOffset`](../../docs/core_catalog/bindings/image.lm2#L80164)
- [`image\gpu\glPolygonOffsetClamp`](../../docs/core_catalog/bindings/image.lm2#L80165)
- [`image\gpu\glPolygonOffsetClampEXT`](../../docs/core_catalog/bindings/image.lm2#L80166)
- [`image\gpu\glPolygonOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L80167)
- [`image\gpu\glPolygonOffsetxOES`](../../docs/core_catalog/bindings/image.lm2#L80168)
- [`image\gpu\glPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L80169)
- [`image\gpu\glSampleCoverage`](../../docs/core_catalog/bindings/image.lm2#L80490)
- [`image\gpu\glSampleCoverageARB`](../../docs/core_catalog/bindings/image.lm2#L80491)
- [`image\gpu\glSampleMapATI`](../../docs/core_catalog/bindings/image.lm2#L80492)
- [`image\gpu\glSampleMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L80493)
- [`image\gpu\glSampleMaskIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L80494)
- [`image\gpu\glSampleMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L80495)
- [`image\gpu\glSampleMaski`](../../docs/core_catalog/bindings/image.lm2#L80496)
- [`image\gpu\glSamplePatternEXT`](../../docs/core_catalog/bindings/image.lm2#L80497)
- [`image\gpu\glSamplePatternSGIS`](../../docs/core_catalog/bindings/image.lm2#L80498)
- [`image\gpu\glConservativeRasterParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L78616)
- [`image\gpu\glConservativeRasterParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L78617)
- [`image\gpu\glLineStipple`](../../docs/core_catalog/bindings/image.lm2#L79713)
- [`image\gpu\glLineWidth`](../../docs/core_catalog/bindings/image.lm2#L79714)
- [`image\gpu\glLineWidthxOES`](../../docs/core_catalog/bindings/image.lm2#L79715)
- [`image\gpu\glPointParameterf`](../../docs/core_catalog/bindings/image.lm2#L80145)
- [`image\gpu\glPointParameterfARB`](../../docs/core_catalog/bindings/image.lm2#L80146)
- [`image\gpu\glPointParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L80147)
- [`image\gpu\glPointParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L80148)
- [`image\gpu\glPointParameterfv`](../../docs/core_catalog/bindings/image.lm2#L80149)
- [`image\gpu\glPointParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L80150)
- [`image\gpu\glPointParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L80151)
- [`image\gpu\glPointParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L80152)
- [`image\gpu\glPointParameteri`](../../docs/core_catalog/bindings/image.lm2#L80153)
- [`image\gpu\glPointParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L80154)
- [`image\gpu\glPointParameteriv`](../../docs/core_catalog/bindings/image.lm2#L80155)
- [`image\gpu\glPointParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L80156)
- [`image\gpu\glPointParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L80157)
- [`image\gpu\glRasterSamplesEXT`](../../docs/core_catalog/bindings/image.lm2#L80418)

<a id="family-raster-state-color"></a>
### Цвета и маски записи

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `alpha`, `color`, `v` | Цвет отдельными компонентами, вектором или упакованным значением. В ColorMask компоненты являются разрешениями записи соответствующих каналов. |
| `index`, `clamp` | Номер цветового буфера или режим ограничения диапазона цвета. |
| `target`, `table`, `pname`, `params`, `format`, `internalformat`, `internalFormat`, `type` | Цветовая таблица/её свойство и формат передаваемых компонентов. |
| `data`, `count`, `size`, `stride`, `bufSize`, `start`, `width`, `x`, `y` | Массив цветов, число/размер записей, шаг в байтах, ёмкость результата и область копирования. |
| `components`, `op`, `value` | Набор компонентов и операция накопления цвета с коэффициентом value. |

- [`image\gpu\glAccum`](../../docs/core_catalog/bindings/image.lm2#L78281)
- [`image\gpu\glAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L78282)
- [`image\gpu\glClampColor`](../../docs/core_catalog/bindings/image.lm2#L78453)
- [`image\gpu\glClampColorARB`](../../docs/core_catalog/bindings/image.lm2#L78454)
- [`image\gpu\glClearAccum`](../../docs/core_catalog/bindings/image.lm2#L78456)
- [`image\gpu\glClearAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L78457)
- [`image\gpu\glClearColor`](../../docs/core_catalog/bindings/image.lm2#L78464)
- [`image\gpu\glClearColorIiEXT`](../../docs/core_catalog/bindings/image.lm2#L78465)
- [`image\gpu\glClearColorIuiEXT`](../../docs/core_catalog/bindings/image.lm2#L78466)
- [`image\gpu\glClearColorxOES`](../../docs/core_catalog/bindings/image.lm2#L78467)
- [`image\gpu\glColor3b`](../../docs/core_catalog/bindings/image.lm2#L78500)
- [`image\gpu\glColor3bv`](../../docs/core_catalog/bindings/image.lm2#L78501)
- [`image\gpu\glColor3d`](../../docs/core_catalog/bindings/image.lm2#L78502)
- [`image\gpu\glColor3dv`](../../docs/core_catalog/bindings/image.lm2#L78503)
- [`image\gpu\glColor3f`](../../docs/core_catalog/bindings/image.lm2#L78504)
- [`image\gpu\glColor3fv`](../../docs/core_catalog/bindings/image.lm2#L78507)
- [`image\gpu\glColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L78508)
- [`image\gpu\glColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L78509)
- [`image\gpu\glColor3i`](../../docs/core_catalog/bindings/image.lm2#L78510)
- [`image\gpu\glColor3iv`](../../docs/core_catalog/bindings/image.lm2#L78511)
- [`image\gpu\glColor3s`](../../docs/core_catalog/bindings/image.lm2#L78512)
- [`image\gpu\glColor3sv`](../../docs/core_catalog/bindings/image.lm2#L78513)
- [`image\gpu\glColor3ub`](../../docs/core_catalog/bindings/image.lm2#L78514)
- [`image\gpu\glColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L78515)
- [`image\gpu\glColor3ui`](../../docs/core_catalog/bindings/image.lm2#L78516)
- [`image\gpu\glColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L78517)
- [`image\gpu\glColor3us`](../../docs/core_catalog/bindings/image.lm2#L78518)
- [`image\gpu\glColor3usv`](../../docs/core_catalog/bindings/image.lm2#L78519)
- [`image\gpu\glColor3xOES`](../../docs/core_catalog/bindings/image.lm2#L78520)
- [`image\gpu\glColor3xvOES`](../../docs/core_catalog/bindings/image.lm2#L78521)
- [`image\gpu\glColor4b`](../../docs/core_catalog/bindings/image.lm2#L78522)
- [`image\gpu\glColor4bv`](../../docs/core_catalog/bindings/image.lm2#L78523)
- [`image\gpu\glColor4d`](../../docs/core_catalog/bindings/image.lm2#L78524)
- [`image\gpu\glColor4dv`](../../docs/core_catalog/bindings/image.lm2#L78525)
- [`image\gpu\glColor4f`](../../docs/core_catalog/bindings/image.lm2#L78526)
- [`image\gpu\glColor4fv`](../../docs/core_catalog/bindings/image.lm2#L78529)
- [`image\gpu\glColor4hNV`](../../docs/core_catalog/bindings/image.lm2#L78530)
- [`image\gpu\glColor4hvNV`](../../docs/core_catalog/bindings/image.lm2#L78531)
- [`image\gpu\glColor4i`](../../docs/core_catalog/bindings/image.lm2#L78532)
- [`image\gpu\glColor4iv`](../../docs/core_catalog/bindings/image.lm2#L78533)
- [`image\gpu\glColor4s`](../../docs/core_catalog/bindings/image.lm2#L78534)
- [`image\gpu\glColor4sv`](../../docs/core_catalog/bindings/image.lm2#L78535)
- [`image\gpu\glColor4ub`](../../docs/core_catalog/bindings/image.lm2#L78536)
- [`image\gpu\glColor4ubv`](../../docs/core_catalog/bindings/image.lm2#L78541)
- [`image\gpu\glColor4ui`](../../docs/core_catalog/bindings/image.lm2#L78542)
- [`image\gpu\glColor4uiv`](../../docs/core_catalog/bindings/image.lm2#L78543)
- [`image\gpu\glColor4us`](../../docs/core_catalog/bindings/image.lm2#L78544)
- [`image\gpu\glColor4usv`](../../docs/core_catalog/bindings/image.lm2#L78545)
- [`image\gpu\glColor4xOES`](../../docs/core_catalog/bindings/image.lm2#L78546)
- [`image\gpu\glColor4xvOES`](../../docs/core_catalog/bindings/image.lm2#L78547)
- [`image\gpu\glColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L78548)
- [`image\gpu\glColorMask`](../../docs/core_catalog/bindings/image.lm2#L78552)
- [`image\gpu\glColorMaskIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L78553)
- [`image\gpu\glColorMaski`](../../docs/core_catalog/bindings/image.lm2#L78554)
- [`image\gpu\glColorMaskiEXT`](../../docs/core_catalog/bindings/image.lm2#L78555)
- [`image\gpu\glColorMaskiOES`](../../docs/core_catalog/bindings/image.lm2#L78556)
- [`image\gpu\glColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L78558)
- [`image\gpu\glColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L78559)
- [`image\gpu\glColorP4ui`](../../docs/core_catalog/bindings/image.lm2#L78560)
- [`image\gpu\glColorP4uiv`](../../docs/core_catalog/bindings/image.lm2#L78561)
- [`image\gpu\glColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L78566)
- [`image\gpu\glColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L78567)
- [`image\gpu\glColorTable`](../../docs/core_catalog/bindings/image.lm2#L78568)
- [`image\gpu\glColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L78569)
- [`image\gpu\glColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L78570)
- [`image\gpu\glColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L78571)
- [`image\gpu\glColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L78572)
- [`image\gpu\glColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L78573)
- [`image\gpu\glColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L78574)
- [`image\gpu\glCopyColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L78634)
- [`image\gpu\glCopyColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L78635)
- [`image\gpu\glCopyColorTable`](../../docs/core_catalog/bindings/image.lm2#L78636)
- [`image\gpu\glCopyColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L78637)
- [`image\gpu\glGetColorTable`](../../docs/core_catalog/bindings/image.lm2#L79124)
- [`image\gpu\glGetColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L79125)
- [`image\gpu\glGetColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79126)
- [`image\gpu\glGetColorTableParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79127)
- [`image\gpu\glGetColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L79128)
- [`image\gpu\glGetColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79129)
- [`image\gpu\glGetColorTableParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79130)
- [`image\gpu\glGetColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L79131)
- [`image\gpu\glGetColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L79132)
- [`image\gpu\glGetnColorTable`](../../docs/core_catalog/bindings/image.lm2#L79542)
- [`image\gpu\glGetnColorTableARB`](../../docs/core_catalog/bindings/image.lm2#L79543)
- [`image\gpu\glSecondaryColor3b`](../../docs/core_catalog/bindings/image.lm2#L80524)
- [`image\gpu\glSecondaryColor3bEXT`](../../docs/core_catalog/bindings/image.lm2#L80525)
- [`image\gpu\glSecondaryColor3bv`](../../docs/core_catalog/bindings/image.lm2#L80526)
- [`image\gpu\glSecondaryColor3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L80527)
- [`image\gpu\glSecondaryColor3d`](../../docs/core_catalog/bindings/image.lm2#L80528)

<a id="family-raster-state-enable"></a>
### Включение и проверка режимов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cap`, `target`, `array` | Выбираемый режим GPU или вид клиентского массива. |
| `index` | Индекс буфера/слота для режима с отдельным состоянием по индексам. |

- [`image\gpu\glDisable`](../../docs/core_catalog/bindings/image.lm2#L78787)
- [`image\gpu\glDisableClientState`](../../docs/core_catalog/bindings/image.lm2#L78788)
- [`image\gpu\glDisableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L78789)
- [`image\gpu\glDisableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L78790)
- [`image\gpu\glDisableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L78792)
- [`image\gpu\glDisablei`](../../docs/core_catalog/bindings/image.lm2#L78800)
- [`image\gpu\glDisableiEXT`](../../docs/core_catalog/bindings/image.lm2#L78801)
- [`image\gpu\glDisableiNV`](../../docs/core_catalog/bindings/image.lm2#L78802)
- [`image\gpu\glDisableiOES`](../../docs/core_catalog/bindings/image.lm2#L78803)
- [`image\gpu\glEnable`](../../docs/core_catalog/bindings/image.lm2#L78880)
- [`image\gpu\glEnableClientState`](../../docs/core_catalog/bindings/image.lm2#L78881)
- [`image\gpu\glEnableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L78882)
- [`image\gpu\glEnableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L78883)
- [`image\gpu\glEnableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L78885)
- [`image\gpu\glEnablei`](../../docs/core_catalog/bindings/image.lm2#L78893)
- [`image\gpu\glEnableiEXT`](../../docs/core_catalog/bindings/image.lm2#L78894)
- [`image\gpu\glEnableiNV`](../../docs/core_catalog/bindings/image.lm2#L78895)
- [`image\gpu\glEnableiOES`](../../docs/core_catalog/bindings/image.lm2#L78896)
- [`image\gpu\glIsEnabled`](../../docs/core_catalog/bindings/image.lm2#L79647)
- [`image\gpu\glIsEnabledIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L79648)
- [`image\gpu\glIsEnabledi`](../../docs/core_catalog/bindings/image.lm2#L79649)
- [`image\gpu\glIsEnablediEXT`](../../docs/core_catalog/bindings/image.lm2#L79650)
- [`image\gpu\glIsEnablediNV`](../../docs/core_catalog/bindings/image.lm2#L79651)
- [`image\gpu\glIsEnablediOES`](../../docs/core_catalog/bindings/image.lm2#L79652)

<a id="family-raster-state-logic"></a>
### Логические операции и рекомендации

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `opcode` | Логическая операция, объединяющая исходный цвет и содержимое цели. |
| `target`, `mode` | Категория рекомендации драйверу и предпочитаемый режим качества/скорости. |

- [`image\gpu\glHint`](../../docs/core_catalog/bindings/image.lm2#L79593)
- [`image\gpu\glHintPGI`](../../docs/core_catalog/bindings/image.lm2#L79594)
- [`image\gpu\glLogicOp`](../../docs/core_catalog/bindings/image.lm2#L79737)

<a id="family-raster-state-extra-color"></a>
### Цвет и маски записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c` | Значение очистки индексного цветового буфера. |

- [`image\gpu\glClearIndex`](../../docs/core_catalog/bindings/image.lm2#L78473)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
