# Color, depth and raster state — 1

Color, depth and raster state — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-raster-state"></a>
## Color, depth and raster state

Raster state determines which fragments pass the tests and how their color reaches the result. Color, blending, depth and stencil settings work with the selected geometry and render target.

<a id="family-raster-state-depth"></a>
### Depth and stencil

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `func`, `face` | Depth/stencil comparison function and primitive face. frontfunc/backfunc sets separate face tests. |
| `reference` | Stencil reference and mask of compared or writable bits. |
| `near_val`, `far_val`, `zNear`, `zFar`, `zmin`, `zmax`, `n`, `f`, `v` | Near/far depth-range bounds or an array of ranges. |
| `first`, `count`, `index` | First viewport, range count and an individual viewport index. |
| `d`, `depth`, `s` | Depth/stencil clear value, or clear-extension tag and its bit count. |
| `flag`, `render_pass` | Depth-write enable flag, or SDL pass whose stencil reference is set. |

- [`image\gpu\SDL_SetGPUStencilReference`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54412) — Sets the current stencil reference value on a command buffer.
- [`image\gpu\glActiveStencilFaceEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61104)
- [`image\gpu\glClearDepth`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63673)
- [`image\gpu\glClearDepthdNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63685)
- [`image\gpu\glClearDepthf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63697)
- [`image\gpu\glClearDepthfOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63709)
- [`image\gpu\glClearDepthxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63721)
- [`image\gpu\glClearStencil`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63888)
- [`image\gpu\glDepthBoundsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68237)
- [`image\gpu\glDepthBoundsdNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68250)
- [`image\gpu\glDepthFunc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68263)
- [`image\gpu\glDepthMask`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68275)
- [`image\gpu\glDepthRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68287)
- [`image\gpu\glDepthRangeArraydvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68300)
- [`image\gpu\glDepthRangeArrayfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68314)
- [`image\gpu\glDepthRangeArrayfvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68328)
- [`image\gpu\glDepthRangeArrayv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68342)
- [`image\gpu\glDepthRangeIndexed`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68356)
- [`image\gpu\glDepthRangeIndexeddNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68370)
- [`image\gpu\glDepthRangeIndexedfNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68384)
- [`image\gpu\glDepthRangeIndexedfOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68398)
- [`image\gpu\glDepthRangedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68412)
- [`image\gpu\glDepthRangef`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68425)
- [`image\gpu\glDepthRangefOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68438)
- [`image\gpu\glDepthRangexOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68451)
- [`image\gpu\glResolveDepthValuesNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92710)

<a id="family-raster-state-blend"></a>
### Blending and alpha

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `func`, `ref` | Alpha-test comparison function and reference alpha. |
| `mode`, `factor` | Alpha-combination/blending mode and selected operation factor. |

- [`image\gpu\glAlphaFunc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61213)
- [`image\gpu\glAlphaFuncQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61226)
- [`image\gpu\glAlphaFuncxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61239)
- [`image\gpu\glAlphaToCoverageDitherControlNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61252)
- [`image\gpu\glGlobalAlphaFactorbSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79846)
- [`image\gpu\glGlobalAlphaFactordSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79858)
- [`image\gpu\glGlobalAlphaFactorfSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79870)
- [`image\gpu\glGlobalAlphaFactoriSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79882)
- [`image\gpu\glGlobalAlphaFactorsSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79894)
- [`image\gpu\glGlobalAlphaFactorubSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79906)
- [`image\gpu\glGlobalAlphaFactoruiSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79918)
- [`image\gpu\glGlobalAlphaFactorusSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79930)

<a id="family-raster-state-lighting"></a>
### Lighting and materials

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `light`, `face`, `pname`, `param`, `params` | Light index or material face, property selector and value/component array. |
| `mode`, `coord`, `fog`, `value` | Lighting/fog mode and fog coordinate or value. |
| `points`, `type`, `stride`, `n` | Fog-coordinate array, component type and byte stride; n counts fog-function table entries. |
| `device`, `allowed_frames_in_flight` | SDL device and allowed frames in flight, limiting presentation latency. |

