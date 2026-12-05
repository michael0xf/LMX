# Pixel processing and convolution

Pixel processing and convolution — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-image-processing"></a>
## Pixel processing and convolution

Pixel-processing operations configure component transforms, lookup tables and convolutions. A convolution has a kernel and an input region; set the processing parameters before issuing the operation that consumes the image.

<a id="family-image-processing-convolution"></a>
### Convolutions and filters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `format`, `internalformat`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `image`, `row`, `column`, `span` | 2D convolution kernel or separate row/column kernels. Get writes coefficients to output arrays. |
| `width`, `height`, `x`, `y` | Kernel dimensions or framebuffer region from which it is copied. |
| `bufSize`, `rowBufSize`, `columnBufSize` | Output-array capacities in bytes. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L19468)
- [`image\gpu\glConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19473)
- [`image\gpu\glConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L18327)
- [`image\gpu\glConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L18332)
- [`image\gpu\glConvolutionParameterf`](../../docs/core_catalog/bindings/image.lm2#L19709)
- [`image\gpu\glConvolutionParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L19714)
- [`image\gpu\glConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21315)
- [`image\gpu\glConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L21320)
- [`image\gpu\glConvolutionParameteri`](../../docs/core_catalog/bindings/image.lm2#L17494)
- [`image\gpu\glConvolutionParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L17499)
- [`image\gpu\glConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21325)
- [`image\gpu\glConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L21330)
- [`image\gpu\glConvolutionParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L19667)
- [`image\gpu\glConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L21335)
- [`image\gpu\glCopyConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L17586)
- [`image\gpu\glCopyConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L17591)
- [`image\gpu\glCopyConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L17627)
- [`image\gpu\glCopyConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L17632)
- [`image\gpu\glGetConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L23688)
- [`image\gpu\glGetConvolutionFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L23693)
- [`image\gpu\glGetConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21405)
- [`image\gpu\glGetConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L21410)
- [`image\gpu\glGetConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21415)
- [`image\gpu\glGetConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L21420)
- [`image\gpu\glGetConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L21425)
- [`image\gpu\glGetSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L24011)
- [`image\gpu\glGetSeparableFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L24016)
- [`image\gpu\glGetnConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L22764)
- [`image\gpu\glGetnConvolutionFilterARB`](../../docs/core_catalog/bindings/image.lm2#L22769)
- [`image\gpu\glGetnSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L22847)
- [`image\gpu\glGetnSeparableFilterARB`](../../docs/core_catalog/bindings/image.lm2#L22852)
- [`image\gpu\glSeparableFilter2D`](../../docs/core_catalog/bindings/image.lm2#L18350)
- [`image\gpu\glSeparableFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L18355)

<a id="family-image-processing-statistics"></a>
### Histograms and ranges

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `format`, `internalformat`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `width` | Histogram bin count. |
| `sink`, `reset` | sink stops further processing after statistics are accumulated; reset clears statistics after reading. |
| `values`, `bufSize` | Output counts/minima/maxima and array capacity in bytes. |
| `pname`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glGetHistogram`](../../docs/core_catalog/bindings/image.lm2#L17171)
- [`image\gpu\glGetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L17176)
- [`image\gpu\glGetHistogramParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21440)
- [`image\gpu\glGetHistogramParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L21445)
- [`image\gpu\glGetHistogramParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21450)
- [`image\gpu\glGetHistogramParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L21455)
- [`image\gpu\glGetHistogramParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L21460)
- [`image\gpu\glGetnHistogram`](../../docs/core_catalog/bindings/image.lm2#L17141)
- [`image\gpu\glGetnHistogramARB`](../../docs/core_catalog/bindings/image.lm2#L17146)
- [`image\gpu\glHistogram`](../../docs/core_catalog/bindings/image.lm2#L13460)
- [`image\gpu\glHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L13465)
- [`image\gpu\glMinmax`](../../docs/core_catalog/bindings/image.lm2#L22230)
- [`image\gpu\glMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L22235)
- [`image\gpu\glResetHistogram`](../../docs/core_catalog/bindings/image.lm2#L31594)
- [`image\gpu\glResetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L31599)
- [`image\gpu\glResetMinmax`](../../docs/core_catalog/bindings/image.lm2#L31604)
- [`image\gpu\glResetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L31609)

<a id="family-image-processing-lookup"></a>
### Component lookup tables

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `map` | Selected component-mapping table. |
| `values`, `mapsize`, `size`, `bufSize` | Value array and element count; bufSize bounds output storage in bytes. |
| `pname`, `param` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glGetPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L15800)
- [`image\gpu\glGetPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L15805)
- [`image\gpu\glGetPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L15810)
- [`image\gpu\glGetPixelMapxv`](../../docs/core_catalog/bindings/image.lm2#L11570)
- [`image\gpu\glGetnPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L11511)
- [`image\gpu\glGetnPixelMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L11516)
- [`image\gpu\glGetnPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L11521)
- [`image\gpu\glGetnPixelMapuivARB`](../../docs/core_catalog/bindings/image.lm2#L11526)
- [`image\gpu\glGetnPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L11531)
- [`image\gpu\glGetnPixelMapusvARB`](../../docs/core_catalog/bindings/image.lm2#L11536)
- [`image\gpu\glPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L11548)
- [`image\gpu\glPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L11553)
- [`image\gpu\glPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L11558)
- [`image\gpu\glPixelMapx`](../../docs/core_catalog/bindings/image.lm2#L11575)
- [`image\gpu\glPixelTransferf`](../../docs/core_catalog/bindings/image.lm2#L13870)
- [`image\gpu\glPixelTransferi`](../../docs/core_catalog/bindings/image.lm2#L8875)
- [`image\gpu\glPixelTransferxOES`](../../docs/core_catalog/bindings/image.lm2#L13875)

<a id="family-image-processing-combine"></a>
### Combining and shading rate

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `stage`, `portion`, `variable`, `input`, `mapping`, `componentUsage` | Register-combiner stage, RGB/alpha portion, input variable/source and component mapping. |
| `abOutput`, `cdOutput`, `sumOutput`, `abDotProduct`, `cdDotProduct`, `muxSum`, `scale`, `bias` | AB/CD/sum result registers, dot-product/mux selection and result scale/bias. |
| `rate`, `rates`, `shadingRates`, `combinerOp0`, `combinerOp1` | Shading rate and operations combining it with other rate sources. |
| `texture`, `target`, `attachment`, `baseLayer`, `numLayers`, `texelWidth`, `texelHeight` | Shading-rate texture, attachment/layers and screen region covered by one texel. |
| `first`, `count`, `maxCount`, `index`, `entry`, `viewport`, `samples`, `locations`, `location`, `order` | Rate/sample-position table range, viewport, sample count and processing order. |
| `pname`, `param`, `params`, `synchronize` | Selected parameter/value or request to synchronize a shading-rate change. |

- [`image\gpu\glBindShadingRateImageNV`](../../docs/core_catalog/bindings/image.lm2#L32029)
- [`image\gpu\glCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L31493)
- [`image\gpu\glCombinerOutputNV`](../../docs/core_catalog/bindings/image.lm2#L24423)
- [`image\gpu\glCombinerParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L13820)
- [`image\gpu\glCombinerParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L16040)
- [`image\gpu\glCombinerParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L8830)
- [`image\gpu\glCombinerParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L16045)
- [`image\gpu\glCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L21061)
- [`image\gpu\glFinalCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L32517)
- [`image\gpu\glFramebufferShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L22548)
- [`image\gpu\glGetCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L24384)
- [`image\gpu\glGetCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L24389)
- [`image\gpu\glGetCombinerOutputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L23626)
- [`image\gpu\glGetCombinerOutputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L23631)
- [`image\gpu\glGetCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L21066)
- [`image\gpu\glGetFinalCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L21878)
- [`image\gpu\glGetFinalCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L21883)
- [`image\gpu\glGetFragmentShadingRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L4150)
- [`image\gpu\glGetShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L21934)
- [`image\gpu\glGetShadingRateSampleLocationivNV`](../../docs/core_catalog/bindings/image.lm2#L23600)
- [`image\gpu\glShadingRateCombinerOpsEXT`](../../docs/core_catalog/bindings/image.lm2#L29526)
- [`image\gpu\glShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L31230)
- [`image\gpu\glShadingRateImageBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L29131)
- [`image\gpu\glShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L18722)
- [`image\gpu\glShadingRateQCOM`](../../docs/core_catalog/bindings/image.lm2#L31235)
- [`image\gpu\glShadingRateSampleOrderCustomNV`](../../docs/core_catalog/bindings/image.lm2#L20875)
- [`image\gpu\glShadingRateSampleOrderNV`](../../docs/core_catalog/bindings/image.lm2#L30869)

<a id="family-image-processing-transfer"></a>
### Pixel layout, reading and copying

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `format`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `pname`, `param` | Pixel-store rule, such as row alignment, and its value. |
| `x`, `y`, `width`, `height` | Source framebuffer region. |
| `pixels`, `data`, `pointer`, `bufSize`, `length` | Pixel storage or buffer address and available size in bytes. Read fills the destination; PixelDataRange describes a client-memory range. |

- [`image\gpu\glCopyPixels`](../../docs/core_catalog/bindings/image.lm2#L3792)
- [`image\gpu\glPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L11716)
- [`image\gpu\glPixelStoref`](../../docs/core_catalog/bindings/image.lm2#L13855)
- [`image\gpu\glPixelStorei`](../../docs/core_catalog/bindings/image.lm2#L8865)
- [`image\gpu\glPixelStorex`](../../docs/core_catalog/bindings/image.lm2#L13860)
- [`image\gpu\glReadPixels`](../../docs/core_catalog/bindings/image.lm2#L3842)
- [`image\gpu\glReadnPixels`](../../docs/core_catalog/bindings/image.lm2#L3810)
- [`image\gpu\glReadnPixelsARB`](../../docs/core_catalog/bindings/image.lm2#L3815)
- [`image\gpu\glReadnPixelsEXT`](../../docs/core_catalog/bindings/image.lm2#L3820)
- [`image\gpu\glReadnPixelsKHR`](../../docs/core_catalog/bindings/image.lm2#L3825)

<a id="family-image-processing-transform"></a>
### Pixel transforms and zoom

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `factor`, `xfactor`, `yfactor` | Component-transfer factor or independent per-axis pixel zoom. |

- [`image\gpu\glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L3241)
- [`image\gpu\glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L21505)
- [`image\gpu\glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L21510)
- [`image\gpu\glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L19677)
- [`image\gpu\glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L21630)
- [`image\gpu\glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L17472)
- [`image\gpu\glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L21635)
- [`image\gpu\glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L26789)
- [`image\gpu\glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L26794)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
