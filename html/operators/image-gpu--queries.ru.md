# Запросы состояния и результатов

Запросы состояния и результатов — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L62738) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\glBeginConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L30030) — Начать условное рисование по результату query видимости.
- [`image\gpu\glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L30035) — Начать условное рисование по результату query видимости.
- [`image\gpu\glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L29938) — Начать условное рисование по результату query видимости.
- [`image\gpu\glEndConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L24632) — Завершить область условного рисования.
- [`image\gpu\glEndConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L24637) — Завершить область условного рисования.
- [`image\gpu\glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L24642) — Завершить область условного рисования.

<a id="family-queries-timestamps"></a>
### Временные метки и границы кадров

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `target` | Query и вид записываемой временной метки. BeginFrame/EndFrame расширения отмечают кадр без аргументов. |

- [`image\gpu\glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L24712)
- [`image\gpu\glQueryCounter`](../../docs/core_catalog/bindings/image.lm2#L30046) — Записать временную метку GPU в объект query.
- [`image\gpu\glQueryCounterEXT`](../../docs/core_catalog/bindings/image.lm2#L30051) — Записать временную метку GPU в объект query.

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

- [`image\gpu\glBeginPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L30588)
- [`image\gpu\glBeginPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L31195)
- [`image\gpu\glCreatePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L16306)
- [`image\gpu\glDeletePerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L4950)
- [`image\gpu\glDeletePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L31200)
- [`image\gpu\glEndPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L30593)
- [`image\gpu\glEndPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L31205)
- [`image\gpu\glGenPerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L4955)
- [`image\gpu\glGetFirstPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L27650)
- [`image\gpu\glGetInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L24752)
- [`image\gpu\glGetNextPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L16295)
- [`image\gpu\glGetPerfMonitorCounterDataAMD`](../../docs/core_catalog/bindings/image.lm2#L18770)
- [`image\gpu\glGetPerfMonitorCounterInfoAMD`](../../docs/core_catalog/bindings/image.lm2#L23417)
- [`image\gpu\glGetPerfMonitorCounterStringAMD`](../../docs/core_catalog/bindings/image.lm2#L18737)
- [`image\gpu\glGetPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L16920)
- [`image\gpu\glGetPerfMonitorGroupStringAMD`](../../docs/core_catalog/bindings/image.lm2#L12110)
- [`image\gpu\glGetPerfMonitorGroupsAMD`](../../docs/core_catalog/bindings/image.lm2#L7389)
- [`image\gpu\glGetPerfQueryDataINTEL`](../../docs/core_catalog/bindings/image.lm2#L18812)
- [`image\gpu\glGetPerfQueryIdByNameINTEL`](../../docs/core_catalog/bindings/image.lm2#L27661)
- [`image\gpu\glGetPerfQueryInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L22049)
- [`image\gpu\glInstrumentsBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L5209)
- [`image\gpu\glPollInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L27559)
- [`image\gpu\glReadInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L3388)
- [`image\gpu\glSelectPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L17125)
- [`image\gpu\glStartInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L24862)
- [`image\gpu\glStopInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L3393)

<a id="family-queries-lifetime"></a>
### Создание и удаление query

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Вид измерения, закрепляемый за создаваемым query. |
| `n`, `ids`, `id`, `tagIds` | Количество и массив идентификаторов query/тегов. Создание заполняет массив, удаление читает его. |

- [`image\gpu\glCreateQueries`](../../docs/core_catalog/bindings/image.lm2#L11757)
- [`image\gpu\glDeleteOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L4852)
- [`image\gpu\glDeleteQueries`](../../docs/core_catalog/bindings/image.lm2#L4857)
- [`image\gpu\glDeleteQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L4862)
- [`image\gpu\glDeleteQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L4867)
- [`image\gpu\glDeleteQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L5118)
- [`image\gpu\glGenOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L4882)
- [`image\gpu\glGenQueries`](../../docs/core_catalog/bindings/image.lm2#L4887)
- [`image\gpu\glGenQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L4892)
- [`image\gpu\glGenQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L4897)
- [`image\gpu\glGenQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L5123)
- [`image\gpu\glIsOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L29978)
- [`image\gpu\glIsQuery`](../../docs/core_catalog/bindings/image.lm2#L29988)
- [`image\gpu\glIsQueryARB`](../../docs/core_catalog/bindings/image.lm2#L29993)
- [`image\gpu\glIsQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L29998)

<a id="family-queries-measurement"></a>
### Начало и завершение измерения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target`, `id`, `index` | Вид измерения, query для его результата и индекс потока для индексируемых измерений. End закрывает активное измерение выбранного вида. |

- [`image\gpu\glBeginOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L29943)
- [`image\gpu\glBeginQuery`](../../docs/core_catalog/bindings/image.lm2#L31740)
- [`image\gpu\glBeginQueryARB`](../../docs/core_catalog/bindings/image.lm2#L31745)
- [`image\gpu\glBeginQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L31750)
- [`image\gpu\glBeginQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L31898)
- [`image\gpu\glEndOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L24657)
- [`image\gpu\glEndQuery`](../../docs/core_catalog/bindings/image.lm2#L31544)
- [`image\gpu\glEndQueryARB`](../../docs/core_catalog/bindings/image.lm2#L31549)
- [`image\gpu\glEndQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L31554)
- [`image\gpu\glEndQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L31839)

<a id="family-queries-results"></a>
### Готовность и результат измерения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `target`, `index`, `gpu` | Query/вид измерения, индекс потока и выбираемый GPU. |
| `pname`, `params` | Выбор результата либо признака готовности и выходное место для значения. |
| `buffer`, `offset` | Буфер GPU для результата и смещение результата в байтах. |

- [`image\gpu\glGetOcclusionQueryivNV`](../../docs/core_catalog/bindings/image.lm2#L20234)
- [`image\gpu\glGetOcclusionQueryuivNV`](../../docs/core_catalog/bindings/image.lm2#L20239)
- [`image\gpu\glGetQueryBufferObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L23066)
- [`image\gpu\glGetQueryBufferObjectiv`](../../docs/core_catalog/bindings/image.lm2#L23071)
- [`image\gpu\glGetQueryBufferObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L23076)
- [`image\gpu\glGetQueryBufferObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L23081)
- [`image\gpu\glGetQueryIndexediv`](../../docs/core_catalog/bindings/image.lm2#L23744)
- [`image\gpu\glGetQueryObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L20249)
- [`image\gpu\glGetQueryObjecti64vEXT`](../../docs/core_catalog/bindings/image.lm2#L20254)
- [`image\gpu\glGetQueryObjectiv`](../../docs/core_catalog/bindings/image.lm2#L20259)
- [`image\gpu\glGetQueryObjectivARB`](../../docs/core_catalog/bindings/image.lm2#L20264)
- [`image\gpu\glGetQueryObjectivEXT`](../../docs/core_catalog/bindings/image.lm2#L20269)
- [`image\gpu\glGetQueryObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L20274)
- [`image\gpu\glGetQueryObjectui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L20279)
- [`image\gpu\glGetQueryObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L20284)
- [`image\gpu\glGetQueryObjectuivARB`](../../docs/core_catalog/bindings/image.lm2#L20289)
- [`image\gpu\glGetQueryObjectuivEXT`](../../docs/core_catalog/bindings/image.lm2#L20294)
- [`image\gpu\glGetQueryiv`](../../docs/core_catalog/bindings/image.lm2#L21520)
- [`image\gpu\glGetQueryivARB`](../../docs/core_catalog/bindings/image.lm2#L21525)
- [`image\gpu\glGetQueryivEXT`](../../docs/core_catalog/bindings/image.lm2#L21530)
- [`image\gpu\glMulticastGetQueryObjecti64vNV`](../../docs/core_catalog/bindings/image.lm2#L23389)
- [`image\gpu\glMulticastGetQueryObjectivNV`](../../docs/core_catalog/bindings/image.lm2#L23394)
- [`image\gpu\glMulticastGetQueryObjectui64vNV`](../../docs/core_catalog/bindings/image.lm2#L23399)
- [`image\gpu\glMulticastGetQueryObjectuivNV`](../../docs/core_catalog/bindings/image.lm2#L23404)

<a id="family-queries-resource-state"></a>
### Состояние и описание ресурсов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `cb`, `fb`, `img`, `pip`, `shd`, `smp`, `view` | Буфер, framebuffer, изображение, pipeline, shader, sampler или view, состояние которого читается. |
| `desc` | Описание, для которого вычисляются значения по умолчанию. |
| `fmt`, `width`, `height`, `row_align_bytes` | Формат пикселей, размеры изображения и требуемое выравнивание строк в байтах при расчёте pitch. |

- [`image\gpu\scb_query_cmdbuf_info`](../../docs/core_catalog/bindings/image.lm2#L64799)
- [`image\gpu\scb_query_cmdbuf_state`](../../docs/core_catalog/bindings/image.lm2#L64804)
- [`image\gpu\sfb_query_framebuffer_desc`](../../docs/core_catalog/bindings/image.lm2#L64895)
- [`image\gpu\sfb_query_framebuffer_info`](../../docs/core_catalog/bindings/image.lm2#L64900)
- [`image\gpu\sfb_query_framebuffer_state`](../../docs/core_catalog/bindings/image.lm2#L64905)
- [`image\gpu\sg_d3d11_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L64719)
- [`image\gpu\sg_d3d11_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L64971)
- [`image\gpu\sg_d3d11_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L65096)
- [`image\gpu\sg_d3d11_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L65221)
- [`image\gpu\sg_d3d11_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L65161)
- [`image\gpu\sg_d3d11_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L65292)
- [`image\gpu\sg_gl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L64739)
- [`image\gpu\sg_gl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L64991)
- [`image\gpu\sg_gl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L65241)
- [`image\gpu\sg_gl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L65181)
- [`image\gpu\sg_gl_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L65312)
- [`image\gpu\sg_mtl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L64744)
- [`image\gpu\sg_mtl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L64996)
- [`image\gpu\sg_mtl_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L65116)
- [`image\gpu\sg_mtl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L65246)
- [`image\gpu\sg_mtl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L65186)
- [`image\gpu\sg_query_backend`](../../docs/core_catalog/bindings/image.lm2#L64452)
- [`image\gpu\sg_query_buffer_defaults`](../../docs/core_catalog/bindings/image.lm2#L65473)
- [`image\gpu\sg_query_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L64749)
- [`image\gpu\sg_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L64754)
- [`image\gpu\sg_query_buffer_size`](../../docs/core_catalog/bindings/image.lm2#L64759)
- [`image\gpu\sg_query_buffer_state`](../../docs/core_catalog/bindings/image.lm2#L64764)
- [`image\gpu\sg_query_buffer_usage`](../../docs/core_catalog/bindings/image.lm2#L64769)
- [`image\gpu\sg_query_desc`](../../docs/core_catalog/bindings/image.lm2#L64457)
- [`image\gpu\sg_query_features`](../../docs/core_catalog/bindings/image.lm2#L64462)
- [`image\gpu\sg_query_image_defaults`](../../docs/core_catalog/bindings/image.lm2#L65478)
- [`image\gpu\sg_query_image_desc`](../../docs/core_catalog/bindings/image.lm2#L65001)
- [`image\gpu\sg_query_image_height`](../../docs/core_catalog/bindings/image.lm2#L65006)
- [`image\gpu\sg_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L65011)
- [`image\gpu\sg_query_image_num_mipmaps`](../../docs/core_catalog/bindings/image.lm2#L65016)
- [`image\gpu\sg_query_image_num_slices`](../../docs/core_catalog/bindings/image.lm2#L65021)
- [`image\gpu\sg_query_image_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L65026)
- [`image\gpu\sg_query_image_sample_count`](../../docs/core_catalog/bindings/image.lm2#L65031)
- [`image\gpu\sg_query_image_state`](../../docs/core_catalog/bindings/image.lm2#L65036)
- [`image\gpu\sg_query_image_type`](../../docs/core_catalog/bindings/image.lm2#L65041)
- [`image\gpu\sg_query_image_usage`](../../docs/core_catalog/bindings/image.lm2#L65046)
- [`image\gpu\sg_query_image_width`](../../docs/core_catalog/bindings/image.lm2#L65051)
- [`image\gpu\sg_query_limits`](../../docs/core_catalog/bindings/image.lm2#L64467)
- [`image\gpu\sg_query_pass_state`](../../docs/core_catalog/bindings/image.lm2#L64472)
- [`image\gpu\sg_query_pipeline_defaults`](../../docs/core_catalog/bindings/image.lm2#L65483)
- [`image\gpu\sg_query_pipeline_desc`](../../docs/core_catalog/bindings/image.lm2#L65121)
- [`image\gpu\sg_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L65126)
- [`image\gpu\sg_query_pipeline_state`](../../docs/core_catalog/bindings/image.lm2#L65131)
- [`image\gpu\sg_query_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L64920)
- [`image\gpu\sg_query_row_pitch`](../../docs/core_catalog/bindings/image.lm2#L63666)
- [`image\gpu\sg_query_sampler_defaults`](../../docs/core_catalog/bindings/image.lm2#L65488)
- [`image\gpu\sg_query_sampler_desc`](../../docs/core_catalog/bindings/image.lm2#L65251)
- [`image\gpu\sg_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L65256)
- [`image\gpu\sg_query_sampler_state`](../../docs/core_catalog/bindings/image.lm2#L65261)
- [`image\gpu\sg_query_shader_defaults`](../../docs/core_catalog/bindings/image.lm2#L65493)
- [`image\gpu\sg_query_shader_desc`](../../docs/core_catalog/bindings/image.lm2#L65191)
- [`image\gpu\sg_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L65196)
- [`image\gpu\sg_query_shader_state`](../../docs/core_catalog/bindings/image.lm2#L65201)
- [`image\gpu\sg_query_stats`](../../docs/core_catalog/bindings/image.lm2#L64477)
- [`image\gpu\sg_query_surface_pitch`](../../docs/core_catalog/bindings/image.lm2#L63706)
- [`image\gpu\sg_query_view_buffer`](../../docs/core_catalog/bindings/image.lm2#L65317)
- [`image\gpu\sg_query_view_defaults`](../../docs/core_catalog/bindings/image.lm2#L65498)
- [`image\gpu\sg_query_view_desc`](../../docs/core_catalog/bindings/image.lm2#L65322)
- [`image\gpu\sg_query_view_image`](../../docs/core_catalog/bindings/image.lm2#L65327)
- [`image\gpu\sg_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L65332)
- [`image\gpu\sg_query_view_state`](../../docs/core_catalog/bindings/image.lm2#L65337)
- [`image\gpu\sg_query_view_type`](../../docs/core_catalog/bindings/image.lm2#L65342)
- [`image\gpu\sg_wgpu_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L64784)
- [`image\gpu\sg_wgpu_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L65066)
- [`image\gpu\sg_wgpu_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L65141)
- [`image\gpu\sg_wgpu_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L65271)
- [`image\gpu\sg_wgpu_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L65211)
- [`image\gpu\sg_wgpu_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L65352)

<a id="family-queries-settings"></a>
### Параметры и состояние query

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `object`, `target`, `queryType`, `pname` | Query/объект и выбранный вид измерения или свойство. |
| `param`, `buffer`, `count` | Выходное значение/массив и ёмкость массива. |
| `name`, `tagId`, `tagString` | Идентификатор/имя тега измерения и его строковое описание. |

- [`image\gpu\glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/image.lm2#L31778)
- [`image\gpu\glQueryResourceNV`](../../docs/core_catalog/bindings/image.lm2#L13217)
- [`image\gpu\glQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L5303)
- [`image\gpu\glTestObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30689)

<a id="family-queries-statistics"></a>
### Включение сбора статистики

**Аргументы**

Аргументов нет: методы включают, отключают или проверяют сбор статистики кадров в текущем контексте Sokol.

- [`image\gpu\sg_disable_stats`](../../docs/core_catalog/bindings/image.lm2#L64407)
- [`image\gpu\sg_enable_stats`](../../docs/core_catalog/bindings/image.lm2#L64412)
- [`image\gpu\sg_stats_enabled`](../../docs/core_catalog/bindings/image.lm2#L64492)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
