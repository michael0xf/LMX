# Цвет, глубина и raster state — 1

Цвет, глубина и raster state — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-raster-state"></a>
## Цвет, глубина и raster state

Состояние растеризации определяет, какие фрагменты проходят проверки и как их цвет записывается в результат. Настройки цвета, смешивания, глубины и stencil действуют вместе с выбранной геометрией и целью рисования.

<a id="family-raster-state-depth"></a>
### Глубина и stencil

- `image\gpu\SDL_SetGPUStencilReference` — Задать текущее опорное значение stencil в буфере команд.
- `image\gpu\glActiveStencilFaceEXT`
- `image\gpu\glClearDepth`
- `image\gpu\glClearDepthdNV`
- `image\gpu\glClearDepthf`
- `image\gpu\glClearDepthfOES`
- `image\gpu\glClearDepthxOES`
- `image\gpu\glClearStencil`
- `image\gpu\glDepthBoundsEXT`
- `image\gpu\glDepthBoundsdNV`
- `image\gpu\glDepthFunc`
- `image\gpu\glDepthMask`
- `image\gpu\glDepthRange`
- `image\gpu\glDepthRangeArraydvNV`
- `image\gpu\glDepthRangeArrayfvNV`
- `image\gpu\glDepthRangeArrayfvOES`
- `image\gpu\glDepthRangeArrayv`
- `image\gpu\glDepthRangeIndexed`
- `image\gpu\glDepthRangeIndexeddNV`
- `image\gpu\glDepthRangeIndexedfNV`
- `image\gpu\glDepthRangeIndexedfOES`
- `image\gpu\glDepthRangedNV`
- `image\gpu\glDepthRangef`
- `image\gpu\glDepthRangefOES`
- `image\gpu\glDepthRangexOES`
- `image\gpu\glResolveDepthValuesNV`

<a id="family-raster-state-blend"></a>
### Смешивание и alpha

- `image\gpu\glAlphaFunc`
- `image\gpu\glAlphaFuncQCOM`
- `image\gpu\glAlphaFuncxOES`
- `image\gpu\glAlphaToCoverageDitherControlNV`
- `image\gpu\glGlobalAlphaFactorbSUN`
- `image\gpu\glGlobalAlphaFactordSUN`
- `image\gpu\glGlobalAlphaFactorfSUN`
- `image\gpu\glGlobalAlphaFactoriSUN`
- `image\gpu\glGlobalAlphaFactorsSUN`
- `image\gpu\glGlobalAlphaFactorubSUN`
- `image\gpu\glGlobalAlphaFactoruiSUN`
- `image\gpu\glGlobalAlphaFactorusSUN`

<a id="family-raster-state-lighting"></a>
### Освещение и материалы

- `image\gpu\SDL_SetGPUAllowedFramesInFlight` — Задать максимальное число одновременно обрабатываемых кадров.
- `image\gpu\glBindLightParameterEXT`
- `image\gpu\glBindMaterialParameterEXT`
- `image\gpu\glColorMaterial`
- `image\gpu\glFogCoordFormatNV`
- `image\gpu\glFogCoordd`
- `image\gpu\glFogCoorddEXT`
- `image\gpu\glFogCoorddv`
- `image\gpu\glFogCoorddvEXT`
- `image\gpu\glFogCoordf`
- `image\gpu\glFogCoordfEXT`
- `image\gpu\glFogCoordfv`
- `image\gpu\glFogCoordfvEXT`
- `image\gpu\glFogCoordhNV`
- `image\gpu\glFogCoordhvNV`
- `image\gpu\glFogFuncSGIS`
- `image\gpu\glFogf`
- `image\gpu\glFogfv`
- `image\gpu\glFogi`
- `image\gpu\glFogiv`
- `image\gpu\glFogxOES`
- `image\gpu\glFogxvOES`
- `image\gpu\glFragmentColorMaterialSGIX`
- `image\gpu\glFragmentLightModelfSGIX`
- `image\gpu\glFragmentLightModelfvSGIX`
- `image\gpu\glFragmentLightModeliSGIX`
- `image\gpu\glFragmentLightModelivSGIX`
- `image\gpu\glFragmentLightfSGIX`
- `image\gpu\glFragmentLightfvSGIX`
- `image\gpu\glFragmentLightiSGIX`
- `image\gpu\glFragmentLightivSGIX`
- `image\gpu\glFragmentMaterialfSGIX`
- `image\gpu\glFragmentMaterialfvSGIX`
- `image\gpu\glFragmentMaterialiSGIX`
- `image\gpu\glFragmentMaterialivSGIX`
- `image\gpu\glGetFogFuncSGIS`
- `image\gpu\glGetFragmentLightfvSGIX`
- `image\gpu\glGetFragmentLightivSGIX`
- `image\gpu\glGetFragmentMaterialfvSGIX`
- `image\gpu\glGetFragmentMaterialivSGIX`
- `image\gpu\glGetLightfv`
- `image\gpu\glGetLightiv`
- `image\gpu\glGetLightxOES`
- `image\gpu\glGetMaterialfv`
- `image\gpu\glGetMaterialiv`
- `image\gpu\glGetMaterialxOES`
- `image\gpu\glLightEnviSGIX`
- `image\gpu\glLightModelf`
- `image\gpu\glLightModelfv`
- `image\gpu\glLightModeli`
- `image\gpu\glLightModeliv`
- `image\gpu\glLightModelxOES`
- `image\gpu\glLightModelxvOES`
- `image\gpu\glLightf`
- `image\gpu\glLightfv`
- `image\gpu\glLighti`
- `image\gpu\glLightiv`
- `image\gpu\glLightxOES`
- `image\gpu\glLightxvOES`
- `image\gpu\glMaterialf`
- `image\gpu\glMaterialfv`
- `image\gpu\glMateriali`
- `image\gpu\glMaterialiv`
- `image\gpu\glMaterialxOES`
- `image\gpu\glMaterialxvOES`

