# Pixel processing and convolution

Pixel processing and convolution — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glConvolutionFilter1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65986)
- [`image\gpu\glConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66003)
- [`image\gpu\glConvolutionFilter2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66020)
- [`image\gpu\glConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66038)
- [`image\gpu\glConvolutionParameterf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66056)
- [`image\gpu\glConvolutionParameterfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66070)
- [`image\gpu\glConvolutionParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66084)
- [`image\gpu\glConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66098)
- [`image\gpu\glConvolutionParameteri`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66112)
- [`image\gpu\glConvolutionParameteriEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66126)
- [`image\gpu\glConvolutionParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66140)
- [`image\gpu\glConvolutionParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66154)
- [`image\gpu\glConvolutionParameterxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66168)
- [`image\gpu\glConvolutionParameterxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66182)
- [`image\gpu\glCopyConvolutionFilter1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66292)
- [`image\gpu\glCopyConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66308)
- [`image\gpu\glCopyConvolutionFilter2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66324)
- [`image\gpu\glCopyConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66341)
- [`image\gpu\glGetConvolutionFilter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73483)
- [`image\gpu\glGetConvolutionFilterEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73498)
- [`image\gpu\glGetConvolutionParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73513)
- [`image\gpu\glGetConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73527)
- [`image\gpu\glGetConvolutionParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73541)
- [`image\gpu\glGetConvolutionParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73555)
- [`image\gpu\glGetConvolutionParameterxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73569)
- [`image\gpu\glGetSeparableFilter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77244)
- [`image\gpu\glGetSeparableFilterEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77261)
- [`image\gpu\glGetnConvolutionFilter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79249)
- [`image\gpu\glGetnConvolutionFilterARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79265)
- [`image\gpu\glGetnSeparableFilter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79549)
- [`image\gpu\glGetnSeparableFilterARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79568)
- [`image\gpu\glSeparableFilter2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93855)
- [`image\gpu\glSeparableFilter2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93874)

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

- [`image\gpu\glGetHistogram`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74221)
- [`image\gpu\glGetHistogramEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74237)
- [`image\gpu\glGetHistogramParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74253)
- [`image\gpu\glGetHistogramParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74267)
- [`image\gpu\glGetHistogramParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74281)
- [`image\gpu\glGetHistogramParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74295)
- [`image\gpu\glGetHistogramParameterxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74309)
- [`image\gpu\glGetnHistogram`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79281)
- [`image\gpu\glGetnHistogramARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79298)
- [`image\gpu\glHistogram`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79968)
- [`image\gpu\glHistogramEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79983)
- [`image\gpu\glMinmax`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83075)
- [`image\gpu\glMinmaxEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83089)
- [`image\gpu\glResetHistogram`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92638)
- [`image\gpu\glResetHistogramEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92650)
- [`image\gpu\glResetMinmax`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92675)
- [`image\gpu\glResetMinmaxEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92687)

<a id="family-image-processing-lookup"></a>
### Component lookup tables

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `map` | Selected component-mapping table. |
| `values`, `mapsize`, `size`, `bufSize` | Value array and element count; bufSize bounds output storage in bytes. |
| `pname`, `param` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glGetPixelMapfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76131)
- [`image\gpu\glGetPixelMapuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76144)
- [`image\gpu\glGetPixelMapusv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76157)
- [`image\gpu\glGetPixelMapxv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76170)
- [`image\gpu\glGetnPixelMapfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79439)
- [`image\gpu\glGetnPixelMapfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79453)
- [`image\gpu\glGetnPixelMapuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79467)
- [`image\gpu\glGetnPixelMapuivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79481)
- [`image\gpu\glGetnPixelMapusv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79495)
- [`image\gpu\glGetnPixelMapusvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79509)
- [`image\gpu\glPixelMapfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87449)
- [`image\gpu\glPixelMapuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87463)
- [`image\gpu\glPixelMapusv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87477)
- [`image\gpu\glPixelMapx`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87491)
- [`image\gpu\glPixelTransferf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87608)
- [`image\gpu\glPixelTransferi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87621)
- [`image\gpu\glPixelTransferxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87634)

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

- [`image\gpu\glBindShadingRateImageNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62182)
- [`image\gpu\glCombinerInputNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65210)
- [`image\gpu\glCombinerOutputNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65227)
- [`image\gpu\glCombinerParameterfNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65248)
- [`image\gpu\glCombinerParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65261)
- [`image\gpu\glCombinerParameteriNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65274)
- [`image\gpu\glCombinerParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65287)
- [`image\gpu\glCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65300)
- [`image\gpu\glFinalCombinerInputNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70788)
- [`image\gpu\glFramebufferShadingRateEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71706)
- [`image\gpu\glGetCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73300)
- [`image\gpu\glGetCombinerInputParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73316)
- [`image\gpu\glGetCombinerOutputParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73332)
- [`image\gpu\glGetCombinerOutputParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73347)
- [`image\gpu\glGetCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73362)
- [`image\gpu\glGetFinalCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73793)
- [`image\gpu\glGetFinalCombinerInputParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73807)
- [`image\gpu\glGetFragmentShadingRatesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74049)
- [`image\gpu\glGetShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77352)
- [`image\gpu\glGetShadingRateSampleLocationivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77366)
- [`image\gpu\glShadingRateCombinerOpsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94090)
- [`image\gpu\glShadingRateEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94103)
- [`image\gpu\glShadingRateImageBarrierNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94115)
- [`image\gpu\glShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94127)
- [`image\gpu\glShadingRateQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94142)
- [`image\gpu\glShadingRateSampleOrderCustomNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94154)
- [`image\gpu\glShadingRateSampleOrderNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94168)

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

- [`image\gpu\glCopyPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66589)
- [`image\gpu\glPixelDataRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87435)
- [`image\gpu\glPixelStoref`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87505)
- [`image\gpu\glPixelStorei`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87518)
- [`image\gpu\glPixelStorex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87531)
- [`image\gpu\glReadPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91817)
- [`image\gpu\glReadnPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91835)
- [`image\gpu\glReadnPixelsARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91854)
- [`image\gpu\glReadnPixelsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91873)
- [`image\gpu\glReadnPixelsKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91892)

<a id="family-image-processing-transform"></a>
### Pixel transforms and zoom

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `factor`, `xfactor`, `yfactor` | Component-transfer factor or independent per-axis pixel zoom. |

- [`image\gpu\glFrameZoomSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71481)
- [`image\gpu\glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76210)
- [`image\gpu\glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76224)
- [`image\gpu\glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87647)
- [`image\gpu\glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87661)
- [`image\gpu\glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87675)
- [`image\gpu\glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87689)
- [`image\gpu\glPixelZoom`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87703)
- [`image\gpu\glPixelZoomxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87716)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
