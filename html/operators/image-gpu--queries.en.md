# State and result queries

State and result queries — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-queries"></a>
## State and result queries

A query holds a GPU measurement, such as the number of passing samples. Begin and end delimit the measured work; availability checks let the caller retrieve it when ready. Sokol also provides separate resource-state queries.

For example, a visibility query can measure a simple bounding volume first. A result of 0 means that no samples passed; glBeginConditionalRender and glEndConditionalRender delimit conditional rendering of the associated geometry.

<a id="family-queries-conditional"></a>
### Conditional rendering

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id` | Query whose result allows or suppresses subsequent draw commands. |
| `mode` | Result-wait and interpretation mode. End closes the conditional region without arguments. |

- [`image\gpu\glBeginConditionalRender`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61478) — Begin conditional rendering from a visibility-query result.
- [`image\gpu\glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61491) — Begin conditional rendering from a visibility-query result.
- [`image\gpu\glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61504) — Begin conditional rendering from a visibility-query result.
- [`image\gpu\glEndConditionalRender`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70082) — End the conditional-rendering region.
- [`image\gpu\glEndConditionalRenderNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70093) — End the conditional-rendering region.
- [`image\gpu\glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70104) — End the conditional-rendering region.

<a id="family-queries-timestamps"></a>
### Timestamps and frame boundaries

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `target` | Query and timestamp kind. Extension BeginFrame/EndFrame marks a frame without arguments. |

- [`image\gpu\glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71470)
- [`image\gpu\glQueryCounter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91283) — Record a GPU timestamp in a query object.
- [`image\gpu\glQueryCounterEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91296) — Record a GPU timestamp in a query object.

<a id="family-queries-performance"></a>
### Performance counters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `monitor`, `monitors`, `queryId`, `queryHandle`, `group`, `groups`, `counter`, `counters`, `counterList` | Monitor/query, counter group and selected counters or arrays. |
| `n`, `numGroups`, `numCounters`, `noCounters`, `noInstances`, `counterSize`, `groupsSize`, `maxActiveCounters` | Object/counter counts, output-list capacities and maximum simultaneously active counters. |
| `enable`, `flags`, `capsMask` | Counter enable, read flags and supported-capability mask. |
| `data`, `dataSize`, `size`, `bytesWritten`, `bufSize`, `buffer` | Result buffer, byte capacity and number of bytes written. |
| `counterString`, `groupString`, `queryName`, `queryNameLength`, `length`, `nextQueryId` | Counter/group/query names and string capacity/length; nextQueryId returns the next query during enumeration. |
| `pname`, `marker`, `marker_p` | Counter property or event marker inserted into the measurement stream. |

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
### Query creation and deletion

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Measurement kind assigned to a created query. |
| `n`, `ids`, `id`, `tagIds` | Query/tag count and ID array. Creation fills the array; deletion reads it. |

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
### Beginning and ending a measurement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target`, `id`, `index` | Measurement kind, result query and stream index for indexed measurements. End closes the active measurement of that kind. |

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
### Measurement availability and results

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `target`, `index`, `gpu` | Query/measurement kind, stream index and selected GPU. |
| `pname`, `params` | Result or availability selector and output value storage. |
| `buffer`, `offset` | GPU result buffer and byte offset. |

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
### Resource state and descriptions

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `cb`, `fb`, `img`, `pip`, `shd`, `smp`, `view` | Buffer, framebuffer, image, pipeline, shader, sampler or view whose state is queried. |
| `desc` | Description whose default values are calculated. |
| `fmt`, `width`, `height`, `row_align_bytes` | Pixel format, image dimensions and row-byte alignment for pitch calculation. |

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
### Query parameters and state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `object`, `target`, `queryType`, `pname` | Query/object and selected measurement kind or property. |
| `param`, `buffer`, `count` | Output value/array and array capacity. |
| `name`, `tagId`, `tagString` | Measurement tag ID/name and text description. |

- [`image\gpu\glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91322)
- [`image\gpu\glQueryResourceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91337)
- [`image\gpu\glQueryResourceTagNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91352)
- [`image\gpu\glTestObjectAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94931)

<a id="family-queries-statistics"></a>
### Enabling statistics collection

**Arguments**

No arguments: these methods enable, disable or query frame-statistics collection in the current Sokol context.

- [`image\gpu\sg_disable_stats`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6348)
- [`image\gpu\sg_enable_stats`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6429)
- [`image\gpu\sg_stats_enabled`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7546)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
