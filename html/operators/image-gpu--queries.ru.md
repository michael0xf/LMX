# Запросы состояния и результатов

Запросы состояния и результатов — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\glBeginConditionalRender`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61478) — Начать условное рисование по результату query видимости.
- [`image\gpu\glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61491) — Начать условное рисование по результату query видимости.
- [`image\gpu\glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61504) — Начать условное рисование по результату query видимости.
- [`image\gpu\glEndConditionalRender`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70082) — Завершить область условного рисования.
- [`image\gpu\glEndConditionalRenderNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70093) — Завершить область условного рисования.
- [`image\gpu\glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70104) — Завершить область условного рисования.

<a id="family-queries-timestamps"></a>
### Временные метки и границы кадров

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `target` | Query и вид записываемой временной метки. BeginFrame/EndFrame расширения отмечают кадр без аргументов. |

- [`image\gpu\glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71470)
- [`image\gpu\glQueryCounter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91283) — Записать временную метку GPU в объект query.
- [`image\gpu\glQueryCounterEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91296) — Записать временную метку GPU в объект query.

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

- [`image\gpu\glBeginPerfMonitorAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61539)
- [`image\gpu\glBeginPerfQueryINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61551)
- [`image\gpu\glCreatePerfQueryINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67143)
- [`image\gpu\glDeletePerfMonitorsAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67892)
- [`image\gpu\glDeletePerfQueryINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67905)
- [`image\gpu\glEndPerfMonitorAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70148)
- [`image\gpu\glEndPerfQueryINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70160)
- [`image\gpu\glGenPerfMonitorsAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72312)
- [`image\gpu\glGetFirstPerfQueryIdINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73821)
- [`image\gpu\glGetInstrumentsSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74398)
- [`image\gpu\glGetNextPerfQueryIdINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75589)
- [`image\gpu\glGetPerfMonitorCounterDataAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75992)
- [`image\gpu\glGetPerfMonitorCounterInfoAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76008)
- [`image\gpu\glGetPerfMonitorCounterStringAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76023)
- [`image\gpu\glGetPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76039)
- [`image\gpu\glGetPerfMonitorGroupStringAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76055)
- [`image\gpu\glGetPerfMonitorGroupsAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76070)
- [`image\gpu\glGetPerfQueryDataINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76084)
- [`image\gpu\glGetPerfQueryIdByNameINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76100)
- [`image\gpu\glGetPerfQueryInfoINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76113)
- [`image\gpu\glInstrumentsBufferSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80445)
- [`image\gpu\glPollInstrumentsSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87953)
- [`image\gpu\glReadInstrumentsSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91805)
- [`image\gpu\glSelectPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93811)
- [`image\gpu\glStartInstrumentsSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94334)
- [`image\gpu\glStopInstrumentsSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94649)

<a id="family-queries-lifetime"></a>
### Создание и удаление query

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Вид измерения, закрепляемый за создаваемым query. |
| `n`, `ids`, `id`, `tagIds` | Количество и массив идентификаторов query/тегов. Создание заполняет массив, удаление читает его. |

