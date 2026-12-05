# Pixel processing and convolution

Pixel processing and convolution — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-image-processing"></a>
## Pixel processing and convolution

Pixel-processing operations configure component transforms, lookup tables and convolutions. A convolution has a kernel and an input region; set the processing parameters before issuing the operation that consumes the image.

<a id="family-image-processing-convolution"></a>
### Convolutions and filters

- `image\gpu\glConvolutionFilter1D`
- `image\gpu\glConvolutionFilter1DEXT`
- `image\gpu\glConvolutionFilter2D`
- `image\gpu\glConvolutionFilter2DEXT`
- `image\gpu\glConvolutionParameterf`
- `image\gpu\glConvolutionParameterfEXT`
- `image\gpu\glConvolutionParameterfv`
- `image\gpu\glConvolutionParameterfvEXT`
- `image\gpu\glConvolutionParameteri`
- `image\gpu\glConvolutionParameteriEXT`
- `image\gpu\glConvolutionParameteriv`
- `image\gpu\glConvolutionParameterivEXT`
- `image\gpu\glConvolutionParameterxOES`
- `image\gpu\glConvolutionParameterxvOES`
- `image\gpu\glCopyConvolutionFilter1D`
- `image\gpu\glCopyConvolutionFilter1DEXT`
- `image\gpu\glCopyConvolutionFilter2D`
- `image\gpu\glCopyConvolutionFilter2DEXT`
- `image\gpu\glGetConvolutionFilter`
- `image\gpu\glGetConvolutionFilterEXT`
- `image\gpu\glGetConvolutionParameterfv`
- `image\gpu\glGetConvolutionParameterfvEXT`
- `image\gpu\glGetConvolutionParameteriv`
- `image\gpu\glGetConvolutionParameterivEXT`
- `image\gpu\glGetConvolutionParameterxvOES`
- `image\gpu\glGetSeparableFilter`
- `image\gpu\glGetSeparableFilterEXT`
- `image\gpu\glGetnConvolutionFilter`
- `image\gpu\glGetnConvolutionFilterARB`
- `image\gpu\glGetnSeparableFilter`
- `image\gpu\glGetnSeparableFilterARB`
- `image\gpu\glSeparableFilter2D`
- `image\gpu\glSeparableFilter2DEXT`

<a id="family-image-processing-statistics"></a>
### Histograms and ranges

- `image\gpu\glGetHistogram`
- `image\gpu\glGetHistogramEXT`
- `image\gpu\glGetHistogramParameterfv`
- `image\gpu\glGetHistogramParameterfvEXT`
- `image\gpu\glGetHistogramParameteriv`
- `image\gpu\glGetHistogramParameterivEXT`
- `image\gpu\glGetHistogramParameterxvOES`
- `image\gpu\glGetnHistogram`
- `image\gpu\glGetnHistogramARB`
- `image\gpu\glHistogram`
- `image\gpu\glHistogramEXT`
- `image\gpu\glMinmax`
- `image\gpu\glMinmaxEXT`
- `image\gpu\glResetHistogram`
- `image\gpu\glResetHistogramEXT`
- `image\gpu\glResetMinmax`
- `image\gpu\glResetMinmaxEXT`

<a id="family-image-processing-lookup"></a>
### Component lookup tables

- `image\gpu\glGetPixelMapfv`
- `image\gpu\glGetPixelMapuiv`
- `image\gpu\glGetPixelMapusv`
- `image\gpu\glGetPixelMapxv`
- `image\gpu\glGetnPixelMapfv`
- `image\gpu\glGetnPixelMapfvARB`
- `image\gpu\glGetnPixelMapuiv`
- `image\gpu\glGetnPixelMapuivARB`
- `image\gpu\glGetnPixelMapusv`
- `image\gpu\glGetnPixelMapusvARB`
- `image\gpu\glPixelMapfv`
- `image\gpu\glPixelMapuiv`
- `image\gpu\glPixelMapusv`
- `image\gpu\glPixelMapx`
- `image\gpu\glPixelTransferf`
- `image\gpu\glPixelTransferi`
- `image\gpu\glPixelTransferxOES`

<a id="family-image-processing-combine"></a>
### Combining and shading rate

- `image\gpu\glBindShadingRateImageNV`
- `image\gpu\glCombinerInputNV`
- `image\gpu\glCombinerOutputNV`
- `image\gpu\glCombinerParameterfNV`
- `image\gpu\glCombinerParameterfvNV`
- `image\gpu\glCombinerParameteriNV`
- `image\gpu\glCombinerParameterivNV`
- `image\gpu\glCombinerStageParameterfvNV`
- `image\gpu\glFinalCombinerInputNV`
- `image\gpu\glFramebufferShadingRateEXT`
- `image\gpu\glGetCombinerInputParameterfvNV`
- `image\gpu\glGetCombinerInputParameterivNV`
- `image\gpu\glGetCombinerOutputParameterfvNV`
- `image\gpu\glGetCombinerOutputParameterivNV`
- `image\gpu\glGetCombinerStageParameterfvNV`
- `image\gpu\glGetFinalCombinerInputParameterfvNV`
- `image\gpu\glGetFinalCombinerInputParameterivNV`
- `image\gpu\glGetFragmentShadingRatesEXT`
- `image\gpu\glGetShadingRateImagePaletteNV`
- `image\gpu\glGetShadingRateSampleLocationivNV`
- `image\gpu\glShadingRateCombinerOpsEXT`
- `image\gpu\glShadingRateEXT`
- `image\gpu\glShadingRateImageBarrierNV`
- `image\gpu\glShadingRateImagePaletteNV`
- `image\gpu\glShadingRateQCOM`
- `image\gpu\glShadingRateSampleOrderCustomNV`
- `image\gpu\glShadingRateSampleOrderNV`

<a id="family-image-processing-transfer"></a>
### Pixel layout, reading and copying

- `image\gpu\glCopyPixels`
- `image\gpu\glPixelDataRangeNV`
- `image\gpu\glPixelStoref`
- `image\gpu\glPixelStorei`
- `image\gpu\glPixelStorex`
- `image\gpu\glReadPixels`
- `image\gpu\glReadnPixels`
- `image\gpu\glReadnPixelsARB`
- `image\gpu\glReadnPixelsEXT`
- `image\gpu\glReadnPixelsKHR`

<a id="family-image-processing-transform"></a>
### Pixel transforms and zoom

- `image\gpu\glFrameZoomSGIX`
- `image\gpu\glGetPixelTransformParameterfvEXT`
- `image\gpu\glGetPixelTransformParameterivEXT`
- `image\gpu\glPixelTransformParameterfEXT`
- `image\gpu\glPixelTransformParameterfvEXT`
- `image\gpu\glPixelTransformParameteriEXT`
- `image\gpu\glPixelTransformParameterivEXT`
- `image\gpu\glPixelZoom`
- `image\gpu\glPixelZoomxOES`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
