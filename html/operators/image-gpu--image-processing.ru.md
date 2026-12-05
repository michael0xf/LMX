# Обработка пикселей и свёртки

Обработка пикселей и свёртки — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-image-processing"></a>
## Обработка пикселей и свёртки

Операции обработки пикселей задают преобразование цветовых компонентов, таблицы значений и свёртки. Для свёртки отдельно задаются ядро и область данных; параметры обработки выбираются до команды, которая использует изображение.

<a id="family-image-processing-convolution"></a>
### Свёртки и фильтры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `format`, `internalformat`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `image`, `row`, `column`, `span` | Ядро двумерной свёртки либо отдельные массивы строкового/столбцового ядра. Get записывает коэффициенты в выходные массивы. |
| `width`, `height`, `x`, `y` | Размеры ядра или область framebuffer, из которой оно копируется. |
| `bufSize`, `rowBufSize`, `columnBufSize` | Ёмкости выходных массивов в байтах. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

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
### Гистограммы и диапазоны

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `format`, `internalformat`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `width` | Число столбцов гистограммы. |
| `sink`, `reset` | sink прекращает дальнейшую обработку после накопления статистики; reset очищает её после чтения. |
| `values`, `bufSize` | Выходные счётчики/минимумы/максимумы и ёмкость массива в байтах. |
| `pname`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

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
### Таблицы компонентов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `map` | Выбираемая таблица отображения компонентов. |
| `values`, `mapsize`, `size`, `bufSize` | Массив значений и число элементов; bufSize ограничивает выходной буфер в байтах. |
| `pname`, `param` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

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
### Комбинирование и частота shading

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `stage`, `portion`, `variable`, `input`, `mapping`, `componentUsage` | Этап register-combiner, RGB/alpha-часть, входная переменная, источник и способ преобразования его компонентов. |
| `abOutput`, `cdOutput`, `sumOutput`, `abDotProduct`, `cdDotProduct`, `muxSum`, `scale`, `bias` | Регистры результатов AB/CD/суммы, включение скалярного произведения/выбора и масштаб/смещение результата. |
| `rate`, `rates`, `shadingRates`, `combinerOp0`, `combinerOp1` | Частота shading и операции её сочетания с другими источниками частоты. |
| `texture`, `target`, `attachment`, `baseLayer`, `numLayers`, `texelWidth`, `texelHeight` | Текстура частоты shading, её подключение/слои и размер экранной области, обслуживаемой одним текселем. |
| `first`, `count`, `maxCount`, `index`, `entry`, `viewport`, `samples`, `locations`, `location`, `order` | Диапазон записей таблицы частот/положений, viewport, число отсчётов и порядок их обработки. |
| `pname`, `param`, `params`, `synchronize` | Выбранный параметр и значение либо запрос синхронизации изменения частоты shading. |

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
### Размещение, чтение и копирование пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `format`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `pname`, `param` | Правило pixel-store, например выравнивание строк, и его значение. |
| `x`, `y`, `width`, `height` | Область исходного framebuffer. |
| `pixels`, `data`, `pointer`, `bufSize`, `length` | Пиксельная память или адрес буфера и доступный размер в байтах. Read заполняет назначение; PixelDataRange описывает диапазон клиентской памяти. |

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
### Преобразования и масштаб пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `factor`, `xfactor`, `yfactor` | Коэффициент передачи компонента либо независимый масштаб пикселей по двум осям. |

- [`image\gpu\glFrameZoomSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71481)
- [`image\gpu\glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76210)
- [`image\gpu\glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76224)
- [`image\gpu\glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87647)
- [`image\gpu\glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87661)
- [`image\gpu\glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87675)
- [`image\gpu\glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87689)
- [`image\gpu\glPixelZoom`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87703)
- [`image\gpu\glPixelZoomxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87716)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