- [`image\gpu\glCreateQueries`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67202)
- [`image\gpu\glDeleteOcclusionQueriesNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67866)
- [`image\gpu\glDeleteQueries`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67981)
- [`image\gpu\glDeleteQueriesARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67994)
- [`image\gpu\glDeleteQueriesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68007)
- [`image\gpu\glDeleteQueryResourceTagNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68020)
- [`image\gpu\glGenOcclusionQueriesNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72287)
- [`image\gpu\glGenQueries`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72377)
- [`image\gpu\glGenQueriesARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72390)
- [`image\gpu\glGenQueriesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72403)
- [`image\gpu\glGenQueryResourceTagNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72416)
- [`image\gpu\glIsOcclusionQueryNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80892)
- [`image\gpu\glIsQuery`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81005)
- [`image\gpu\glIsQueryARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81017)
- [`image\gpu\glIsQueryEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81029)

<a id="family-queries-measurement"></a>
### Начало и завершение измерения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target`, `id`, `index` | Вид измерения, query для его результата и индекс потока для индексируемых измерений. End закрывает активное измерение выбранного вида. |

- [`image\gpu\glBeginOcclusionQueryNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61527)
- [`image\gpu\glBeginQuery`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61563)
- [`image\gpu\glBeginQueryARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61576)
- [`image\gpu\glBeginQueryEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61589)
- [`image\gpu\glBeginQueryIndexed`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61602)
- [`image\gpu\glEndOcclusionQueryNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70137)
- [`image\gpu\glEndQuery`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70172)
- [`image\gpu\glEndQueryARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70184)
- [`image\gpu\glEndQueryEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70196)
- [`image\gpu\glEndQueryIndexed`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70208)

<a id="family-queries-results"></a>
### Готовность и результат измерения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `target`, `index`, `gpu` | Query/вид измерения, индекс потока и выбираемый GPU. |
| `pname`, `params` | Выбор результата либо признака готовности и выходное место для значения. |
| `buffer`, `offset` | Буфер GPU для результата и смещение результата в байтах. |

- [`image\gpu\glGetOcclusionQueryivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75751)
- [`image\gpu\glGetOcclusionQueryuivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75765)
- [`image\gpu\glGetQueryBufferObjecti64v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76819)
- [`image\gpu\glGetQueryBufferObjectiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76834)
- [`image\gpu\glGetQueryBufferObjectui64v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76849)
- [`image\gpu\glGetQueryBufferObjectuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76864)
- [`image\gpu\glGetQueryIndexediv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76879)
- [`image\gpu\glGetQueryObjecti64v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76894)
- [`image\gpu\glGetQueryObjecti64vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76908)
- [`image\gpu\glGetQueryObjectiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76922)
- [`image\gpu\glGetQueryObjectivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76936)
- [`image\gpu\glGetQueryObjectivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76950)
- [`image\gpu\glGetQueryObjectui64v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76964)
- [`image\gpu\glGetQueryObjectui64vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76978)
- [`image\gpu\glGetQueryObjectuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76992)
- [`image\gpu\glGetQueryObjectuivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77006)
- [`image\gpu\glGetQueryObjectuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77020)
- [`image\gpu\glGetQueryiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77034)
- [`image\gpu\glGetQueryivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77048)
- [`image\gpu\glGetQueryivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77062)
- [`image\gpu\glMulticastGetQueryObjecti64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85461)
- [`image\gpu\glMulticastGetQueryObjectivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85476)
- [`image\gpu\glMulticastGetQueryObjectui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85491)
- [`image\gpu\glMulticastGetQueryObjectuivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85506)

<a id="family-queries-resource-state"></a>
### Состояние и описание ресурсов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `cb`, `fb`, `img`, `pip`, `shd`, `smp`, `view` | Буфер, framebuffer, изображение, pipeline, shader, sampler или view, состояние которого читается. |
| `desc` | Описание, для которого вычисляются значения по умолчанию. |
| `fmt`, `width`, `height`, `row_align_bytes` | Формат пикселей, размеры изображения и требуемое выравнивание строк в байтах при расчёте pitch. |

- [`image\gpu\scb_query_cmdbuf_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5022)
- [`image\gpu\scb_query_cmdbuf_state`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5034)
- [`image\gpu\sfb_query_framebuffer_desc`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5602)
- [`image\gpu\sfb_query_framebuffer_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5614)
- [`image\gpu\sfb_query_framebuffer_state`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5626)
- [`image\gpu\sg_d3d11_query_buffer_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6132)
- [`image\gpu\sg_d3d11_query_image_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6144)
- [`image\gpu\sg_d3d11_query_pipeline_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6156)
- [`image\gpu\sg_d3d11_query_sampler_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6168)
- [`image\gpu\sg_d3d11_query_shader_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6180)
- [`image\gpu\sg_d3d11_query_view_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6192)
- [`image\gpu\sg_gl_query_buffer_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6523)
- [`image\gpu\sg_gl_query_image_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6535)
- [`image\gpu\sg_gl_query_sampler_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6547)
- [`image\gpu\sg_gl_query_shader_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6559)
- [`image\gpu\sg_gl_query_view_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6571)
- [`image\gpu\sg_mtl_query_buffer_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6831)
- [`image\gpu\sg_mtl_query_image_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6843)
- [`image\gpu\sg_mtl_query_pipeline_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6855)
- [`image\gpu\sg_mtl_query_sampler_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6867)
- [`image\gpu\sg_mtl_query_shader_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6879)
- [`image\gpu\sg_query_backend`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6925)
- [`image\gpu\sg_query_buffer_defaults`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6936)
- [`image\gpu\sg_query_buffer_desc`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6948)
- [`image\gpu\sg_query_buffer_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6960)
- [`image\gpu\sg_query_buffer_size`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6972)
- [`image\gpu\sg_query_buffer_state`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6984)
- [`image\gpu\sg_query_buffer_usage`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6996)
- [`image\gpu\sg_query_desc`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7008)
- [`image\gpu\sg_query_features`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7019)
- [`image\gpu\sg_query_image_defaults`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7030)
- [`image\gpu\sg_query_image_desc`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7042)
- [`image\gpu\sg_query_image_height`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7054)
- [`image\gpu\sg_query_image_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7066)
- [`image\gpu\sg_query_image_num_mipmaps`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7078)
- [`image\gpu\sg_query_image_num_slices`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7090)
- [`image\gpu\sg_query_image_pixelformat`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7102)
- [`image\gpu\sg_query_image_sample_count`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7114)
- [`image\gpu\sg_query_image_state`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7126)
- [`image\gpu\sg_query_image_type`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7138)
- [`image\gpu\sg_query_image_usage`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7150)
- [`image\gpu\sg_query_image_width`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7162)
- [`image\gpu\sg_query_limits`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7174)
- [`image\gpu\sg_query_pass_state`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7185)
- [`image\gpu\sg_query_pipeline_defaults`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7196)
- [`image\gpu\sg_query_pipeline_desc`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7208)
- [`image\gpu\sg_query_pipeline_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7220)
- [`image\gpu\sg_query_pipeline_state`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7232)
- [`image\gpu\sg_query_pixelformat`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7244)
- [`image\gpu\sg_query_row_pitch`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7256)
- [`image\gpu\sg_query_sampler_defaults`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7270)
- [`image\gpu\sg_query_sampler_desc`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7282)
- [`image\gpu\sg_query_sampler_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7294)
- [`image\gpu\sg_query_sampler_state`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7306)
- [`image\gpu\sg_query_shader_defaults`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7318)
- [`image\gpu\sg_query_shader_desc`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7330)
- [`image\gpu\sg_query_shader_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7342)
- [`image\gpu\sg_query_shader_state`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7354)
- [`image\gpu\sg_query_stats`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7366)
- [`image\gpu\sg_query_surface_pitch`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7377)
- [`image\gpu\sg_query_view_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7392)
- [`image\gpu\sg_query_view_defaults`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7404)
- [`image\gpu\sg_query_view_desc`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7416)
- [`image\gpu\sg_query_view_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7428)
- [`image\gpu\sg_query_view_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7440)
- [`image\gpu\sg_query_view_state`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7452)
- [`image\gpu\sg_query_view_type`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7464)
- [`image\gpu\sg_wgpu_query_buffer_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7662)
- [`image\gpu\sg_wgpu_query_image_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7674)
- [`image\gpu\sg_wgpu_query_pipeline_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7686)
- [`image\gpu\sg_wgpu_query_sampler_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7698)
- [`image\gpu\sg_wgpu_query_shader_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7710)
- [`image\gpu\sg_wgpu_query_view_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7722)

<a id="family-queries-settings"></a>
### Параметры и состояние query

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `object`, `target`, `queryType`, `pname` | Query/объект и выбранный вид измерения или свойство. |
| `param`, `buffer`, `count` | Выходное значение/массив и ёмкость массива. |
| `name`, `tagId`, `tagString` | Идентификатор/имя тега измерения и его строковое описание. |

- [`image\gpu\glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91322)
- [`image\gpu\glQueryResourceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91337)
- [`image\gpu\glQueryResourceTagNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91352)
- [`image\gpu\glTestObjectAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94931)

<a id="family-queries-statistics"></a>
### Включение сбора статистики

**Аргументы**

Аргументов нет: методы включают, отключают или проверяют сбор статистики кадров в текущем контексте Sokol.

- [`image\gpu\sg_disable_stats`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6348)
- [`image\gpu\sg_enable_stats`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6429)
- [`image\gpu\sg_stats_enabled`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7546)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
