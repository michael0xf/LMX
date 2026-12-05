# Запросы состояния и результатов

Запросы состояния и результатов — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L70158) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-queries"></a>
## Запросы состояния и результатов

Query хранит результат измерения GPU, например число прошедших проверку отсчётов. Начало и конец query ограничивают измеряемую работу, а запрос готовности позволяет получить результат без преждевременного ожидания. Sokol также предоставляет отдельные запросы состояния ресурсов.

Например, query видимости может сначала измерить рисование простого ограничивающего объёма. Результат 0 означает, что ни один отсчёт не прошёл проверку; пару glBeginConditionalRender и glEndConditionalRender используют для условного рисования связанной геометрии.

<a id="family-queries-conditional"></a>
### Условное рисование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id` | Query, результат которого разрешает или подавляет последующие команды рисования. |
| `mode` | Режим ожидания результата и его интерпретации. End завершает условный участок без аргументов. |

- [`image\gpu\glBeginConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L78312) — Начать условное рисование по результату query видимости.
- [`image\gpu\glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L78313) — Начать условное рисование по результату query видимости.
- [`image\gpu\glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L78314) — Начать условное рисование по результату query видимости.
- [`image\gpu\glEndConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L78898) — Завершить область условного рисования.
- [`image\gpu\glEndConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L78899) — Завершить область условного рисования.
- [`image\gpu\glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L78900) — Завершить область условного рисования.

<a id="family-queries-timestamps"></a>
### Временные метки и границы кадров

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `target` | Query и вид записываемой временной метки. BeginFrame/EndFrame расширения отмечают кадр без аргументов. |