<a id="family-raster-state-raster"></a>
### Растеризация и multisampling

- `image\gpu\glClipControl`
- `image\gpu\glClipControlEXT`
- `image\gpu\glClipPlane`
- `image\gpu\glClipPlanefOES`
- `image\gpu\glClipPlanexOES`
- `image\gpu\glCoverageMaskNV`
- `image\gpu\glCoverageModulationNV`
- `image\gpu\glCoverageModulationTableNV`
- `image\gpu\glCoverageOperationNV`
- `image\gpu\glCullFace`
- `image\gpu\glCullParameterdvEXT`
- `image\gpu\glCullParameterfvEXT`
- `image\gpu\glFragmentCoverageColorNV`
- `image\gpu\glFrontFace`
- `image\gpu\glGetClipPlane`
- `image\gpu\glGetClipPlanefOES`
- `image\gpu\glGetClipPlanexOES`
- `image\gpu\glGetCoverageModulationTableNV`
- `image\gpu\glGetInternalformatSampleivNV`
- `image\gpu\glGetMultisamplefv`
- `image\gpu\glGetMultisamplefvNV`
- `image\gpu\glGetPolygonStipple`
- `image\gpu\glGetnPolygonStipple`
- `image\gpu\glGetnPolygonStippleARB`
- `image\gpu\glMinSampleShading`
- `image\gpu\glMinSampleShadingARB`
- `image\gpu\glMinSampleShadingOES`
- `image\gpu\glPolygonMode`
- `image\gpu\glPolygonModeNV`
- `image\gpu\glPolygonOffset`
- `image\gpu\glPolygonOffsetClamp`
- `image\gpu\glPolygonOffsetClampEXT`
- `image\gpu\glPolygonOffsetEXT`
- `image\gpu\glPolygonOffsetxOES`
- `image\gpu\glPolygonStipple`
- `image\gpu\glSampleCoverage`
- `image\gpu\glSampleCoverageARB`
- `image\gpu\glSampleMapATI`
- `image\gpu\glSampleMaskEXT`
- `image\gpu\glSampleMaskIndexedNV`
- `image\gpu\glSampleMaskSGIS`
- `image\gpu\glSampleMaski`
- `image\gpu\glSamplePatternEXT`
- `image\gpu\glSamplePatternSGIS`
- `image\gpu\glConservativeRasterParameterfNV`
- `image\gpu\glConservativeRasterParameteriNV`
- `image\gpu\glLineStipple`
- `image\gpu\glLineWidth`
- `image\gpu\glLineWidthxOES`
- `image\gpu\glPointParameterf`
- `image\gpu\glPointParameterfARB`
- `image\gpu\glPointParameterfEXT`
- `image\gpu\glPointParameterfSGIS`
- `image\gpu\glPointParameterfv`
- `image\gpu\glPointParameterfvARB`
- `image\gpu\glPointParameterfvEXT`
- `image\gpu\glPointParameterfvSGIS`
- `image\gpu\glPointParameteri`
- `image\gpu\glPointParameteriNV`
- `image\gpu\glPointParameteriv`
- `image\gpu\glPointParameterivNV`
- `image\gpu\glPointParameterxvOES`
- `image\gpu\glRasterSamplesEXT`

<a id="family-raster-state-color"></a>
### Цвета и маски записи

