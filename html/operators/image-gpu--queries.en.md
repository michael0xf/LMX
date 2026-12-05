# State and result queries

State and result queries — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glBeginConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L30030) — Begin conditional rendering from a visibility-query result.
- [`image\gpu\glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L30035) — Begin conditional rendering from a visibility-query result.
- [`image\gpu\glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L29938) — Begin conditional rendering from a visibility-query result.
- [`image\gpu\glEndConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L24632) — End the conditional-rendering region.
- [`image\gpu\glEndConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L24637) — End the conditional-rendering region.
- [`image\gpu\glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L24642) — End the conditional-rendering region.

<a id="family-queries-timestamps"></a>
### Timestamps and frame boundaries

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `target` | Query and timestamp kind. Extension BeginFrame/EndFrame marks a frame without arguments. |

- [`image\gpu\glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L24712)
- [`image\gpu\glQueryCounter`](../../docs/core_catalog/bindings/image.lm2#L30046) — Record a GPU timestamp in a query object.
- [`image\gpu\glQueryCounterEXT`](../../docs/core_catalog/bindings/image.lm2#L30051) — Record a GPU timestamp in a query object.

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
### Query creation and deletion

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Measurement kind assigned to a created query. |
| `n`, `ids`, `id`, `tagIds` | Query/tag count and ID array. Creation fills the array; deletion reads it. |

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
### Beginning and ending a measurement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target`, `id`, `index` | Measurement kind, result query and stream index for indexed measurements. End closes the active measurement of that kind. |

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
### Measurement availability and results

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `target`, `index`, `gpu` | Query/measurement kind, stream index and selected GPU. |
| `pname`, `params` | Result or availability selector and output value storage. |
| `buffer`, `offset` | GPU result buffer and byte offset. |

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
### Resource state and descriptions

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `cb`, `fb`, `img`, `pip`, `shd`, `smp`, `view` | Buffer, framebuffer, image, pipeline, shader, sampler or view whose state is queried. |
| `desc` | Description whose default values are calculated. |
| `fmt`, `width`, `height`, `row_align_bytes` | Pixel format, image dimensions and row-byte alignment for pitch calculation. |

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
### Query parameters and state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `object`, `target`, `queryType`, `pname` | Query/object and selected measurement kind or property. |
| `param`, `buffer`, `count` | Output value/array and array capacity. |
| `name`, `tagId`, `tagString` | Measurement tag ID/name and text description. |

- [`image\gpu\glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/image.lm2#L31778)
- [`image\gpu\glQueryResourceNV`](../../docs/core_catalog/bindings/image.lm2#L13217)
- [`image\gpu\glQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L5303)
- [`image\gpu\glTestObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30689)

<a id="family-queries-statistics"></a>
### Enabling statistics collection

**Arguments**

No arguments: these methods enable, disable or query frame-statistics collection in the current Sokol context.

- [`image\gpu\sg_disable_stats`](../../docs/core_catalog/bindings/image.lm2#L64407)
- [`image\gpu\sg_enable_stats`](../../docs/core_catalog/bindings/image.lm2#L64412)
- [`image\gpu\sg_stats_enabled`](../../docs/core_catalog/bindings/image.lm2#L64492)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
