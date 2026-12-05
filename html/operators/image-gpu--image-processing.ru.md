# Обработка пикселей и свёртки

Обработка пикселей и свёртки — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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
### Таблицы компонентов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `map` | Выбираемая таблица отображения компонентов. |
| `values`, `mapsize`, `size`, `bufSize` | Массив значений и число элементов; bufSize ограничивает выходной буфер в байтах. |
| `pname`, `param` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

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
### Размещение, чтение и копирование пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `format`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `pname`, `param` | Правило pixel-store, например выравнивание строк, и его значение. |
| `x`, `y`, `width`, `height` | Область исходного framebuffer. |
| `pixels`, `data`, `pointer`, `bufSize`, `length` | Пиксельная память или адрес буфера и доступный размер в байтах. Read заполняет назначение; PixelDataRange описывает диапазон клиентской памяти. |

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
### Преобразования и масштаб пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `factor`, `xfactor`, `yfactor` | Коэффициент передачи компонента либо независимый масштаб пикселей по двум осям. |

- [`image\gpu\glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L3241)
- [`image\gpu\glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L21505)
- [`image\gpu\glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L21510)
- [`image\gpu\glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L19677)
- [`image\gpu\glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L21630)
- [`image\gpu\glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L17472)
- [`image\gpu\glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L21635)
- [`image\gpu\glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L26789)
- [`image\gpu\glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L26794)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
