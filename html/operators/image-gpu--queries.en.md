# State and result queries

State and result queries — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70158) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glBeginConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L78312) — Begin conditional rendering from a visibility-query result.
- [`image\gpu\glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L78313) — Begin conditional rendering from a visibility-query result.
- [`image\gpu\glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L78314) — Begin conditional rendering from a visibility-query result.
- [`image\gpu\glEndConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L78898) — End the conditional-rendering region.
- [`image\gpu\glEndConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L78899) — End the conditional-rendering region.
- [`image\gpu\glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L78900) — End the conditional-rendering region.

<a id="family-queries-timestamps"></a>
### Timestamps and frame boundaries

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `target` | Query and timestamp kind. Extension BeginFrame/EndFrame marks a frame without arguments. |

- [`image\gpu\glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L79006)
- [`image\gpu\glQueryCounter`](../../docs/core_catalog/bindings/image.lm2#L80382) — Record a GPU timestamp in a query object.
- [`image\gpu\glQueryCounterEXT`](../../docs/core_catalog/bindings/image.lm2#L80383) — Record a GPU timestamp in a query object.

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
### Query creation and deletion

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Measurement kind assigned to a created query. |
| `n`, `ids`, `id`, `tagIds` | Query/tag count and ID array. Creation fills the array; deletion reads it. |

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
### Beginning and ending a measurement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target`, `id`, `index` | Measurement kind, result query and stream index for indexed measurements. End closes the active measurement of that kind. |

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
### Measurement availability and results

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `target`, `index`, `gpu` | Query/measurement kind, stream index and selected GPU. |
| `pname`, `params` | Result or availability selector and output value storage. |
| `buffer`, `offset` | GPU result buffer and byte offset. |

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
### Resource state and descriptions

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `cb`, `fb`, `img`, `pip`, `shd`, `smp`, `view` | Buffer, framebuffer, image, pipeline, shader, sampler or view whose state is queried. |
| `desc` | Description whose default values are calculated. |
| `fmt`, `width`, `height`, `row_align_bytes` | Pixel format, image dimensions and row-byte alignment for pitch calculation. |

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
### Query parameters and state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `object`, `target`, `queryType`, `pname` | Query/object and selected measurement kind or property. |
| `param`, `buffer`, `count` | Output value/array and array capacity. |
| `name`, `tagId`, `tagString` | Measurement tag ID/name and text description. |

- [`image\gpu\glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/image.lm2#L80385)
- [`image\gpu\glQueryResourceNV`](../../docs/core_catalog/bindings/image.lm2#L80386)
- [`image\gpu\glQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L80387)
- [`image\gpu\glTestObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80645)

<a id="family-queries-statistics"></a>
### Enabling statistics collection

**Arguments**

No arguments: these methods enable, disable or query frame-statistics collection in the current Sokol context.

- [`image\gpu\sg_disable_stats`](../../docs/core_catalog/bindings/image.lm2#L81680)
- [`image\gpu\sg_enable_stats`](../../docs/core_catalog/bindings/image.lm2#L81686)
- [`image\gpu\sg_stats_enabled`](../../docs/core_catalog/bindings/image.lm2#L81779)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
