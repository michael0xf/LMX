# State and result queries

State and result queries — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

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

- `image\gpu\glBeginConditionalRender` — Begin conditional rendering from a visibility-query result.
- `image\gpu\glBeginConditionalRenderNV` — Begin conditional rendering from a visibility-query result.
- `image\gpu\glBeginConditionalRenderNVX` — Begin conditional rendering from a visibility-query result.
- `image\gpu\glEndConditionalRender` — End the conditional-rendering region.
- `image\gpu\glEndConditionalRenderNV` — End the conditional-rendering region.
- `image\gpu\glEndConditionalRenderNVX` — End the conditional-rendering region.

<a id="family-queries-timestamps"></a>
### Timestamps and frame boundaries

- `image\gpu\glFrameTerminatorGREMEDY`
- `image\gpu\glQueryCounter` — Record a GPU timestamp in a query object.
- `image\gpu\glQueryCounterEXT` — Record a GPU timestamp in a query object.

<a id="family-queries-performance"></a>
### Performance counters

- `image\gpu\glBeginPerfMonitorAMD`
- `image\gpu\glBeginPerfQueryINTEL`
- `image\gpu\glCreatePerfQueryINTEL`
- `image\gpu\glDeletePerfMonitorsAMD`
- `image\gpu\glDeletePerfQueryINTEL`
- `image\gpu\glEndPerfMonitorAMD`
- `image\gpu\glEndPerfQueryINTEL`
- `image\gpu\glGenPerfMonitorsAMD`
- `image\gpu\glGetFirstPerfQueryIdINTEL`
- `image\gpu\glGetInstrumentsSGIX`
- `image\gpu\glGetNextPerfQueryIdINTEL`
- `image\gpu\glGetPerfMonitorCounterDataAMD`
- `image\gpu\glGetPerfMonitorCounterInfoAMD`
- `image\gpu\glGetPerfMonitorCounterStringAMD`
- `image\gpu\glGetPerfMonitorCountersAMD`
- `image\gpu\glGetPerfMonitorGroupStringAMD`
- `image\gpu\glGetPerfMonitorGroupsAMD`
- `image\gpu\glGetPerfQueryDataINTEL`
- `image\gpu\glGetPerfQueryIdByNameINTEL`
- `image\gpu\glGetPerfQueryInfoINTEL`
- `image\gpu\glInstrumentsBufferSGIX`
- `image\gpu\glPollInstrumentsSGIX`
- `image\gpu\glReadInstrumentsSGIX`
- `image\gpu\glSelectPerfMonitorCountersAMD`
- `image\gpu\glStartInstrumentsSGIX`
- `image\gpu\glStopInstrumentsSGIX`

<a id="family-queries-lifetime"></a>
### Query creation and deletion

- `image\gpu\glCreateQueries`
- `image\gpu\glDeleteOcclusionQueriesNV`
- `image\gpu\glDeleteQueries`
- `image\gpu\glDeleteQueriesARB`
- `image\gpu\glDeleteQueriesEXT`
- `image\gpu\glDeleteQueryResourceTagNV`
- `image\gpu\glGenOcclusionQueriesNV`
- `image\gpu\glGenQueries`
- `image\gpu\glGenQueriesARB`
- `image\gpu\glGenQueriesEXT`
- `image\gpu\glGenQueryResourceTagNV`
- `image\gpu\glIsOcclusionQueryNV`
- `image\gpu\glIsQuery`
- `image\gpu\glIsQueryARB`
- `image\gpu\glIsQueryEXT`

<a id="family-queries-measurement"></a>
### Beginning and ending a measurement

- `image\gpu\glBeginOcclusionQueryNV`
- `image\gpu\glBeginQuery`
- `image\gpu\glBeginQueryARB`
- `image\gpu\glBeginQueryEXT`
- `image\gpu\glBeginQueryIndexed`
- `image\gpu\glEndOcclusionQueryNV`
- `image\gpu\glEndQuery`
- `image\gpu\glEndQueryARB`
- `image\gpu\glEndQueryEXT`
- `image\gpu\glEndQueryIndexed`

<a id="family-queries-results"></a>
### Measurement availability and results

- `image\gpu\glGetOcclusionQueryivNV`
- `image\gpu\glGetOcclusionQueryuivNV`
- `image\gpu\glGetQueryBufferObjecti64v`
- `image\gpu\glGetQueryBufferObjectiv`
- `image\gpu\glGetQueryBufferObjectui64v`
- `image\gpu\glGetQueryBufferObjectuiv`
- `image\gpu\glGetQueryIndexediv`
- `image\gpu\glGetQueryObjecti64v`
- `image\gpu\glGetQueryObjecti64vEXT`
- `image\gpu\glGetQueryObjectiv`
- `image\gpu\glGetQueryObjectivARB`
- `image\gpu\glGetQueryObjectivEXT`
- `image\gpu\glGetQueryObjectui64v`
- `image\gpu\glGetQueryObjectui64vEXT`
- `image\gpu\glGetQueryObjectuiv`
- `image\gpu\glGetQueryObjectuivARB`
- `image\gpu\glGetQueryObjectuivEXT`
- `image\gpu\glGetQueryiv`
- `image\gpu\glGetQueryivARB`
- `image\gpu\glGetQueryivEXT`
- `image\gpu\glMulticastGetQueryObjecti64vNV`
- `image\gpu\glMulticastGetQueryObjectivNV`
- `image\gpu\glMulticastGetQueryObjectui64vNV`
- `image\gpu\glMulticastGetQueryObjectuivNV`

