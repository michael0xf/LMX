# Pixel processing and convolution

Pixel processing and convolution — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L78618)
- [`image\gpu\glConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78619)
- [`image\gpu\glConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L78620)
- [`image\gpu\glConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78621)
- [`image\gpu\glConvolutionParameterf`](../../docs/core_catalog/bindings/image.lm2#L78622)
- [`image\gpu\glConvolutionParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L78623)
- [`image\gpu\glConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L78624)
- [`image\gpu\glConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L78625)
- [`image\gpu\glConvolutionParameteri`](../../docs/core_catalog/bindings/image.lm2#L78626)
- [`image\gpu\glConvolutionParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L78627)
- [`image\gpu\glConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L78628)
- [`image\gpu\glConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L78629)
- [`image\gpu\glConvolutionParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L78630)
- [`image\gpu\glConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L78631)
- [`image\gpu\glCopyConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L78638)
- [`image\gpu\glCopyConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78639)
- [`image\gpu\glCopyConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L78640)
- [`image\gpu\glCopyConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78641)
- [`image\gpu\glGetConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L79145)
- [`image\gpu\glGetConvolutionFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L79146)
- [`image\gpu\glGetConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79147)
- [`image\gpu\glGetConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79148)
- [`image\gpu\glGetConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79149)
- [`image\gpu\glGetConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79150)
- [`image\gpu\glGetConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L79151)
- [`image\gpu\glGetSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L79406)
- [`image\gpu\glGetSeparableFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L79407)
- [`image\gpu\glGetnConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L79546)
- [`image\gpu\glGetnConvolutionFilterARB`](../../docs/core_catalog/bindings/image.lm2#L79547)
- [`image\gpu\glGetnSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L79566)
- [`image\gpu\glGetnSeparableFilterARB`](../../docs/core_catalog/bindings/image.lm2#L79567)
- [`image\gpu\glSeparableFilter2D`](../../docs/core_catalog/bindings/image.lm2#L80568)
- [`image\gpu\glSeparableFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L80569)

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

- [`image\gpu\glGetHistogram`](../../docs/core_catalog/bindings/image.lm2#L79198)
- [`image\gpu\glGetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L79199)
- [`image\gpu\glGetHistogramParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79200)
- [`image\gpu\glGetHistogramParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79201)
- [`image\gpu\glGetHistogramParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79202)
- [`image\gpu\glGetHistogramParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79203)
- [`image\gpu\glGetHistogramParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L79204)
- [`image\gpu\glGetnHistogram`](../../docs/core_catalog/bindings/image.lm2#L79548)
- [`image\gpu\glGetnHistogramARB`](../../docs/core_catalog/bindings/image.lm2#L79549)
- [`image\gpu\glHistogram`](../../docs/core_catalog/bindings/image.lm2#L79595)
- [`image\gpu\glHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L79596)
- [`image\gpu\glMinmax`](../../docs/core_catalog/bindings/image.lm2#L79825)
- [`image\gpu\glMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L79826)
- [`image\gpu\glResetHistogram`](../../docs/core_catalog/bindings/image.lm2#L80477)
- [`image\gpu\glResetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L80478)
- [`image\gpu\glResetMinmax`](../../docs/core_catalog/bindings/image.lm2#L80480)
- [`image\gpu\glResetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L80481)

<a id="family-image-processing-lookup"></a>
### Component lookup tables

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `map` | Selected component-mapping table. |
| `values`, `mapsize`, `size`, `bufSize` | Value array and element count; bufSize bounds output storage in bytes. |
| `pname`, `param` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glGetPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L79328)
- [`image\gpu\glGetPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L79329)
- [`image\gpu\glGetPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L79330)
- [`image\gpu\glGetPixelMapxv`](../../docs/core_catalog/bindings/image.lm2#L79331)
- [`image\gpu\glGetnPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L79558)
- [`image\gpu\glGetnPixelMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L79559)
- [`image\gpu\glGetnPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L79560)
- [`image\gpu\glGetnPixelMapuivARB`](../../docs/core_catalog/bindings/image.lm2#L79561)
- [`image\gpu\glGetnPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L79562)
- [`image\gpu\glGetnPixelMapusvARB`](../../docs/core_catalog/bindings/image.lm2#L79563)
- [`image\gpu\glPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L80123)
- [`image\gpu\glPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L80124)
- [`image\gpu\glPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L80125)
- [`image\gpu\glPixelMapx`](../../docs/core_catalog/bindings/image.lm2#L80126)
- [`image\gpu\glPixelTransferf`](../../docs/core_catalog/bindings/image.lm2#L80135)
- [`image\gpu\glPixelTransferi`](../../docs/core_catalog/bindings/image.lm2#L80136)
- [`image\gpu\glPixelTransferxOES`](../../docs/core_catalog/bindings/image.lm2#L80137)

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

- [`image\gpu\glBindShadingRateImageNV`](../../docs/core_catalog/bindings/image.lm2#L78364)
- [`image\gpu\glCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L78575)
- [`image\gpu\glCombinerOutputNV`](../../docs/core_catalog/bindings/image.lm2#L78576)
- [`image\gpu\glCombinerParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L78577)
- [`image\gpu\glCombinerParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L78578)
- [`image\gpu\glCombinerParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L78579)
- [`image\gpu\glCombinerParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L78580)
- [`image\gpu\glCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L78581)
- [`image\gpu\glFinalCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L78953)
- [`image\gpu\glFramebufferShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L79023)
- [`image\gpu\glGetCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79133)
- [`image\gpu\glGetCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L79134)
- [`image\gpu\glGetCombinerOutputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79135)
- [`image\gpu\glGetCombinerOutputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L79136)
- [`image\gpu\glGetCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79137)
- [`image\gpu\glGetFinalCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79166)
- [`image\gpu\glGetFinalCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L79167)
- [`image\gpu\glGetFragmentShadingRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L79185)
- [`image\gpu\glGetShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L79413)
- [`image\gpu\glGetShadingRateSampleLocationivNV`](../../docs/core_catalog/bindings/image.lm2#L79414)
- [`image\gpu\glShadingRateCombinerOpsEXT`](../../docs/core_catalog/bindings/image.lm2#L80584)
- [`image\gpu\glShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L80585)
- [`image\gpu\glShadingRateImageBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L80586)
- [`image\gpu\glShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L80587)
- [`image\gpu\glShadingRateQCOM`](../../docs/core_catalog/bindings/image.lm2#L80588)
- [`image\gpu\glShadingRateSampleOrderCustomNV`](../../docs/core_catalog/bindings/image.lm2#L80589)
- [`image\gpu\glShadingRateSampleOrderNV`](../../docs/core_catalog/bindings/image.lm2#L80590)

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

- [`image\gpu\glCopyPixels`](../../docs/core_catalog/bindings/image.lm2#L78653)
- [`image\gpu\glPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L80122)
- [`image\gpu\glPixelStoref`](../../docs/core_catalog/bindings/image.lm2#L80127)
- [`image\gpu\glPixelStorei`](../../docs/core_catalog/bindings/image.lm2#L80128)
- [`image\gpu\glPixelStorex`](../../docs/core_catalog/bindings/image.lm2#L80129)
- [`image\gpu\glReadPixels`](../../docs/core_catalog/bindings/image.lm2#L80423)
- [`image\gpu\glReadnPixels`](../../docs/core_catalog/bindings/image.lm2#L80424)
- [`image\gpu\glReadnPixelsARB`](../../docs/core_catalog/bindings/image.lm2#L80425)
- [`image\gpu\glReadnPixelsEXT`](../../docs/core_catalog/bindings/image.lm2#L80426)
- [`image\gpu\glReadnPixelsKHR`](../../docs/core_catalog/bindings/image.lm2#L80427)

<a id="family-image-processing-transform"></a>
### Pixel transforms and zoom

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `factor`, `xfactor`, `yfactor` | Component-transfer factor or independent per-axis pixel zoom. |

- [`image\gpu\glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L79007)
- [`image\gpu\glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79334)
- [`image\gpu\glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79335)
- [`image\gpu\glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L80138)
- [`image\gpu\glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L80139)
- [`image\gpu\glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L80140)
- [`image\gpu\glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L80141)
- [`image\gpu\glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L80142)
- [`image\gpu\glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L80143)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
