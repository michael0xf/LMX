# Цвет, глубина и raster state — 1

Цвет, глубина и raster state — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\SetGPUStencilReference`](../../docs/core_catalog/bindings/image.lm2#L7530) — Задать текущее опорное значение stencil в буфере команд.
- [`image\gpu\glActiveStencilFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L29651)
- [`image\gpu\glClearDepth`](../../docs/core_catalog/bindings/image.lm2#L2890)
- [`image\gpu\glClearDepthdNV`](../../docs/core_catalog/bindings/image.lm2#L2895)
- [`image\gpu\glClearDepthf`](../../docs/core_catalog/bindings/image.lm2#L25029)
- [`image\gpu\glClearDepthfOES`](../../docs/core_catalog/bindings/image.lm2#L25039)
- [`image\gpu\glClearDepthxOES`](../../docs/core_catalog/bindings/image.lm2#L25044)
- [`image\gpu\glClearStencil`](../../docs/core_catalog/bindings/image.lm2#L3475)
- [`image\gpu\glDepthBoundsEXT`](../../docs/core_catalog/bindings/image.lm2#L3193)
- [`image\gpu\glDepthBoundsdNV`](../../docs/core_catalog/bindings/image.lm2#L3198)
- [`image\gpu\glDepthFunc`](../../docs/core_catalog/bindings/image.lm2#L29913)
- [`image\gpu\glDepthMask`](../../docs/core_catalog/bindings/image.lm2#L29088)
- [`image\gpu\glDepthRange`](../../docs/core_catalog/bindings/image.lm2#L2936)
- [`image\gpu\glDepthRangeArraydvNV`](../../docs/core_catalog/bindings/image.lm2#L11309)
- [`image\gpu\glDepthRangeArrayfvNV`](../../docs/core_catalog/bindings/image.lm2#L11314)
- [`image\gpu\glDepthRangeArrayfvOES`](../../docs/core_catalog/bindings/image.lm2#L11319)
- [`image\gpu\glDepthRangeArrayv`](../../docs/core_catalog/bindings/image.lm2#L11324)
- [`image\gpu\glDepthRangeIndexed`](../../docs/core_catalog/bindings/image.lm2#L8421)
- [`image\gpu\glDepthRangeIndexeddNV`](../../docs/core_catalog/bindings/image.lm2#L8426)
- [`image\gpu\glDepthRangeIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L14705)
- [`image\gpu\glDepthRangeIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L14710)
- [`image\gpu\glDepthRangedNV`](../../docs/core_catalog/bindings/image.lm2#L3182)
- [`image\gpu\glDepthRangef`](../../docs/core_catalog/bindings/image.lm2#L25748)
- [`image\gpu\glDepthRangefOES`](../../docs/core_catalog/bindings/image.lm2#L25753)
- [`image\gpu\glDepthRangexOES`](../../docs/core_catalog/bindings/image.lm2#L25758)
- [`image\gpu\glResolveDepthValuesNV`](../../docs/core_catalog/bindings/image.lm2#L24842)

<a id="family-raster-state-blend"></a>
### Смешивание и alpha

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `func`, `ref` | Функция alpha-test и опорное значение alpha. |
| `mode`, `factor` | Режим смешивания/сочетания alpha и коэффициент выбранной операции. |

- [`image\gpu\glAlphaFunc`](../../docs/core_catalog/bindings/image.lm2#L13716)
- [`image\gpu\glAlphaFuncQCOM`](../../docs/core_catalog/bindings/image.lm2#L13721)
- [`image\gpu\glAlphaFuncxOES`](../../docs/core_catalog/bindings/image.lm2#L13726)
- [`image\gpu\glAlphaToCoverageDitherControlNV`](../../docs/core_catalog/bindings/image.lm2#L30429)
- [`image\gpu\glGlobalAlphaFactorbSUN`](../../docs/core_catalog/bindings/image.lm2#L25491)
- [`image\gpu\glGlobalAlphaFactordSUN`](../../docs/core_catalog/bindings/image.lm2#L2905)
- [`image\gpu\glGlobalAlphaFactorfSUN`](../../docs/core_catalog/bindings/image.lm2#L25496)
- [`image\gpu\glGlobalAlphaFactoriSUN`](../../docs/core_catalog/bindings/image.lm2#L3246)
- [`image\gpu\glGlobalAlphaFactorsSUN`](../../docs/core_catalog/bindings/image.lm2#L25501)
- [`image\gpu\glGlobalAlphaFactorubSUN`](../../docs/core_catalog/bindings/image.lm2#L25506)
- [`image\gpu\glGlobalAlphaFactoruiSUN`](../../docs/core_catalog/bindings/image.lm2#L29742)
- [`image\gpu\glGlobalAlphaFactorusSUN`](../../docs/core_catalog/bindings/image.lm2#L25511)

<a id="family-raster-state-lighting"></a>
### Освещение и материалы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `light`, `face`, `pname`, `param`, `params` | Номер источника света или сторона материала, свойство и его значение/массив компонентов. |
| `mode`, `coord`, `fog`, `value` | Модель освещения/тумана и координата или значение тумана. |
| `points`, `type`, `stride`, `n` | Массив координат тумана, тип компонентов и шаг в байтах; n задаёт число элементов таблицы функции тумана. |
| `device`, `allowed_frames_in_flight` | Устройство SDL и разрешённое число незавершённых кадров, ограничивающее задержку показа. |

- [`image\gpu\SetGPUAllowedFramesInFlight`](../../docs/core_catalog/bindings/image.lm2#L7497) — Задать максимальное число одновременно обрабатываемых кадров.
- [`image\gpu\glBindLightParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L30255)
- [`image\gpu\glBindMaterialParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L29727)
- [`image\gpu\glColorMaterial`](../../docs/core_catalog/bindings/image.lm2#L29673)
- [`image\gpu\glFogCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L9040)
- [`image\gpu\glFogCoordd`](../../docs/core_catalog/bindings/image.lm2#L2875)
- [`image\gpu\glFogCoorddEXT`](../../docs/core_catalog/bindings/image.lm2#L2880)
- [`image\gpu\glFogCoorddv`](../../docs/core_catalog/bindings/image.lm2#L27047)
- [`image\gpu\glFogCoorddvEXT`](../../docs/core_catalog/bindings/image.lm2#L27052)
- [`image\gpu\glFogCoordf`](../../docs/core_catalog/bindings/image.lm2#L25014)
- [`image\gpu\glFogCoordfEXT`](../../docs/core_catalog/bindings/image.lm2#L25019)
- [`image\gpu\glFogCoordfv`](../../docs/core_catalog/bindings/image.lm2#L27057)
- [`image\gpu\glFogCoordfvEXT`](../../docs/core_catalog/bindings/image.lm2#L27062)
- [`image\gpu\glFogCoordhNV`](../../docs/core_catalog/bindings/image.lm2#L32594)
- [`image\gpu\glFogCoordhvNV`](../../docs/core_catalog/bindings/image.lm2#L27473)
- [`image\gpu\glFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L4997)
- [`image\gpu\glFogf`](../../docs/core_catalog/bindings/image.lm2#L13825)
- [`image\gpu\glFogfv`](../../docs/core_catalog/bindings/image.lm2#L16060)
- [`image\gpu\glFogi`](../../docs/core_catalog/bindings/image.lm2#L8840)
- [`image\gpu\glFogiv`](../../docs/core_catalog/bindings/image.lm2#L16065)
- [`image\gpu\glFogxOES`](../../docs/core_catalog/bindings/image.lm2#L13830)
- [`image\gpu\glFogxvOES`](../../docs/core_catalog/bindings/image.lm2#L16004)
- [`image\gpu\glFragmentColorMaterialSGIX`](../../docs/core_catalog/bindings/image.lm2#L29678)
- [`image\gpu\glFragmentLightModelfSGIX`](../../docs/core_catalog/bindings/image.lm2#L13835)
- [`image\gpu\glFragmentLightModelfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16070)
- [`image\gpu\glFragmentLightModeliSGIX`](../../docs/core_catalog/bindings/image.lm2#L8845)
- [`image\gpu\glFragmentLightModelivSGIX`](../../docs/core_catalog/bindings/image.lm2#L16075)
- [`image\gpu\glFragmentLightfSGIX`](../../docs/core_catalog/bindings/image.lm2#L19592)
- [`image\gpu\glFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L20548)
- [`image\gpu\glFragmentLightiSGIX`](../../docs/core_catalog/bindings/image.lm2#L17343)
- [`image\gpu\glFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L20553)
- [`image\gpu\glFragmentMaterialfSGIX`](../../docs/core_catalog/bindings/image.lm2#L19565)
- [`image\gpu\glFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L20146)
- [`image\gpu\glFragmentMaterialiSGIX`](../../docs/core_catalog/bindings/image.lm2#L17297)
- [`image\gpu\glFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L20151)
- [`image\gpu\glGetFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L27630)
- [`image\gpu\glGetFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L20558)
- [`image\gpu\glGetFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L20563)
- [`image\gpu\glGetFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L20156)
- [`image\gpu\glGetFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L20161)
- [`image\gpu\glGetLightfv`](../../docs/core_catalog/bindings/image.lm2#L20568)
- [`image\gpu\glGetLightiv`](../../docs/core_catalog/bindings/image.lm2#L20573)
- [`image\gpu\glGetLightxOES`](../../docs/core_catalog/bindings/image.lm2#L20578)
- [`image\gpu\glGetMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L20166)
- [`image\gpu\glGetMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L20171)
- [`image\gpu\glGetMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L19570)
- [`image\gpu\glLightEnviSGIX`](../../docs/core_catalog/bindings/image.lm2#L8850)
- [`image\gpu\glLightModelf`](../../docs/core_catalog/bindings/image.lm2#L13840)
- [`image\gpu\glLightModelfv`](../../docs/core_catalog/bindings/image.lm2#L16140)
- [`image\gpu\glLightModeli`](../../docs/core_catalog/bindings/image.lm2#L8855)
- [`image\gpu\glLightModeliv`](../../docs/core_catalog/bindings/image.lm2#L16145)
- [`image\gpu\glLightModelxOES`](../../docs/core_catalog/bindings/image.lm2#L13845)
- [`image\gpu\glLightModelxvOES`](../../docs/core_catalog/bindings/image.lm2#L16019)
- [`image\gpu\glLightf`](../../docs/core_catalog/bindings/image.lm2#L19597)
- [`image\gpu\glLightfv`](../../docs/core_catalog/bindings/image.lm2#L20583)
- [`image\gpu\glLighti`](../../docs/core_catalog/bindings/image.lm2#L17348)
- [`image\gpu\glLightiv`](../../docs/core_catalog/bindings/image.lm2#L20588)
- [`image\gpu\glLightxOES`](../../docs/core_catalog/bindings/image.lm2#L19602)
- [`image\gpu\glLightxvOES`](../../docs/core_catalog/bindings/image.lm2#L20593)
- [`image\gpu\glMaterialf`](../../docs/core_catalog/bindings/image.lm2#L19575)
- [`image\gpu\glMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L20176)
- [`image\gpu\glMateriali`](../../docs/core_catalog/bindings/image.lm2#L17302)
- [`image\gpu\glMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L20181)
- [`image\gpu\glMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L19580)
- [`image\gpu\glMaterialxvOES`](../../docs/core_catalog/bindings/image.lm2#L20134)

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

- [`image\gpu\glClipControl`](../../docs/core_catalog/bindings/image.lm2#L30880)
- [`image\gpu\glClipControlEXT`](../../docs/core_catalog/bindings/image.lm2#L30885)
- [`image\gpu\glClipPlane`](../../docs/core_catalog/bindings/image.lm2#L15947)
- [`image\gpu\glClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L15952)
- [`image\gpu\glClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L15957)
- [`image\gpu\glCoverageMaskNV`](../../docs/core_catalog/bindings/image.lm2#L29103)
- [`image\gpu\glCoverageModulationNV`](../../docs/core_catalog/bindings/image.lm2#L29536)
- [`image\gpu\glCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L5160)
- [`image\gpu\glCoverageOperationNV`](../../docs/core_catalog/bindings/image.lm2#L30859)
- [`image\gpu\glCullFace`](../../docs/core_catalog/bindings/image.lm2#L30454)
- [`image\gpu\glCullParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L16050)
- [`image\gpu\glCullParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16055)
- [`image\gpu\glFragmentCoverageColorNV`](../../docs/core_catalog/bindings/image.lm2#L29515)
- [`image\gpu\glFrontFace`](../../docs/core_catalog/bindings/image.lm2#L30464)
- [`image\gpu\glGetClipPlane`](../../docs/core_catalog/bindings/image.lm2#L15962)
- [`image\gpu\glGetClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L15967)
- [`image\gpu\glGetClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L15972)
- [`image\gpu\glGetCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L4612)
- [`image\gpu\glGetInternalformatSampleivNV`](../../docs/core_catalog/bindings/image.lm2#L19319)
- [`image\gpu\glGetMultisamplefv`](../../docs/core_catalog/bindings/image.lm2#L20744)
- [`image\gpu\glGetMultisamplefvNV`](../../docs/core_catalog/bindings/image.lm2#L20749)
- [`image\gpu\glGetPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L27584)
- [`image\gpu\glGetnPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L4596)
- [`image\gpu\glGetnPolygonStippleARB`](../../docs/core_catalog/bindings/image.lm2#L4601)
- [`image\gpu\glMinSampleShading`](../../docs/core_catalog/bindings/image.lm2#L26459)
- [`image\gpu\glMinSampleShadingARB`](../../docs/core_catalog/bindings/image.lm2#L26464)
- [`image\gpu\glMinSampleShadingOES`](../../docs/core_catalog/bindings/image.lm2#L26469)
- [`image\gpu\glPolygonMode`](../../docs/core_catalog/bindings/image.lm2#L29688)
- [`image\gpu\glPolygonModeNV`](../../docs/core_catalog/bindings/image.lm2#L29693)
- [`image\gpu\glPolygonOffset`](../../docs/core_catalog/bindings/image.lm2#L25543)
- [`image\gpu\glPolygonOffsetClamp`](../../docs/core_catalog/bindings/image.lm2#L25560)
- [`image\gpu\glPolygonOffsetClampEXT`](../../docs/core_catalog/bindings/image.lm2#L25565)
- [`image\gpu\glPolygonOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L25527)
- [`image\gpu\glPolygonOffsetxOES`](../../docs/core_catalog/bindings/image.lm2#L25548)
- [`image\gpu\glPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L27589)
- [`image\gpu\glSampleCoverage`](../../docs/core_catalog/bindings/image.lm2#L6946)
- [`image\gpu\glSampleCoverageARB`](../../docs/core_catalog/bindings/image.lm2#L6951)
- [`image\gpu\glSampleMapATI`](../../docs/core_catalog/bindings/image.lm2#L29641)
- [`image\gpu\glSampleMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L6956)
- [`image\gpu\glSampleMaskIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L30139)
- [`image\gpu\glSampleMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L6961)
- [`image\gpu\glSampleMaski`](../../docs/core_catalog/bindings/image.lm2#L30398)
- [`image\gpu\glSamplePatternEXT`](../../docs/core_catalog/bindings/image.lm2#L30946)
- [`image\gpu\glSamplePatternSGIS`](../../docs/core_catalog/bindings/image.lm2#L30951)
- [`image\gpu\glConservativeRasterParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L13916)
- [`image\gpu\glConservativeRasterParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L8835)
- [`image\gpu\glLineStipple`](../../docs/core_catalog/bindings/image.lm2#L4321)
- [`image\gpu\glLineWidth`](../../docs/core_catalog/bindings/image.lm2#L26529)
- [`image\gpu\glLineWidthxOES`](../../docs/core_catalog/bindings/image.lm2#L26534)
- [`image\gpu\glPointParameterf`](../../docs/core_catalog/bindings/image.lm2#L13880)
- [`image\gpu\glPointParameterfARB`](../../docs/core_catalog/bindings/image.lm2#L13885)
- [`image\gpu\glPointParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L13890)
- [`image\gpu\glPointParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L13895)
- [`image\gpu\glPointParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16160)
- [`image\gpu\glPointParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L16165)
- [`image\gpu\glPointParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16170)
- [`image\gpu\glPointParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L16175)
- [`image\gpu\glPointParameteri`](../../docs/core_catalog/bindings/image.lm2#L8880)
- [`image\gpu\glPointParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L8885)
- [`image\gpu\glPointParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16180)
- [`image\gpu\glPointParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L16185)
- [`image\gpu\glPointParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16190)
- [`image\gpu\glRasterSamplesEXT`](../../docs/core_catalog/bindings/image.lm2#L17080)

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

- [`image\gpu\glAccum`](../../docs/core_catalog/bindings/image.lm2#L13804)
- [`image\gpu\glAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L13809)
- [`image\gpu\glClampColor`](../../docs/core_catalog/bindings/image.lm2#L31708)
- [`image\gpu\glClampColorARB`](../../docs/core_catalog/bindings/image.lm2#L31713)
- [`image\gpu\glClearAccum`](../../docs/core_catalog/bindings/image.lm2#L26010)
- [`image\gpu\glClearAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L26015)
- [`image\gpu\glClearColor`](../../docs/core_catalog/bindings/image.lm2#L26020)
- [`image\gpu\glClearColorIiEXT`](../../docs/core_catalog/bindings/image.lm2#L3460)
- [`image\gpu\glClearColorIuiEXT`](../../docs/core_catalog/bindings/image.lm2#L31270)
- [`image\gpu\glClearColorxOES`](../../docs/core_catalog/bindings/image.lm2#L26025)
- [`image\gpu\glColor3b`](../../docs/core_catalog/bindings/image.lm2#L25907)
- [`image\gpu\glColor3bv`](../../docs/core_catalog/bindings/image.lm2#L28394)
- [`image\gpu\glColor3d`](../../docs/core_catalog/bindings/image.lm2#L2960)
- [`image\gpu\glColor3dv`](../../docs/core_catalog/bindings/image.lm2#L28399)
- [`image\gpu\glColor3f`](../../docs/core_catalog/bindings/image.lm2#L25912)
- [`image\gpu\glColor3fv`](../../docs/core_catalog/bindings/image.lm2#L28404)
- [`image\gpu\glColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L32618)
- [`image\gpu\glColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L28409)
- [`image\gpu\glColor3i`](../../docs/core_catalog/bindings/image.lm2#L3437)
- [`image\gpu\glColor3iv`](../../docs/core_catalog/bindings/image.lm2#L28414)
- [`image\gpu\glColor3s`](../../docs/core_catalog/bindings/image.lm2#L25917)
- [`image\gpu\glColor3sv`](../../docs/core_catalog/bindings/image.lm2#L28419)
- [`image\gpu\glColor3ub`](../../docs/core_catalog/bindings/image.lm2#L25922)
- [`image\gpu\glColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L28424)
- [`image\gpu\glColor3ui`](../../docs/core_catalog/bindings/image.lm2#L31247)
- [`image\gpu\glColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L28429)
- [`image\gpu\glColor3us`](../../docs/core_catalog/bindings/image.lm2#L25927)
- [`image\gpu\glColor3usv`](../../docs/core_catalog/bindings/image.lm2#L28434)
- [`image\gpu\glColor3xOES`](../../docs/core_catalog/bindings/image.lm2#L25932)
- [`image\gpu\glColor3xvOES`](../../docs/core_catalog/bindings/image.lm2#L27011)
- [`image\gpu\glColor4b`](../../docs/core_catalog/bindings/image.lm2#L26030)
- [`image\gpu\glColor4bv`](../../docs/core_catalog/bindings/image.lm2#L28439)
- [`image\gpu\glColor4d`](../../docs/core_catalog/bindings/image.lm2#L2983)
- [`image\gpu\glColor4dv`](../../docs/core_catalog/bindings/image.lm2#L28444)
- [`image\gpu\glColor4f`](../../docs/core_catalog/bindings/image.lm2#L26035)
- [`image\gpu\glColor4fv`](../../docs/core_catalog/bindings/image.lm2#L28449)
- [`image\gpu\glColor4hNV`](../../docs/core_catalog/bindings/image.lm2#L32636)
- [`image\gpu\glColor4hvNV`](../../docs/core_catalog/bindings/image.lm2#L28454)
- [`image\gpu\glColor4i`](../../docs/core_catalog/bindings/image.lm2#L3465)
- [`image\gpu\glColor4iv`](../../docs/core_catalog/bindings/image.lm2#L28459)
- [`image\gpu\glColor4s`](../../docs/core_catalog/bindings/image.lm2#L26040)
- [`image\gpu\glColor4sv`](../../docs/core_catalog/bindings/image.lm2#L28464)
- [`image\gpu\glColor4ub`](../../docs/core_catalog/bindings/image.lm2#L26045)
- [`image\gpu\glColor4ubv`](../../docs/core_catalog/bindings/image.lm2#L28469)
- [`image\gpu\glColor4ui`](../../docs/core_catalog/bindings/image.lm2#L31275)
- [`image\gpu\glColor4uiv`](../../docs/core_catalog/bindings/image.lm2#L28474)
- [`image\gpu\glColor4us`](../../docs/core_catalog/bindings/image.lm2#L26050)
- [`image\gpu\glColor4usv`](../../docs/core_catalog/bindings/image.lm2#L28479)
- [`image\gpu\glColor4xOES`](../../docs/core_catalog/bindings/image.lm2#L26055)
- [`image\gpu\glColor4xvOES`](../../docs/core_catalog/bindings/image.lm2#L27016)
- [`image\gpu\glColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L5573)
- [`image\gpu\glColorMask`](../../docs/core_catalog/bindings/image.lm2#L29116)
- [`image\gpu\glColorMaskIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L17095)
- [`image\gpu\glColorMaski`](../../docs/core_catalog/bindings/image.lm2#L17100)
- [`image\gpu\glColorMaskiEXT`](../../docs/core_catalog/bindings/image.lm2#L17105)
- [`image\gpu\glColorMaskiOES`](../../docs/core_catalog/bindings/image.lm2#L17110)
- [`image\gpu\glColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L32277)
- [`image\gpu\glColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L16687)
- [`image\gpu\glColorP4ui`](../../docs/core_catalog/bindings/image.lm2#L32282)
- [`image\gpu\glColorP4uiv`](../../docs/core_catalog/bindings/image.lm2#L16692)
- [`image\gpu\glColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L11007)
- [`image\gpu\glColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L11012)
- [`image\gpu\glColorTable`](../../docs/core_catalog/bindings/image.lm2#L19488)
- [`image\gpu\glColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L19453)
- [`image\gpu\glColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21295)
- [`image\gpu\glColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L21300)
- [`image\gpu\glColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21305)
- [`image\gpu\glColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L21310)
- [`image\gpu\glColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L19493)
- [`image\gpu\glCopyColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L9539)
- [`image\gpu\glCopyColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L9544)
- [`image\gpu\glCopyColorTable`](../../docs/core_catalog/bindings/image.lm2#L17576)
- [`image\gpu\glCopyColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L17581)
- [`image\gpu\glGetColorTable`](../../docs/core_catalog/bindings/image.lm2#L23706)
- [`image\gpu\glGetColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L23675)
- [`image\gpu\glGetColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21375)
- [`image\gpu\glGetColorTableParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L21380)
- [`image\gpu\glGetColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L21385)
- [`image\gpu\glGetColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21390)
- [`image\gpu\glGetColorTableParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L21395)
- [`image\gpu\glGetColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L21400)
- [`image\gpu\glGetColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L23711)
- [`image\gpu\glGetnColorTable`](../../docs/core_catalog/bindings/image.lm2#L22783)
- [`image\gpu\glGetnColorTableARB`](../../docs/core_catalog/bindings/image.lm2#L22788)
- [`image\gpu\glSecondaryColor3b`](../../docs/core_catalog/bindings/image.lm2#L25937)
- [`image\gpu\glSecondaryColor3bEXT`](../../docs/core_catalog/bindings/image.lm2#L25942)
- [`image\gpu\glSecondaryColor3bv`](../../docs/core_catalog/bindings/image.lm2#L28574)
- [`image\gpu\glSecondaryColor3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L28579)
- [`image\gpu\glSecondaryColor3d`](../../docs/core_catalog/bindings/image.lm2#L2965)

<a id="family-raster-state-enable"></a>
### Включение и проверка режимов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cap`, `target`, `array` | Выбираемый режим GPU или вид клиентского массива. |
| `index` | Индекс буфера/слота для режима с отдельным состоянием по индексам. |

- [`image\gpu\glDisable`](../../docs/core_catalog/bindings/image.lm2#L29475)
- [`image\gpu\glDisableClientState`](../../docs/core_catalog/bindings/image.lm2#L29480)
- [`image\gpu\glDisableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L29188)
- [`image\gpu\glDisableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L29193)
- [`image\gpu\glDisableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L31789)
- [`image\gpu\glDisablei`](../../docs/core_catalog/bindings/image.lm2#L31794)
- [`image\gpu\glDisableiEXT`](../../docs/core_catalog/bindings/image.lm2#L31799)
- [`image\gpu\glDisableiNV`](../../docs/core_catalog/bindings/image.lm2#L31804)
- [`image\gpu\glDisableiOES`](../../docs/core_catalog/bindings/image.lm2#L31809)
- [`image\gpu\glEnable`](../../docs/core_catalog/bindings/image.lm2#L29485)
- [`image\gpu\glEnableClientState`](../../docs/core_catalog/bindings/image.lm2#L29490)
- [`image\gpu\glEnableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L29198)
- [`image\gpu\glEnableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L29203)
- [`image\gpu\glEnableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L31814)
- [`image\gpu\glEnablei`](../../docs/core_catalog/bindings/image.lm2#L31819)
- [`image\gpu\glEnableiEXT`](../../docs/core_catalog/bindings/image.lm2#L31824)
- [`image\gpu\glEnableiNV`](../../docs/core_catalog/bindings/image.lm2#L31829)
- [`image\gpu\glEnableiOES`](../../docs/core_catalog/bindings/image.lm2#L31834)
- [`image\gpu\glIsEnabled`](../../docs/core_catalog/bindings/image.lm2#L29495)
- [`image\gpu\glIsEnabledIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L31844)
- [`image\gpu\glIsEnabledi`](../../docs/core_catalog/bindings/image.lm2#L31849)
- [`image\gpu\glIsEnablediEXT`](../../docs/core_catalog/bindings/image.lm2#L31854)
- [`image\gpu\glIsEnablediNV`](../../docs/core_catalog/bindings/image.lm2#L31859)
- [`image\gpu\glIsEnablediOES`](../../docs/core_catalog/bindings/image.lm2#L31864)

<a id="family-raster-state-logic"></a>
### Логические операции и рекомендации

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `opcode` | Логическая операция, объединяющая исходный цвет и содержимое цели. |
| `target`, `mode` | Категория рекомендации драйверу и предпочитаемый режим качества/скорости. |

- [`image\gpu\glHint`](../../docs/core_catalog/bindings/image.lm2#L31961)
- [`image\gpu\glHintPGI`](../../docs/core_catalog/bindings/image.lm2#L8986)
- [`image\gpu\glLogicOp`](../../docs/core_catalog/bindings/image.lm2#L30849)

<a id="family-raster-state-extra-color"></a>
### Цвет и маски записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c` | Значение очистки индексного цветового буфера. |

- [`image\gpu\glClearIndex`](../../docs/core_catalog/bindings/image.lm2#L24964)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