- [`image\gpu\SDL_SetGPUAllowedFramesInFlight`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54331) — Configures the maximum allowed number of frames in flight.
- [`image\gpu\glBindLightParameterEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62027)
- [`image\gpu\glBindMaterialParameterEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62040)
- [`image\gpu\glColorMaterial`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64943)
- [`image\gpu\glFogCoordFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71014)
- [`image\gpu\glFogCoordd`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71070)
- [`image\gpu\glFogCoorddEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71082)
- [`image\gpu\glFogCoorddv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71094)
- [`image\gpu\glFogCoorddvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71106)
- [`image\gpu\glFogCoordf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71118)
- [`image\gpu\glFogCoordfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71130)
- [`image\gpu\glFogCoordfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71142)
- [`image\gpu\glFogCoordfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71154)
- [`image\gpu\glFogCoordhNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71166)
- [`image\gpu\glFogCoordhvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71178)
- [`image\gpu\glFogFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71190)
- [`image\gpu\glFogf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71203)
- [`image\gpu\glFogfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71216)
- [`image\gpu\glFogi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71229)
- [`image\gpu\glFogiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71242)
- [`image\gpu\glFogxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71255)
- [`image\gpu\glFogxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71268)
- [`image\gpu\glFragmentColorMaterialSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71281)
- [`image\gpu\glFragmentLightModelfSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71306)
- [`image\gpu\glFragmentLightModelfvSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71319)
- [`image\gpu\glFragmentLightModeliSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71332)
- [`image\gpu\glFragmentLightModelivSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71345)
- [`image\gpu\glFragmentLightfSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71358)
- [`image\gpu\glFragmentLightfvSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71372)
- [`image\gpu\glFragmentLightiSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71386)
- [`image\gpu\glFragmentLightivSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71400)
- [`image\gpu\glFragmentMaterialfSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71414)
- [`image\gpu\glFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71428)
- [`image\gpu\glFragmentMaterialiSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71442)
- [`image\gpu\glFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71456)
- [`image\gpu\glGetFogFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73929)
- [`image\gpu\glGetFragmentLightfvSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73993)
- [`image\gpu\glGetFragmentLightivSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74007)
- [`image\gpu\glGetFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74021)
- [`image\gpu\glGetFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74035)
- [`image\gpu\glGetLightfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74635)
- [`image\gpu\glGetLightiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74649)
- [`image\gpu\glGetLightxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74663)
- [`image\gpu\glGetMaterialfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74879)
- [`image\gpu\glGetMaterialiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74893)
- [`image\gpu\glGetMaterialxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74907)
- [`image\gpu\glLightEnviSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81341)
- [`image\gpu\glLightModelf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81354)
- [`image\gpu\glLightModelfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81367)
- [`image\gpu\glLightModeli`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81380)
- [`image\gpu\glLightModeliv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81393)
- [`image\gpu\glLightModelxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81406)
- [`image\gpu\glLightModelxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81419)
- [`image\gpu\glLightf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81432)
- [`image\gpu\glLightfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81446)
- [`image\gpu\glLighti`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81460)
- [`image\gpu\glLightiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81474)
- [`image\gpu\glLightxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81488)
- [`image\gpu\glLightxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81502)
- [`image\gpu\glMaterialf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82469)
- [`image\gpu\glMaterialfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82483)
- [`image\gpu\glMateriali`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82497)
- [`image\gpu\glMaterialiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82511)
- [`image\gpu\glMaterialxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82525)
- [`image\gpu\glMaterialxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82539)

<a id="family-raster-state-raster"></a>
### Rasterization and multisampling

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `factor`, `units`, `clamp`, `bias` | In PolygonOffset, depth-offset scale, constant term and clamp. In LineStipple, factor is the repeat count for each bit of the 16-bit line pattern. |
| `face`, `mode`, `width` | Polygon face/rendering mode or line width. |
| `mask`, `maskNumber`, `invert`, `value`, `samples`, `fixedsamplelocations` | Sample mask/index, inversion/coverage fraction, sample count and fixed sample-location setting. |
| `pname`, `param`, `params`, `target`, `index`, `val`, `v` | Selected raster/sample-state parameter, index and value or output array. |
| `plane`, `equation`, `color`, `depth`, `origin`, `interp`, `pattern` | Plane and equation, color/depth interpolation mode, coordinate origin or raster pattern. |
| `bufSize`, `internalformat`, `count`, `n`, `components`, `dst`, `swizzle`, `operation` | Array capacity/format, component count and swizzle/operation settings for the selected extension. |

- [`image\gpu\glClipControl`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64066)
- [`image\gpu\glClipControlEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64079)
- [`image\gpu\glClipPlane`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64092)
- [`image\gpu\glClipPlanefOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64105)
- [`image\gpu\glClipPlanexOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64118)
- [`image\gpu\glCoverageMaskNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67042)
- [`image\gpu\glCoverageModulationNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67054)
- [`image\gpu\glCoverageModulationTableNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67066)
- [`image\gpu\glCoverageOperationNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67079)
- [`image\gpu\glCullFace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67387)
- [`image\gpu\glCullParameterdvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67399)
- [`image\gpu\glCullParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67412)
- [`image\gpu\glFragmentCoverageColorNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71294)
- [`image\gpu\glFrontFace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72096)
- [`image\gpu\glGetClipPlane`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73132)
- [`image\gpu\glGetClipPlanefOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73145)
- [`image\gpu\glGetClipPlanexOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73158)
- [`image\gpu\glGetCoverageModulationTableNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73583)
- [`image\gpu\glGetInternalformatSampleivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74544)
- [`image\gpu\glGetMultisamplefv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75223)
- [`image\gpu\glGetMultisamplefvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75237)
- [`image\gpu\glGetPolygonStipple`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76305)
- [`image\gpu\glGetnPolygonStipple`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79523)
- [`image\gpu\glGetnPolygonStippleARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79536)
- [`image\gpu\glMinSampleShading`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83039)
- [`image\gpu\glMinSampleShadingARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83051)
- [`image\gpu\glMinSampleShadingOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83063)
- [`image\gpu\glPolygonMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87965)
- [`image\gpu\glPolygonModeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87978)
- [`image\gpu\glPolygonOffset`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87991)
- [`image\gpu\glPolygonOffsetClamp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88004)
- [`image\gpu\glPolygonOffsetClampEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88018)
- [`image\gpu\glPolygonOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88032)
- [`image\gpu\glPolygonOffsetxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88045)
- [`image\gpu\glPolygonStipple`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88058)
- [`image\gpu\glSampleCoverage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92799)
- [`image\gpu\glSampleCoverageARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92812)
- [`image\gpu\glSampleMapATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92825)
- [`image\gpu\glSampleMaskEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92839)
- [`image\gpu\glSampleMaskIndexedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92852)
- [`image\gpu\glSampleMaskSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92865)
- [`image\gpu\glSampleMaski`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92878)
- [`image\gpu\glSamplePatternEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92891)
- [`image\gpu\glSamplePatternSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92903)
- [`image\gpu\glConservativeRasterParameterfNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65960)
- [`image\gpu\glConservativeRasterParameteriNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65973)
- [`image\gpu\glLineStipple`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81516)
- [`image\gpu\glLineWidth`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81529)
- [`image\gpu\glLineWidthxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81541)
- [`image\gpu\glPointParameterf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87748)
- [`image\gpu\glPointParameterfARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87761)
- [`image\gpu\glPointParameterfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87774)
- [`image\gpu\glPointParameterfSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87787)
- [`image\gpu\glPointParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87800)
- [`image\gpu\glPointParameterfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87813)
- [`image\gpu\glPointParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87826)
- [`image\gpu\glPointParameterfvSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87839)
- [`image\gpu\glPointParameteri`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87852)
- [`image\gpu\glPointParameteriNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87865)
- [`image\gpu\glPointParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87878)
- [`image\gpu\glPointParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87891)
- [`image\gpu\glPointParameterxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87904)
- [`image\gpu\glRasterSamplesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91755)