- `image\gpu\glAccum`
- `image\gpu\glAccumxOES`
- `image\gpu\glClampColor`
- `image\gpu\glClampColorARB`
- `image\gpu\glClearAccum`
- `image\gpu\glClearAccumxOES`
- `image\gpu\glClearColor`
- `image\gpu\glClearColorIiEXT`
- `image\gpu\glClearColorIuiEXT`
- `image\gpu\glClearColorxOES`
- `image\gpu\glColor3b`
- `image\gpu\glColor3bv`
- `image\gpu\glColor3d`
- `image\gpu\glColor3dv`
- `image\gpu\glColor3f`
- `image\gpu\glColor3fv`
- `image\gpu\glColor3hNV`
- `image\gpu\glColor3hvNV`
- `image\gpu\glColor3i`
- `image\gpu\glColor3iv`
- `image\gpu\glColor3s`
- `image\gpu\glColor3sv`
- `image\gpu\glColor3ub`
- `image\gpu\glColor3ubv`
- `image\gpu\glColor3ui`
- `image\gpu\glColor3uiv`
- `image\gpu\glColor3us`
- `image\gpu\glColor3usv`
- `image\gpu\glColor3xOES`
- `image\gpu\glColor3xvOES`
- `image\gpu\glColor4b`
- `image\gpu\glColor4bv`
- `image\gpu\glColor4d`
- `image\gpu\glColor4dv`
- `image\gpu\glColor4f`
- `image\gpu\glColor4fv`
- `image\gpu\glColor4hNV`
- `image\gpu\glColor4hvNV`
- `image\gpu\glColor4i`
- `image\gpu\glColor4iv`
- `image\gpu\glColor4s`
- `image\gpu\glColor4sv`
- `image\gpu\glColor4ub`
- `image\gpu\glColor4ubv`
- `image\gpu\glColor4ui`
- `image\gpu\glColor4uiv`
- `image\gpu\glColor4us`
- `image\gpu\glColor4usv`
- `image\gpu\glColor4xOES`
- `image\gpu\glColor4xvOES`
- `image\gpu\glColorFormatNV`
- `image\gpu\glColorMask`
- `image\gpu\glColorMaskIndexedEXT`
- `image\gpu\glColorMaski`
- `image\gpu\glColorMaskiEXT`
- `image\gpu\glColorMaskiOES`
- `image\gpu\glColorP3ui`
- `image\gpu\glColorP3uiv`
- `image\gpu\glColorP4ui`
- `image\gpu\glColorP4uiv`
- `image\gpu\glColorSubTable`
- `image\gpu\glColorSubTableEXT`
- `image\gpu\glColorTable`
- `image\gpu\glColorTableEXT`
- `image\gpu\glColorTableParameterfv`
- `image\gpu\glColorTableParameterfvSGI`
- `image\gpu\glColorTableParameteriv`
- `image\gpu\glColorTableParameterivSGI`
- `image\gpu\glColorTableSGI`
- `image\gpu\glCopyColorSubTable`
- `image\gpu\glCopyColorSubTableEXT`
- `image\gpu\glCopyColorTable`
- `image\gpu\glCopyColorTableSGI`
- `image\gpu\glGetColorTable`
- `image\gpu\glGetColorTableEXT`
- `image\gpu\glGetColorTableParameterfv`
- `image\gpu\glGetColorTableParameterfvEXT`
- `image\gpu\glGetColorTableParameterfvSGI`
- `image\gpu\glGetColorTableParameteriv`
- `image\gpu\glGetColorTableParameterivEXT`
- `image\gpu\glGetColorTableParameterivSGI`
- `image\gpu\glGetColorTableSGI`
- `image\gpu\glGetnColorTable`
- `image\gpu\glGetnColorTableARB`
- `image\gpu\glSecondaryColor3b`
- `image\gpu\glSecondaryColor3bEXT`
- `image\gpu\glSecondaryColor3bv`
- `image\gpu\glSecondaryColor3bvEXT`
- `image\gpu\glSecondaryColor3d`

<a id="family-raster-state-enable"></a>
### Включение и проверка режимов

- `image\gpu\glDisable`
- `image\gpu\glDisableClientState`
- `image\gpu\glDisableClientStateIndexedEXT`
- `image\gpu\glDisableClientStateiEXT`
- `image\gpu\glDisableIndexedEXT`
- `image\gpu\glDisablei`
- `image\gpu\glDisableiEXT`
- `image\gpu\glDisableiNV`
- `image\gpu\glDisableiOES`
- `image\gpu\glEnable`
- `image\gpu\glEnableClientState`
- `image\gpu\glEnableClientStateIndexedEXT`
- `image\gpu\glEnableClientStateiEXT`
- `image\gpu\glEnableIndexedEXT`
- `image\gpu\glEnablei`
- `image\gpu\glEnableiEXT`
- `image\gpu\glEnableiNV`
- `image\gpu\glEnableiOES`
- `image\gpu\glIsEnabled`
- `image\gpu\glIsEnabledIndexedEXT`
- `image\gpu\glIsEnabledi`
- `image\gpu\glIsEnablediEXT`
- `image\gpu\glIsEnablediNV`
- `image\gpu\glIsEnablediOES`

<a id="family-raster-state-logic"></a>
### Логические операции и рекомендации

- `image\gpu\glHint`
- `image\gpu\glHintPGI`
- `image\gpu\glLogicOp`

<a id="family-raster-state-extra-color"></a>
### Цвет и маски записи

- `image\gpu\glClearIndex`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
