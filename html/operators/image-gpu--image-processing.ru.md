# Обработка пикселей и свёртки

Обработка пикселей и свёртки — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-image-processing"></a>
## Обработка пикселей и свёртки

Операции обработки пикселей задают преобразование цветовых компонентов, таблицы значений и свёртки. Для свёртки отдельно задаются ядро и область данных; параметры обработки выбираются до команды, которая использует изображение.

<a id="family-image-processing-convolution"></a>
### Свёртки и фильтры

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
### Гистограммы и диапазоны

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
### Таблицы компонентов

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
### Комбинирование и частота shading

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
### Размещение, чтение и копирование пикселей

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
### Преобразования и масштаб пикселей

- `image\gpu\glFrameZoomSGIX`
- `image\gpu\glGetPixelTransformParameterfvEXT`
- `image\gpu\glGetPixelTransformParameterivEXT`
- `image\gpu\glPixelTransformParameterfEXT`
- `image\gpu\glPixelTransformParameterfvEXT`
- `image\gpu\glPixelTransformParameteriEXT`
- `image\gpu\glPixelTransformParameterivEXT`
- `image\gpu\glPixelZoom`
- `image\gpu\glPixelZoomxOES`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