<a id="family-raster-state-color"></a>
### Colors and write masks

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `alpha`, `color`, `v` | Color components, vector or packed value. In ColorMask, components enable writing the corresponding channels. |
| `index`, `clamp` | Color-buffer index or color-range clamping mode. |
| `target`, `table`, `pname`, `params`, `format`, `internalformat`, `internalFormat`, `type` | Color table/property and transferred component format. |
| `data`, `count`, `size`, `stride`, `bufSize`, `start`, `width`, `x`, `y` | Color array, record count/size, byte stride, output capacity and copy region. |
| `components`, `op`, `value` | Component set and color-accumulation operation with factor value. |

- [`image\gpu\glAccum`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61026)
- [`image\gpu\glAccumxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61039)
- [`image\gpu\glClampColor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63454)
- [`image\gpu\glClampColorARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63467)
- [`image\gpu\glClearAccum`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63492)
- [`image\gpu\glClearAccumxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63507)
- [`image\gpu\glClearColor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63613)
- [`image\gpu\glClearColorIiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63628)
- [`image\gpu\glClearColorIuiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63643)
- [`image\gpu\glClearColorxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63658)
- [`image\gpu\glColor3b`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64131)
- [`image\gpu\glColor3bv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64145)
- [`image\gpu\glColor3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64157)
- [`image\gpu\glColor3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64171)
- [`image\gpu\glColor3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64183)
- [`image\gpu\glColor3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64227)
- [`image\gpu\glColor3hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64239)
- [`image\gpu\glColor3hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64253)
- [`image\gpu\glColor3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64265)
- [`image\gpu\glColor3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64279)
- [`image\gpu\glColor3s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64291)
- [`image\gpu\glColor3sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64305)
- [`image\gpu\glColor3ub`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64317)
- [`image\gpu\glColor3ubv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64331)
- [`image\gpu\glColor3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64343)
- [`image\gpu\glColor3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64357)
- [`image\gpu\glColor3us`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64369)
- [`image\gpu\glColor3usv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64383)
- [`image\gpu\glColor3xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64395)
- [`image\gpu\glColor3xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64409)
- [`image\gpu\glColor4b`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64421)
- [`image\gpu\glColor4bv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64436)
- [`image\gpu\glColor4d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64448)
- [`image\gpu\glColor4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64463)
- [`image\gpu\glColor4f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64475)
- [`image\gpu\glColor4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64525)
- [`image\gpu\glColor4hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64537)
- [`image\gpu\glColor4hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64552)
- [`image\gpu\glColor4i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64564)
- [`image\gpu\glColor4iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64579)
- [`image\gpu\glColor4s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64591)
- [`image\gpu\glColor4sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64606)
- [`image\gpu\glColor4ub`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64618)
- [`image\gpu\glColor4ubv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64694)
- [`image\gpu\glColor4ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64706)
- [`image\gpu\glColor4uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64721)
- [`image\gpu\glColor4us`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64733)
- [`image\gpu\glColor4usv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64748)
- [`image\gpu\glColor4xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64760)
- [`image\gpu\glColor4xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64775)
- [`image\gpu\glColorFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64787)
- [`image\gpu\glColorMask`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64864)
- [`image\gpu\glColorMaskIndexedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64879)
- [`image\gpu\glColorMaski`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64895)
- [`image\gpu\glColorMaskiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64911)
- [`image\gpu\glColorMaskiOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64927)
- [`image\gpu\glColorP3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64956)
- [`image\gpu\glColorP3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64969)
- [`image\gpu\glColorP4ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64982)
- [`image\gpu\glColorP4uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64995)
- [`image\gpu\glColorSubTable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65069)
- [`image\gpu\glColorSubTableEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65086)
- [`image\gpu\glColorTable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65103)
- [`image\gpu\glColorTableEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65120)
- [`image\gpu\glColorTableParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65137)
- [`image\gpu\glColorTableParameterfvSGI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65151)
- [`image\gpu\glColorTableParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65165)
- [`image\gpu\glColorTableParameterivSGI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65179)
- [`image\gpu\glColorTableSGI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65193)
- [`image\gpu\glCopyColorSubTable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66228)
- [`image\gpu\glCopyColorSubTableEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66244)
- [`image\gpu\glCopyColorTable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66260)
- [`image\gpu\glCopyColorTableSGI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66276)
- [`image\gpu\glGetColorTable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73171)
- [`image\gpu\glGetColorTableEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73186)
- [`image\gpu\glGetColorTableParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73201)
- [`image\gpu\glGetColorTableParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73215)
- [`image\gpu\glGetColorTableParameterfvSGI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73229)
- [`image\gpu\glGetColorTableParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73243)
- [`image\gpu\glGetColorTableParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73257)
- [`image\gpu\glGetColorTableParameterivSGI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73271)
- [`image\gpu\glGetColorTableSGI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73285)
- [`image\gpu\glGetnColorTable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79187)
- [`image\gpu\glGetnColorTableARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79203)
- [`image\gpu\glSecondaryColor3b`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93270)
- [`image\gpu\glSecondaryColor3bEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93284)
- [`image\gpu\glSecondaryColor3bv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93298)
- [`image\gpu\glSecondaryColor3bvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93310)
- [`image\gpu\glSecondaryColor3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93322)