- [`image\gpu\glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L79006)
- [`image\gpu\glQueryCounter`](../../docs/core_catalog/bindings/image.lm2#L80382) — Записать временную метку GPU в объект query.
- [`image\gpu\glQueryCounterEXT`](../../docs/core_catalog/bindings/image.lm2#L80383) — Записать временную метку GPU в объект query.

<a id="family-queries-performance"></a>
### Счётчики производительности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `monitor`, `monitors`, `queryId`, `queryHandle`, `group`, `groups`, `counter`, `counters`, `counterList` | Монитор/query, группа счётчиков и выбранные счётчики либо их массивы. |
| `n`, `numGroups`, `numCounters`, `noCounters`, `noInstances`, `counterSize`, `groupsSize`, `maxActiveCounters` | Количество объектов/счётчиков, ёмкости выходных списков и предел одновременно активных счётчиков. |
| `enable`, `flags`, `capsMask` | Включение выбранных счётчиков, флаги чтения и маска поддерживаемых возможностей. |
| `data`, `dataSize`, `size`, `bytesWritten`, `bufSize`, `buffer` | Буфер результатов, его ёмкость в байтах и фактическое число записанных байтов. |
| `counterString`, `groupString`, `queryName`, `queryNameLength`, `length`, `nextQueryId` | Названия счётчика/группы/query и ёмкость/длина строки; nextQueryId возвращает следующий query при перечислении. |
| `pname`, `marker`, `marker_p` | Свойство счётчика или маркер события, записываемый в поток измерений. |

- [`image\gpu\glBeginPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L78317)
- [`image\gpu\glBeginPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L78318)
- [`image\gpu\glCreatePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L78686)
- [`image\gpu\glDeletePerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L78740)
- [`image\gpu\glDeletePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L78741)
- [`image\gpu\glEndPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L78904)
- [`image\gpu\glEndPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L78905)
- [`image\gpu\glGenPerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L79063)
- [`image\gpu\glGetFirstPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L79168)
- [`image\gpu\glGetInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L79210)
- [`image\gpu\glGetNextPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L79292)
- [`image\gpu\glGetPerfMonitorCounterDataAMD`](../../docs/core_catalog/bindings/image.lm2#L79319)
- [`image\gpu\glGetPerfMonitorCounterInfoAMD`](../../docs/core_catalog/bindings/image.lm2#L79320)
- [`image\gpu\glGetPerfMonitorCounterStringAMD`](../../docs/core_catalog/bindings/image.lm2#L79321)
- [`image\gpu\glGetPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L79322)
- [`image\gpu\glGetPerfMonitorGroupStringAMD`](../../docs/core_catalog/bindings/image.lm2#L79323)
- [`image\gpu\glGetPerfMonitorGroupsAMD`](../../docs/core_catalog/bindings/image.lm2#L79324)
- [`image\gpu\glGetPerfQueryDataINTEL`](../../docs/core_catalog/bindings/image.lm2#L79325)
- [`image\gpu\glGetPerfQueryIdByNameINTEL`](../../docs/core_catalog/bindings/image.lm2#L79326)
- [`image\gpu\glGetPerfQueryInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L79327)
- [`image\gpu\glInstrumentsBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L79631)
- [`image\gpu\glPollInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L80161)
- [`image\gpu\glReadInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L80422)
- [`image\gpu\glSelectPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L80565)
- [`image\gpu\glStartInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L80602)
- [`image\gpu\glStopInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L80623)

<a id="family-queries-lifetime"></a>
### Создание и удаление query

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Вид измерения, закрепляемый за создаваемым query. |
| `n`, `ids`, `id`, `tagIds` | Количество и массив идентификаторов query/тегов. Создание заполняет массив, удаление читает его. |

- [`image\gpu\glCreateQueries`](../../docs/core_catalog/bindings/image.lm2#L78691)
- [`image\gpu\glDeleteOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L78738)
- [`image\gpu\glDeleteQueries`](../../docs/core_catalog/bindings/image.lm2#L78747)
- [`image\gpu\glDeleteQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L78748)
- [`image\gpu\glDeleteQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L78749)
- [`image\gpu\glDeleteQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L78750)
- [`image\gpu\glGenOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L79061)
- [`image\gpu\glGenQueries`](../../docs/core_catalog/bindings/image.lm2#L79068)
- [`image\gpu\glGenQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L79069)
- [`image\gpu\glGenQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L79070)
- [`image\gpu\glGenQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L79071)
- [`image\gpu\glIsOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L79665)
- [`image\gpu\glIsQuery`](../../docs/core_catalog/bindings/image.lm2#L79674)
- [`image\gpu\glIsQueryARB`](../../docs/core_catalog/bindings/image.lm2#L79675)
- [`image\gpu\glIsQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L79676)

<a id="family-queries-measurement"></a>
### Начало и завершение измерения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target`, `id`, `index` | Вид измерения, query для его результата и индекс потока для индексируемых измерений. End закрывает активное измерение выбранного вида. |

- [`image\gpu\glBeginOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L78316)
- [`image\gpu\glBeginQuery`](../../docs/core_catalog/bindings/image.lm2#L78319)
- [`image\gpu\glBeginQueryARB`](../../docs/core_catalog/bindings/image.lm2#L78320)
- [`image\gpu\glBeginQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L78321)
- [`image\gpu\glBeginQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L78322)
- [`image\gpu\glEndOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L78903)
- [`image\gpu\glEndQuery`](../../docs/core_catalog/bindings/image.lm2#L78906)
- [`image\gpu\glEndQueryARB`](../../docs/core_catalog/bindings/image.lm2#L78907)
- [`image\gpu\glEndQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L78908)
- [`image\gpu\glEndQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L78909)

<a id="family-queries-results"></a>
### Готовность и результат измерения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `target`, `index`, `gpu` | Query/вид измерения, индекс потока и выбираемый GPU. |
| `pname`, `params` | Выбор результата либо признака готовности и выходное место для значения. |
| `buffer`, `offset` | Буфер GPU для результата и смещение результата в байтах. |

- [`image\gpu\glGetOcclusionQueryivNV`](../../docs/core_catalog/bindings/image.lm2#L79303)
- [`image\gpu\glGetOcclusionQueryuivNV`](../../docs/core_catalog/bindings/image.lm2#L79304)
- [`image\gpu\glGetQueryBufferObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L79376)
- [`image\gpu\glGetQueryBufferObjectiv`](../../docs/core_catalog/bindings/image.lm2#L79377)
- [`image\gpu\glGetQueryBufferObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L79378)
- [`image\gpu\glGetQueryBufferObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L79379)
- [`image\gpu\glGetQueryIndexediv`](../../docs/core_catalog/bindings/image.lm2#L79380)
- [`image\gpu\glGetQueryObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L79381)
- [`image\gpu\glGetQueryObjecti64vEXT`](../../docs/core_catalog/bindings/image.lm2#L79382)
- [`image\gpu\glGetQueryObjectiv`](../../docs/core_catalog/bindings/image.lm2#L79383)
- [`image\gpu\glGetQueryObjectivARB`](../../docs/core_catalog/bindings/image.lm2#L79384)
- [`image\gpu\glGetQueryObjectivEXT`](../../docs/core_catalog/bindings/image.lm2#L79385)
- [`image\gpu\glGetQueryObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L79386)
- [`image\gpu\glGetQueryObjectui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L79387)
- [`image\gpu\glGetQueryObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L79388)
- [`image\gpu\glGetQueryObjectuivARB`](../../docs/core_catalog/bindings/image.lm2#L79389)
- [`image\gpu\glGetQueryObjectuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79390)
- [`image\gpu\glGetQueryiv`](../../docs/core_catalog/bindings/image.lm2#L79391)
- [`image\gpu\glGetQueryivARB`](../../docs/core_catalog/bindings/image.lm2#L79392)
- [`image\gpu\glGetQueryivEXT`](../../docs/core_catalog/bindings/image.lm2#L79393)
- [`image\gpu\glMulticastGetQueryObjecti64vNV`](../../docs/core_catalog/bindings/image.lm2#L79988)
- [`image\gpu\glMulticastGetQueryObjectivNV`](../../docs/core_catalog/bindings/image.lm2#L79989)
- [`image\gpu\glMulticastGetQueryObjectui64vNV`](../../docs/core_catalog/bindings/image.lm2#L79990)
- [`image\gpu\glMulticastGetQueryObjectuivNV`](../../docs/core_catalog/bindings/image.lm2#L79991)

<a id="family-queries-resource-state"></a>
### Состояние и описание ресурсов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `cb`, `fb`, `img`, `pip`, `shd`, `smp`, `view` | Буфер, framebuffer, изображение, pipeline, shader, sampler или view, состояние которого читается. |
| `desc` | Описание, для которого вычисляются значения по умолчанию. |
| `fmt`, `width`, `height`, `row_align_bytes` | Формат пикселей, размеры изображения и требуемое выравнивание строк в байтах при расчёте pitch. |

- [`image\gpu\scb_query_cmdbuf_info`](../../docs/core_catalog/bindings/image.lm2#L81567)
- [`image\gpu\scb_query_cmdbuf_state`](../../docs/core_catalog/bindings/image.lm2#L81568)
- [`image\gpu\sfb_query_framebuffer_desc`](../../docs/core_catalog/bindings/image.lm2#L81615)
- [`image\gpu\sfb_query_framebuffer_info`](../../docs/core_catalog/bindings/image.lm2#L81616)
- [`image\gpu\sfb_query_framebuffer_state`](../../docs/core_catalog/bindings/image.lm2#L81617)
- [`image\gpu\sg_d3d11_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L81662)
- [`image\gpu\sg_d3d11_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L81663)
- [`image\gpu\sg_d3d11_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L81664)
- [`image\gpu\sg_d3d11_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L81665)
- [`image\gpu\sg_d3d11_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L81666)
- [`image\gpu\sg_d3d11_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L81667)
- [`image\gpu\sg_gl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L81694)
- [`image\gpu\sg_gl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L81695)
- [`image\gpu\sg_gl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L81696)
- [`image\gpu\sg_gl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L81697)
- [`image\gpu\sg_gl_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L81698)
- [`image\gpu\sg_mtl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L81719)
- [`image\gpu\sg_mtl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L81720)
- [`image\gpu\sg_mtl_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L81721)
- [`image\gpu\sg_mtl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L81722)
- [`image\gpu\sg_mtl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L81723)
- [`image\gpu\sg_query_backend`](../../docs/core_catalog/bindings/image.lm2#L81727)
- [`image\gpu\sg_query_buffer_defaults`](../../docs/core_catalog/bindings/image.lm2#L81728)
- [`image\gpu\sg_query_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L81729)
- [`image\gpu\sg_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L81730)
- [`image\gpu\sg_query_buffer_size`](../../docs/core_catalog/bindings/image.lm2#L81731)
- [`image\gpu\sg_query_buffer_state`](../../docs/core_catalog/bindings/image.lm2#L81732)
- [`image\gpu\sg_query_buffer_usage`](../../docs/core_catalog/bindings/image.lm2#L81733)
- [`image\gpu\sg_query_desc`](../../docs/core_catalog/bindings/image.lm2#L81734)
- [`image\gpu\sg_query_features`](../../docs/core_catalog/bindings/image.lm2#L81735)
- [`image\gpu\sg_query_image_defaults`](../../docs/core_catalog/bindings/image.lm2#L81736)
- [`image\gpu\sg_query_image_desc`](../../docs/core_catalog/bindings/image.lm2#L81737)
- [`image\gpu\sg_query_image_height`](../../docs/core_catalog/bindings/image.lm2#L81738)
- [`image\gpu\sg_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L81739)
- [`image\gpu\sg_query_image_num_mipmaps`](../../docs/core_catalog/bindings/image.lm2#L81740)
- [`image\gpu\sg_query_image_num_slices`](../../docs/core_catalog/bindings/image.lm2#L81741)
- [`image\gpu\sg_query_image_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L81742)
- [`image\gpu\sg_query_image_sample_count`](../../docs/core_catalog/bindings/image.lm2#L81743)
- [`image\gpu\sg_query_image_state`](../../docs/core_catalog/bindings/image.lm2#L81744)
- [`image\gpu\sg_query_image_type`](../../docs/core_catalog/bindings/image.lm2#L81745)
- [`image\gpu\sg_query_image_usage`](../../docs/core_catalog/bindings/image.lm2#L81746)
- [`image\gpu\sg_query_image_width`](../../docs/core_catalog/bindings/image.lm2#L81747)
- [`image\gpu\sg_query_limits`](../../docs/core_catalog/bindings/image.lm2#L81748)
- [`image\gpu\sg_query_pass_state`](../../docs/core_catalog/bindings/image.lm2#L81749)
- [`image\gpu\sg_query_pipeline_defaults`](../../docs/core_catalog/bindings/image.lm2#L81750)
- [`image\gpu\sg_query_pipeline_desc`](../../docs/core_catalog/bindings/image.lm2#L81751)
- [`image\gpu\sg_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L81752)
- [`image\gpu\sg_query_pipeline_state`](../../docs/core_catalog/bindings/image.lm2#L81753)
- [`image\gpu\sg_query_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L81754)
- [`image\gpu\sg_query_row_pitch`](../../docs/core_catalog/bindings/image.lm2#L81755)
- [`image\gpu\sg_query_sampler_defaults`](../../docs/core_catalog/bindings/image.lm2#L81756)
- [`image\gpu\sg_query_sampler_desc`](../../docs/core_catalog/bindings/image.lm2#L81757)
- [`image\gpu\sg_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L81758)
- [`image\gpu\sg_query_sampler_state`](../../docs/core_catalog/bindings/image.lm2#L81759)
- [`image\gpu\sg_query_shader_defaults`](../../docs/core_catalog/bindings/image.lm2#L81760)
- [`image\gpu\sg_query_shader_desc`](../../docs/core_catalog/bindings/image.lm2#L81761)
- [`image\gpu\sg_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L81762)
- [`image\gpu\sg_query_shader_state`](../../docs/core_catalog/bindings/image.lm2#L81763)
- [`image\gpu\sg_query_stats`](../../docs/core_catalog/bindings/image.lm2#L81764)
- [`image\gpu\sg_query_surface_pitch`](../../docs/core_catalog/bindings/image.lm2#L81765)
- [`image\gpu\sg_query_view_buffer`](../../docs/core_catalog/bindings/image.lm2#L81766)
- [`image\gpu\sg_query_view_defaults`](../../docs/core_catalog/bindings/image.lm2#L81767)
- [`image\gpu\sg_query_view_desc`](../../docs/core_catalog/bindings/image.lm2#L81768)
- [`image\gpu\sg_query_view_image`](../../docs/core_catalog/bindings/image.lm2#L81769)
- [`image\gpu\sg_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L81770)
- [`image\gpu\sg_query_view_state`](../../docs/core_catalog/bindings/image.lm2#L81771)
- [`image\gpu\sg_query_view_type`](../../docs/core_catalog/bindings/image.lm2#L81772)
- [`image\gpu\sg_wgpu_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L81789)
- [`image\gpu\sg_wgpu_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L81790)
- [`image\gpu\sg_wgpu_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L81791)
- [`image\gpu\sg_wgpu_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L81792)
- [`image\gpu\sg_wgpu_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L81793)
- [`image\gpu\sg_wgpu_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L81794)

<a id="family-queries-settings"></a>
### Параметры и состояние query

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `object`, `target`, `queryType`, `pname` | Query/объект и выбранный вид измерения или свойство. |
| `param`, `buffer`, `count` | Выходное значение/массив и ёмкость массива. |
| `name`, `tagId`, `tagString` | Идентификатор/имя тега измерения и его строковое описание. |

- [`image\gpu\glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/image.lm2#L80385)
- [`image\gpu\glQueryResourceNV`](../../docs/core_catalog/bindings/image.lm2#L80386)
- [`image\gpu\glQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L80387)
- [`image\gpu\glTestObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80645)

<a id="family-queries-statistics"></a>
### Включение сбора статистики

**Аргументы**

Аргументов нет: методы включают, отключают или проверяют сбор статистики кадров в текущем контексте Sokol.

- [`image\gpu\sg_disable_stats`](../../docs/core_catalog/bindings/image.lm2#L81680)
- [`image\gpu\sg_enable_stats`](../../docs/core_catalog/bindings/image.lm2#L81686)
- [`image\gpu\sg_stats_enabled`](../../docs/core_catalog/bindings/image.lm2#L81779)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