<a id="family-queries-resource-state"></a>
### Resource state and descriptions

- `image\gpu\scb_query_cmdbuf_info`
- `image\gpu\scb_query_cmdbuf_state`
- `image\gpu\sfb_query_framebuffer_desc`
- `image\gpu\sfb_query_framebuffer_info`
- `image\gpu\sfb_query_framebuffer_state`
- `image\gpu\sg_d3d11_query_buffer_info`
- `image\gpu\sg_d3d11_query_image_info`
- `image\gpu\sg_d3d11_query_pipeline_info`
- `image\gpu\sg_d3d11_query_sampler_info`
- `image\gpu\sg_d3d11_query_shader_info`
- `image\gpu\sg_d3d11_query_view_info`
- `image\gpu\sg_gl_query_buffer_info`
- `image\gpu\sg_gl_query_image_info`
- `image\gpu\sg_gl_query_sampler_info`
- `image\gpu\sg_gl_query_shader_info`
- `image\gpu\sg_gl_query_view_info`
- `image\gpu\sg_mtl_query_buffer_info`
- `image\gpu\sg_mtl_query_image_info`
- `image\gpu\sg_mtl_query_pipeline_info`
- `image\gpu\sg_mtl_query_sampler_info`
- `image\gpu\sg_mtl_query_shader_info`
- `image\gpu\sg_query_backend`
- `image\gpu\sg_query_buffer_defaults`
- `image\gpu\sg_query_buffer_desc`
- `image\gpu\sg_query_buffer_info`
- `image\gpu\sg_query_buffer_size`
- `image\gpu\sg_query_buffer_state`
- `image\gpu\sg_query_buffer_usage`
- `image\gpu\sg_query_desc`
- `image\gpu\sg_query_features`
- `image\gpu\sg_query_image_defaults`
- `image\gpu\sg_query_image_desc`
- `image\gpu\sg_query_image_height`
- `image\gpu\sg_query_image_info`
- `image\gpu\sg_query_image_num_mipmaps`
- `image\gpu\sg_query_image_num_slices`
- `image\gpu\sg_query_image_pixelformat`
- `image\gpu\sg_query_image_sample_count`
- `image\gpu\sg_query_image_state`
- `image\gpu\sg_query_image_type`
- `image\gpu\sg_query_image_usage`
- `image\gpu\sg_query_image_width`
- `image\gpu\sg_query_limits`
- `image\gpu\sg_query_pass_state`
- `image\gpu\sg_query_pipeline_defaults`
- `image\gpu\sg_query_pipeline_desc`
- `image\gpu\sg_query_pipeline_info`
- `image\gpu\sg_query_pipeline_state`
- `image\gpu\sg_query_pixelformat`
- `image\gpu\sg_query_row_pitch`
- `image\gpu\sg_query_sampler_defaults`
- `image\gpu\sg_query_sampler_desc`
- `image\gpu\sg_query_sampler_info`
- `image\gpu\sg_query_sampler_state`
- `image\gpu\sg_query_shader_defaults`
- `image\gpu\sg_query_shader_desc`
- `image\gpu\sg_query_shader_info`
- `image\gpu\sg_query_shader_state`
- `image\gpu\sg_query_stats`
- `image\gpu\sg_query_surface_pitch`
- `image\gpu\sg_query_view_buffer`
- `image\gpu\sg_query_view_defaults`
- `image\gpu\sg_query_view_desc`
- `image\gpu\sg_query_view_image`
- `image\gpu\sg_query_view_info`
- `image\gpu\sg_query_view_state`
- `image\gpu\sg_query_view_type`
- `image\gpu\sg_wgpu_query_buffer_info`
- `image\gpu\sg_wgpu_query_image_info`
- `image\gpu\sg_wgpu_query_pipeline_info`
- `image\gpu\sg_wgpu_query_sampler_info`
- `image\gpu\sg_wgpu_query_shader_info`
- `image\gpu\sg_wgpu_query_view_info`

<a id="family-queries-settings"></a>
### Query parameters and state

- `image\gpu\glQueryObjectParameteruiAMD`
- `image\gpu\glQueryResourceNV`
- `image\gpu\glQueryResourceTagNV`
- `image\gpu\glTestObjectAPPLE`

<a id="family-queries-statistics"></a>
### Enabling statistics collection

- `image\gpu\sg_disable_stats`
- `image\gpu\sg_enable_stats`
- `image\gpu\sg_stats_enabled`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