<a id="family-raster-state-enable"></a>
### Enabling and querying modes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cap`, `target`, `array` | Selected GPU capability or client-array kind. |
| `index` | Buffer/slot index for an indexed capability. |

- [`image\gpu\glDisable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68504)
- [`image\gpu\glDisableClientState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68516)
- [`image\gpu\glDisableClientStateIndexedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68528)
- [`image\gpu\glDisableClientStateiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68541)
- [`image\gpu\glDisableIndexedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68566)
- [`image\gpu\glDisablei`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68667)
- [`image\gpu\glDisableiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68680)
- [`image\gpu\glDisableiNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68693)
- [`image\gpu\glDisableiOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68706)
- [`image\gpu\glEnable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69856)
- [`image\gpu\glEnableClientState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69868)
- [`image\gpu\glEnableClientStateIndexedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69880)
- [`image\gpu\glEnableClientStateiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69893)
- [`image\gpu\glEnableIndexedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69918)
- [`image\gpu\glEnablei`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70019)
- [`image\gpu\glEnableiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70032)
- [`image\gpu\glEnableiNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70045)
- [`image\gpu\glEnableiOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70058)
- [`image\gpu\glIsEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80669)
- [`image\gpu\glIsEnabledIndexedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80681)
- [`image\gpu\glIsEnabledi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80694)
- [`image\gpu\glIsEnablediEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80707)
- [`image\gpu\glIsEnablediNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80720)
- [`image\gpu\glIsEnablediOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80733)

<a id="family-raster-state-logic"></a>
### Logic operations and implementation hints

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `opcode` | Logic operation combining source color with destination contents. |
| `target`, `mode` | Driver-hint category and preferred quality/speed mode. |

- [`image\gpu\glHint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79942)
- [`image\gpu\glHintPGI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79955)
- [`image\gpu\glLogicOp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81822)

<a id="family-raster-state-extra-color"></a>
### Color and write masks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c` | Clear value for an indexed-color buffer. |

- [`image\gpu\glClearIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63733)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
