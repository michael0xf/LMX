# Обработка пикселей и свёртки

Обработка пикселей и свёртки — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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
### Таблицы компонентов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `map` | Выбираемая таблица отображения компонентов. |
| `values`, `mapsize`, `size`, `bufSize` | Массив значений и число элементов; bufSize ограничивает выходной буфер в байтах. |
| `pname`, `param` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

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
### Размещение, чтение и копирование пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `format`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `pname`, `param` | Правило pixel-store, например выравнивание строк, и его значение. |
| `x`, `y`, `width`, `height` | Область исходного framebuffer. |
| `pixels`, `data`, `pointer`, `bufSize`, `length` | Пиксельная память или адрес буфера и доступный размер в байтах. Read заполняет назначение; PixelDataRange описывает диапазон клиентской памяти. |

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
### Преобразования и масштаб пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `factor`, `xfactor`, `yfactor` | Коэффициент передачи компонента либо независимый масштаб пикселей по двум осям. |

- [`image\gpu\glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L79007)
- [`image\gpu\glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79334)
- [`image\gpu\glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79335)
- [`image\gpu\glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L80138)
- [`image\gpu\glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L80139)
- [`image\gpu\glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L80140)
- [`image\gpu\glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L80141)
- [`image\gpu\glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L80142)
- [`image\gpu\glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L80143)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
