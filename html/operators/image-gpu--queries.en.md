# State and result queries

State and result queries — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L50695) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2277) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glBeginConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L28806)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBeginConditionalRender(id := input_id; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a352f64d285bbe22).

- [`image\gpu\glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L28812)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBeginConditionalRenderNV(id := input_id; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10075)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_584a734106b0236a).

- [`image\gpu\glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L6693)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBeginConditionalRenderNVX(id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9789)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de699f34eff81c9e).

- [`image\gpu\glEndConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L44163)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEndConditionalRender()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1516)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1477ea1b673c83ca).

- [`image\gpu\glEndConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L44168)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEndConditionalRenderNV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:10076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10076)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1425cebcc27d767).

- [`image\gpu\glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L44173)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEndConditionalRenderNVX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:9790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9790)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9015068a910130a9).

<a id="family-queries-timestamps"></a>
### Timestamps and frame boundaries

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `target` | Query and timestamp kind. Extension BeginFrame/EndFrame marks a frame without arguments. |

- [`image\gpu\glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L44228)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFrameTerminatorGREMEDY()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:9392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9392)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12bcdae4a7f90c5d).

- [`image\gpu\glQueryCounter`](../../docs/core_catalog/bindings/image.lm2#L28823)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glQueryCounter(id := input_id; target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1884)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09f62fe48ed27379).

- [`image\gpu\glQueryCounterEXT`](../../docs/core_catalog/bindings/image.lm2#L28834)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glQueryCounterEXT(id := input_id; target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1301)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_304eabcb064aff79).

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

- [`image\gpu\glBeginPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L7009)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBeginPerfMonitorAMD(monitor := input_monitor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5982)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_958f3447fbe8f0fc).

- [`image\gpu\glBeginPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L7241)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBeginPerfQueryINTEL(queryHandle := input_queryHandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9646)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4d1b1571e25271c).

- [`image\gpu\glCreatePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L41074)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCreatePerfQueryINTEL(queryId := input_queryId; queryHandle := input_queryHandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9647)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3a90baf0ea30f21).

- [`image\gpu\glDeletePerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L27860)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeletePerfMonitorsAMD(n := input_n; monitors := input_monitors)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5980)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff0d63e3433312ba).

- [`image\gpu\glDeletePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L7246)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeletePerfQueryINTEL(queryHandle := input_queryHandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9648)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30fe5e0352fcdce6).

- [`image\gpu\glEndPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L7014)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEndPerfMonitorAMD(monitor := input_monitor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95c7859952e91c3b).

- [`image\gpu\glEndPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L7251)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEndPerfQueryINTEL(queryHandle := input_queryHandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9649)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7a97a15fe50c956).

- [`image\gpu\glGenPerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L27866)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGenPerfMonitorsAMD(n := input_n; monitors := input_monitors)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5979)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0c15ff4a8da7b3b).

- [`image\gpu\glGetFirstPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L44492)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFirstPerfQueryIdINTEL(queryId := input_queryId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9650)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_935e63e3cc349c40).

- [`image\gpu\glGetInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L44117)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetInstrumentsSGIX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:12755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12755)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aefae7333b8ebd90).

- [`image\gpu\glGetNextPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L41063)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetNextPerfQueryIdINTEL(queryId := input_queryId; nextQueryId := input_nextQueryId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9651)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef73f6a6693ea3bb).

- [`image\gpu\glGetPerfMonitorCounterDataAMD`](../../docs/core_catalog/bindings/image.lm2#L30836)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCounterDataAMD(monitor := input_monitor; pname := input_pname; dataSize := input_dataSize; data := input_data; bytesWritten := input_bytesWritten)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5984)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32a96cbc8481d654).

- [`image\gpu\glGetPerfMonitorCounterInfoAMD`](../../docs/core_catalog/bindings/image.lm2#L38687)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCounterInfoAMD(group := input_group; counter := input_counter; pname := input_pname; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5978)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f9f968f3d1ffca3).

- [`image\gpu\glGetPerfMonitorCounterStringAMD`](../../docs/core_catalog/bindings/image.lm2#L39447)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCounterStringAMD(group := input_group; counter := input_counter; bufSize := input_bufSize; length := input_length; counterString := input_counterString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5977)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bed1275f51ad0b59).

- [`image\gpu\glGetPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L41039)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCountersAMD(group := input_group; numCounters := input_numCounters; maxActiveCounters := input_maxActiveCounters; counterSize := input_counterSize; counters := input_counters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5975)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f90c6da301f84e7).

- [`image\gpu\glGetPerfMonitorGroupStringAMD`](../../docs/core_catalog/bindings/image.lm2#L37898)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorGroupStringAMD(group := input_group; bufSize := input_bufSize; length := input_length; groupString := input_groupString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5976)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_986d8047a39f9d40).

- [`image\gpu\glGetPerfMonitorGroupsAMD`](../../docs/core_catalog/bindings/image.lm2#L41613)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorGroupsAMD(numGroups := input_numGroups; groupsSize := input_groupsSize; groups := input_groups)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5974)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c392084e0f059912).

- [`image\gpu\glGetPerfQueryDataINTEL`](../../docs/core_catalog/bindings/image.lm2#L39429)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetPerfQueryDataINTEL(queryHandle := input_queryHandle; flags := input_flags; dataSize := input_dataSize; data := input_data; bytesWritten := input_bytesWritten)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9653)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cb090e359336bd1).

- [`image\gpu\glGetPerfQueryIdByNameINTEL`](../../docs/core_catalog/bindings/image.lm2#L41587)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetPerfQueryIdByNameINTEL(queryName := input_queryName; queryId := input_queryId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9654)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c44d64e9b80c53d).

- [`image\gpu\glGetPerfQueryInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L40013)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetPerfQueryInfoINTEL(queryId := input_queryId; queryNameLength := input_queryNameLength; queryName := input_queryName; dataSize := input_dataSize; noCounters := input_noCounters; noInstances := input_noInstances; capsMask := input_capsMask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b8480f8ea87fd22).

- [`image\gpu\glInstrumentsBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L27648)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glInstrumentsBufferSGIX(size := input_size; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12756)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_283de22d6ecfa44f).

- [`image\gpu\glPollInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L44458)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPollInstrumentsSGIX(marker_p := input_marker_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12757)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff8a0b11f0b57220).

- [`image\gpu\glReadInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L5639)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glReadInstrumentsSGIX(marker := input_marker)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12758)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ba09f717640c72a).

- [`image\gpu\glSelectPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L28434)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSelectPerfMonitorCountersAMD(monitor := input_monitor; enable := input_enable; group := input_group; numCounters := input_numCounters; counterList := input_counterList)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5981)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e5fcf5080dfdc21).

- [`image\gpu\glStartInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L44298)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStartInstrumentsSGIX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:12759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12759)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ed05ac4bc0ddbf9).

- [`image\gpu\glStopInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L5644)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStopInstrumentsSGIX(marker := input_marker)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12760)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04c4c03042e24d42).

<a id="family-queries-lifetime"></a>
### Query creation and deletion

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Measurement kind assigned to a created query. |
| `n`, `ids`, `id`, `tagIds` | Query/tag count and ID array. Creation fills the array; deletion reads it. |

- [`image\gpu\glCreateQueries`](../../docs/core_catalog/bindings/image.lm2#L20554)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCreateQueries(target := input_target; n := input_n; ids := input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3110)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a676b15b6ec0b4c).

- [`image\gpu\glDeleteOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L27159)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteOcclusionQueriesNV(n := input_n; ids := input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf59d4ee6a641a2d).

- [`image\gpu\glDeleteQueries`](../../docs/core_catalog/bindings/image.lm2#L27165)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteQueries(n := input_n; ids := input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L838)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d23ebc0c56e703b).

- [`image\gpu\glDeleteQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L27171)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteQueriesARB(n := input_n; ids := input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67a646feb2528985).

- [`image\gpu\glDeleteQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L27194)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteQueriesEXT(n := input_n; ids := input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1297)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ffcff5d31d5ba69).

- [`image\gpu\glDeleteQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L27025)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteQueryResourceTagNV(n := input_n; tagIds := input_tagIds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11210)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d4f8edf4f880db8e).

- [`image\gpu\glGenOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L27792)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGenOcclusionQueriesNV(n := input_n; ids := input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10779)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a8d09652805b820).

- [`image\gpu\glGenQueries`](../../docs/core_catalog/bindings/image.lm2#L27798)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGenQueries(n := input_n; ids := input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L837)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d43725530f00454).

- [`image\gpu\glGenQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L27804)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGenQueriesARB(n := input_n; ids := input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf6e8caf375e8163).

- [`image\gpu\glGenQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L27827)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGenQueriesEXT(n := input_n; ids := input_ids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1296)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b6afe8164aed4bc6).

- [`image\gpu\glGenQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L27637)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGenQueryResourceTagNV(n := input_n; tagIds := input_tagIds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11209)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c970dc5ba08b6a0).

- [`image\gpu\glIsOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L6659)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsOcclusionQueryNV(id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10781)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a56e5728184fdf27).

- [`image\gpu\glIsQuery`](../../docs/core_catalog/bindings/image.lm2#L6669)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsQuery(id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L839)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef89ccb8e442f1e3).

- [`image\gpu\glIsQueryARB`](../../docs/core_catalog/bindings/image.lm2#L6674)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsQueryARB(id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4140)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee39751ed2cc461a).

- [`image\gpu\glIsQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L6737)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsQueryEXT(id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0291fc5a3a036e6b).

<a id="family-queries-measurement"></a>
### Beginning and ending a measurement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target`, `id`, `index` | Measurement kind, result query and stream index for indexed measurements. End closes the active measurement of that kind. |

- [`image\gpu\glBeginOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L6698)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBeginOcclusionQueryNV(id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10782)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69b239b27bdfd442).

- [`image\gpu\glBeginQuery`](../../docs/core_catalog/bindings/image.lm2#L20825)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBeginQuery(target := input_target; id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L840)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2946a3754956e79d).

- [`image\gpu\glBeginQueryARB`](../../docs/core_catalog/bindings/image.lm2#L20831)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBeginQueryARB(target := input_target; id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb0d13e81ddd6472).

- [`image\gpu\glBeginQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L20860)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBeginQueryEXT(target := input_target; id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1299)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80130c6187c27098).

- [`image\gpu\glBeginQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L21839)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBeginQueryIndexed(target := input_target; index := input_index; id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2098)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87aa265c2f3caee2).

- [`image\gpu\glEndOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L44183)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEndOcclusionQueryNV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:10783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10783)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f896a7798143cc90).

- [`image\gpu\glEndQuery`](../../docs/core_catalog/bindings/image.lm2#L3887)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEndQuery(target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L841)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_148a8f6561adc276).

- [`image\gpu\glEndQueryARB`](../../docs/core_catalog/bindings/image.lm2#L3892)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEndQueryARB(target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4142)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_180c13a707fb34e2).

- [`image\gpu\glEndQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L3959)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEndQueryEXT(target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1300)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe32c7852bb3c8ff).

- [`image\gpu\glEndQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L20912)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEndQueryIndexed(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2099)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c1caaa0079ccb44).

<a id="family-queries-results"></a>
### Measurement availability and results

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `target`, `index`, `gpu` | Query/measurement kind, stream index and selected GPU. |
| `pname`, `params` | Result or availability selector and output value storage. |
| `buffer`, `offset` | GPU result buffer and byte offset. |

- [`image\gpu\glGetOcclusionQueryivNV`](../../docs/core_catalog/bindings/image.lm2#L32315)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetOcclusionQueryivNV(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2cefe715b89b5cd4).

- [`image\gpu\glGetOcclusionQueryuivNV`](../../docs/core_catalog/bindings/image.lm2#L32763)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetOcclusionQueryuivNV(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e386a51547322f9f).

- [`image\gpu\glGetQueryBufferObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L38532)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjecti64v(id := input_id; buffer := input_buffer; pname := input_pname; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_958024e94eae7738).

- [`image\gpu\glGetQueryBufferObjectiv`](../../docs/core_catalog/bindings/image.lm2#L38540)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjectiv(id := input_id; buffer := input_buffer; pname := input_pname; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3112)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0227ae0d0dbeffc4).

- [`image\gpu\glGetQueryBufferObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L38548)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjectui64v(id := input_id; buffer := input_buffer; pname := input_pname; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3113)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_316c58cf0e239bc1).

- [`image\gpu\glGetQueryBufferObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L38556)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjectuiv(id := input_id; buffer := input_buffer; pname := input_pname; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3114)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a59074fd1577cb8).

- [`image\gpu\glGetQueryIndexediv`](../../docs/core_catalog/bindings/image.lm2#L21370)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryIndexediv(target := input_target; index := input_index; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2100)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00de9c0818a2502e).

- [`image\gpu\glGetQueryObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L32701)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryObjecti64v(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1885)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e54387b6650cd83).

- [`image\gpu\glGetQueryObjecti64vEXT`](../../docs/core_catalog/bindings/image.lm2#L32708)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryObjecti64vEXT(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8992)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b735fd3d612b107a).

- [`image\gpu\glGetQueryObjectiv`](../../docs/core_catalog/bindings/image.lm2#L32329)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectiv(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06c78cf87f6cdc85).

- [`image\gpu\glGetQueryObjectivARB`](../../docs/core_catalog/bindings/image.lm2#L32336)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectivARB(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_20985d72d4953a6f).

- [`image\gpu\glGetQueryObjectivEXT`](../../docs/core_catalog/bindings/image.lm2#L32356)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectivEXT(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b5dd087352404930).

- [`image\gpu\glGetQueryObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L32883)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectui64v(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1886)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dd631c85eb5925f1).

- [`image\gpu\glGetQueryObjectui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L32890)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectui64vEXT(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8993)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b71f670cf8a62d85).

- [`image\gpu\glGetQueryObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L32770)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectuiv(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L844)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_229ebe16c1d64647).

- [`image\gpu\glGetQueryObjectuivARB`](../../docs/core_catalog/bindings/image.lm2#L32777)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectuivARB(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38a77883db918d75).

- [`image\gpu\glGetQueryObjectuivEXT`](../../docs/core_catalog/bindings/image.lm2#L32790)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectuivEXT(id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1304)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_695e4a2a7608c60c).

- [`image\gpu\glGetQueryiv`](../../docs/core_catalog/bindings/image.lm2#L16022)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryiv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L842)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_632c1c680bb0f1b4).

- [`image\gpu\glGetQueryivARB`](../../docs/core_catalog/bindings/image.lm2#L16029)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryivARB(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1cca864317faa61).

- [`image\gpu\glGetQueryivEXT`](../../docs/core_catalog/bindings/image.lm2#L16118)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetQueryivEXT(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1302)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a032f9c1334c955a).

- [`image\gpu\glMulticastGetQueryObjecti64vNV`](../../docs/core_catalog/bindings/image.lm2#L38819)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjecti64vNV(gpu := input_gpu; id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10457)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2aee12e54ff13439).

- [`image\gpu\glMulticastGetQueryObjectivNV`](../../docs/core_catalog/bindings/image.lm2#L38735)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjectivNV(gpu := input_gpu; id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10455)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_738df7317f13c77a).

- [`image\gpu\glMulticastGetQueryObjectui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38866)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjectui64vNV(gpu := input_gpu; id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10458)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5d47fcb58c0e9b3).

- [`image\gpu\glMulticastGetQueryObjectuivNV`](../../docs/core_catalog/bindings/image.lm2#L38850)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjectuivNV(gpu := input_gpu; id := input_id; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10456)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7266dcb26ee5029).

<a id="family-queries-resource-state"></a>
### Resource state and descriptions

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `cb`, `fb`, `img`, `pip`, `shd`, `smp`, `view` | Buffer, framebuffer, image, pipeline, shader, sampler or view whose state is queried. |
| `desc` | Description whose default values are calculated. |
| `fmt`, `width`, `height`, `row_align_bytes` | Pixel format, image dimensions and row-byte alignment for pitch calculation. |

- [`image\gpu\scb_query_cmdbuf_info`](../../docs/core_catalog/bindings/image.lm2#L51317)

  query current command buffer properties

  **Call shape:**

  ```lm2
  image\gpu\sokol\scb_query_cmdbuf_info(cb := input_cb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_cmdbuf.h:444](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L444) · [sokol_cmdbuf.h:445](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_838140879eaa6e1a).

- [`image\gpu\scb_query_cmdbuf_state`](../../docs/core_catalog/bindings/image.lm2#L51327)

  query command buffer resource state (valid, failed, invalid)

  **Call shape:**

  ```lm2
  image\gpu\sokol\scb_query_cmdbuf_state(cb := input_cb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_cmdbuf.h:442](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L442) · [sokol_cmdbuf.h:443](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7ecd18d74d578286).

- [`image\gpu\sfb_query_framebuffer_desc`](../../docs/core_catalog/bindings/image.lm2#L51378)

  query the framebuffer desc, with default values patched in

  **Call shape:**

  ```lm2
  image\gpu\sokol\sfb_query_framebuffer_desc(fb := input_fb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_framebuffer.h:553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L553) · [sokol_framebuffer.h:554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_46973499858fb29b).

- [`image\gpu\sfb_query_framebuffer_info`](../../docs/core_catalog/bindings/image.lm2#L51388)

  query current framebuffer properties

  **Call shape:**

  ```lm2
  image\gpu\sokol\sfb_query_framebuffer_info(fb := input_fb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_framebuffer.h:551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L551) · [sokol_framebuffer.h:552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a342b8e63fa0d465).

- [`image\gpu\sfb_query_framebuffer_state`](../../docs/core_catalog/bindings/image.lm2#L51398)

  query framebuffer resource state (valid or failed)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sfb_query_framebuffer_state(fb := input_fb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_framebuffer.h:549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L549) · [sokol_framebuffer.h:550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_037e1ee040cc35cc).

- [`image\gpu\sg_d3d11_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L51496)

  D3D11: get internal buffer resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_buffer_info(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6550) · [sokol_gfx.h:6551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6551)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_50a0653fa3bea8e9).

- [`image\gpu\sg_d3d11_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L51600)

  D3D11: get internal image resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_image_info(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6552) · [sokol_gfx.h:6553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6553)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ca06fc0762145145).

- [`image\gpu\sg_d3d11_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L51752)

  D3D11: get internal pipeline resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_pipeline_info(pip := input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6558](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6558) · [sokol_gfx.h:6559](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6559)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fc6dbc9febb90a87).

- [`image\gpu\sg_d3d11_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L51848)

  D3D11: get internal sampler resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_sampler_info(smp := input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6554) · [sokol_gfx.h:6555](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6555)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_afee6860332f9683).

- [`image\gpu\sg_d3d11_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L51939)

  D3D11: get internal shader resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_shader_info(shd := input_shd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6556](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6556) · [sokol_gfx.h:6557](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fc09662a54efe2c2).

- [`image\gpu\sg_d3d11_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L52039)

  D3D11: get internal view resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_view_info(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6560](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6560) · [sokol_gfx.h:6561](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6561)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_917a2c5203f338a0).

- [`image\gpu\sg_gl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L51506)

  GL: get internal buffer resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_gl_query_buffer_info(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6605](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6605) · [sokol_gfx.h:6606](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6606)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_40c4068eba976987).

- [`image\gpu\sg_gl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L51610)

  GL: get internal image resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_gl_query_image_info(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6607](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6607) · [sokol_gfx.h:6608](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6608)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7638835bd159df24).

- [`image\gpu\sg_gl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L51858)

  GL: get internal sampler resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_gl_query_sampler_info(smp := input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6609](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6609) · [sokol_gfx.h:6610](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6610)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7f8b0113b465c04b).

- [`image\gpu\sg_gl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L51949)

  GL: get internal shader resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_gl_query_shader_info(shd := input_shd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6611](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6611) · [sokol_gfx.h:6612](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6612)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3788fdb4396a0267).

- [`image\gpu\sg_gl_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L52049)

  GL: get internal view resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_gl_query_view_info(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6613](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6613) · [sokol_gfx.h:6614](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6614)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e8b895ded74f4817).

- [`image\gpu\sg_mtl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L51516)

  Metal: get internal __bridge-casted buffer resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_mtl_query_buffer_info(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6571](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6571) · [sokol_gfx.h:6572](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6572)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_922b23adc829ee28).

- [`image\gpu\sg_mtl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L51656)

  Metal: get internal __bridge-casted image resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_mtl_query_image_info(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6573](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6573) · [sokol_gfx.h:6574](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6574)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_62c87473198c2377).

- [`image\gpu\sg_mtl_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L51762)

  Metal: get internal __bridge-casted pipeline resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_mtl_query_pipeline_info(pip := input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6579](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6579) · [sokol_gfx.h:6580](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6580)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e28a815c982cbce9).

- [`image\gpu\sg_mtl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L51868)

  Metal: get internal __bridge-casted sampler resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_mtl_query_sampler_info(smp := input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6575](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6575) · [sokol_gfx.h:6576](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6576)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_162617a4eb23ea01).

- [`image\gpu\sg_mtl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L51959)

  Metal: get internal __bridge-casted shader resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_mtl_query_shader_info(shd := input_shd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6577](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6577) · [sokol_gfx.h:6578](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6578)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e6cf78e8b5912925).

- [`image\gpu\sg_query_backend`](../../docs/core_catalog/bindings/image.lm2#L54241)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_backend()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6340](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6340)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_96ebffc685c00a9b).

- [`image\gpu\sg_query_buffer_defaults`](../../docs/core_catalog/bindings/image.lm2#L51009)

  get resource creation desc struct with their default values replaced

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_defaults(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6368](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6368) · [sokol_gfx.h:6369](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6369)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6e6b2b4dbcd182d7).

- [`image\gpu\sg_query_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L51467)

  get desc structs matching a specific resource (NOTE that not all creation attributes may be provided)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_desc(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6361](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6361) · [sokol_gfx.h:6362](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6362)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fa304bbf38b053dd).

- [`image\gpu\sg_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L51477)

  get runtime information about a resource

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_info(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6354](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6354) · [sokol_gfx.h:6355](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6355)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_61da51dc43fb38d9).

- [`image\gpu\sg_query_buffer_size`](../../docs/core_catalog/bindings/image.lm2#L51546)

  assorted query functions

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_size(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6375](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6375) · [sokol_gfx.h:6376](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6376)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5c8f02a8b41b6479).

- [`image\gpu\sg_query_buffer_state`](../../docs/core_catalog/bindings/image.lm2#L51526)

  get current state of a resource (INITIAL, ALLOC, VALID, FAILED, INVALID)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_state(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6347](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6347) · [sokol_gfx.h:6348](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6348)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4a9c4aa72e703ed4).

- [`image\gpu\sg_query_buffer_usage`](../../docs/core_catalog/bindings/image.lm2#L51486)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_usage(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6377](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6377)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3fd68c8d618a2f18).

- [`image\gpu\sg_query_desc`](../../docs/core_catalog/bindings/image.lm2#L54259)

  getting information

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_desc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6338](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6338) · [sokol_gfx.h:6339](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6339)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9613dda770f3bdd6).

- [`image\gpu\sg_query_features`](../../docs/core_catalog/bindings/image.lm2#L54275)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_features()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6341](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6341)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_913e3fbfef94c03a).

- [`image\gpu\sg_query_image_defaults`](../../docs/core_catalog/bindings/image.lm2#L51065)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_defaults(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6370](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6370)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b951bb50119e04fe).

- [`image\gpu\sg_query_image_desc`](../../docs/core_catalog/bindings/image.lm2#L51619)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_desc(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6363](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6363)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e4947bc504af194f).

- [`image\gpu\sg_query_image_height`](../../docs/core_catalog/bindings/image.lm2#L51693)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_height(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6380](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6380)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_564f665e6e2ecc4a).

- [`image\gpu\sg_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L51628)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_info(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6356](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6356)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_21c6f9d19c389527).

- [`image\gpu\sg_query_image_num_mipmaps`](../../docs/core_catalog/bindings/image.lm2#L51698)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_num_mipmaps(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6382](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6382)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d1cebd2b262780ed).

- [`image\gpu\sg_query_image_num_slices`](../../docs/core_catalog/bindings/image.lm2#L51703)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_num_slices(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6381](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6381)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_933752c1400a4b03).

- [`image\gpu\sg_query_image_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L51665)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_pixelformat(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6383](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6383)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_76696e2c84d4b194).

- [`image\gpu\sg_query_image_sample_count`](../../docs/core_catalog/bindings/image.lm2#L51708)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_sample_count(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6385](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6385)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_786b8c8ae07c9c6c).

- [`image\gpu\sg_query_image_state`](../../docs/core_catalog/bindings/image.lm2#L51674)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_state(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6349](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6349)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_065896f5dcd47084).

- [`image\gpu\sg_query_image_type`](../../docs/core_catalog/bindings/image.lm2#L51637)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_type(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6378](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6378)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9d6bc21efdc59f13).

- [`image\gpu\sg_query_image_usage`](../../docs/core_catalog/bindings/image.lm2#L51646)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_usage(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6384](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6384)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c0bed83970093b06).

- [`image\gpu\sg_query_image_width`](../../docs/core_catalog/bindings/image.lm2#L51713)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_image_width(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6379](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6379)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_31409ce0de6bd272).

- [`image\gpu\sg_query_limits`](../../docs/core_catalog/bindings/image.lm2#L54291)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_limits()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6342](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6342)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9bc61ae1ed089dff).

- [`image\gpu\sg_query_pass_state`](../../docs/core_catalog/bindings/image.lm2#L54299)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_pass_state()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6346](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6346)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_061c11473983e06d).

- [`image\gpu\sg_query_pipeline_defaults`](../../docs/core_catalog/bindings/image.lm2#L51094)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_defaults(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6373](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6373)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f2371f69f8d7835c).

- [`image\gpu\sg_query_pipeline_desc`](../../docs/core_catalog/bindings/image.lm2#L51771)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_desc(pip := input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6366](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6366)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d8f6a556e966b528).

- [`image\gpu\sg_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L51780)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_info(pip := input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6359](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6359)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_900be839f7954ef4).

- [`image\gpu\sg_query_pipeline_state`](../../docs/core_catalog/bindings/image.lm2#L51789)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_state(pip := input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6352](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6352)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_eeb94ad81af68dff).

- [`image\gpu\sg_query_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L51837)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_pixelformat(fmt := input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6343](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6343)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fcd263ed2a9fb8d1).

- [`image\gpu\sg_query_row_pitch`](../../docs/core_catalog/bindings/image.lm2#L53327)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_row_pitch(fmt := input_fmt; width := input_width; row_align_bytes := input_row_align_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6344](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6344)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7c32289d09b49221).

- [`image\gpu\sg_query_sampler_defaults`](../../docs/core_catalog/bindings/image.lm2#L51123)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_sampler_defaults(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6371](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6371)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c997d99414742128).

- [`image\gpu\sg_query_sampler_desc`](../../docs/core_catalog/bindings/image.lm2#L51886)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_sampler_desc(smp := input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6364](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6364)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2abd81d11c132762).

- [`image\gpu\sg_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L51895)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_sampler_info(smp := input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6357](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6357)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f2ef24c365f1d6a2).

- [`image\gpu\sg_query_sampler_state`](../../docs/core_catalog/bindings/image.lm2#L51877)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_sampler_state(smp := input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6350](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6350)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_80338e7d46326010).

- [`image\gpu\sg_query_shader_defaults`](../../docs/core_catalog/bindings/image.lm2#L51142)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_shader_defaults(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6372](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6372)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_76f367949bbaf742).

- [`image\gpu\sg_query_shader_desc`](../../docs/core_catalog/bindings/image.lm2#L51977)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_shader_desc(shd := input_shd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6365](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6365)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d0fff3c59ed04ae2).

- [`image\gpu\sg_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L51986)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_shader_info(shd := input_shd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6358](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6358)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3a41ca370044b6e0).

- [`image\gpu\sg_query_shader_state`](../../docs/core_catalog/bindings/image.lm2#L51968)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_shader_state(shd := input_shd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6351](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6351)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d7f5a8a008c9a185).

- [`image\gpu\sg_query_stats`](../../docs/core_catalog/bindings/image.lm2#L54331)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_stats()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6426](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6426)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_eb5a4dfea3f81055).

- [`image\gpu\sg_query_surface_pitch`](../../docs/core_catalog/bindings/image.lm2#L53343)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_surface_pitch(fmt := input_fmt; width := input_width; height := input_height; row_align_bytes := input_row_align_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6345](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6345)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bcce3b9a755db941).

- [`image\gpu\sg_query_view_buffer`](../../docs/core_catalog/bindings/image.lm2#L52029)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_view_buffer(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6388](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6388)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2821b2e6acdc58e6).

- [`image\gpu\sg_query_view_defaults`](../../docs/core_catalog/bindings/image.lm2#L51171)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_view_defaults(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6374](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6374)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8104266ae14e5ce7).

- [`image\gpu\sg_query_view_desc`](../../docs/core_catalog/bindings/image.lm2#L52076)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_view_desc(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6367](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6367)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_354565194343c7fb).

- [`image\gpu\sg_query_view_image`](../../docs/core_catalog/bindings/image.lm2#L52058)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_view_image(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6387](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6387)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f4f3db78824f8e54).

- [`image\gpu\sg_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L52085)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_view_info(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6360](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6360)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b2bb3e0e7a6c446c).

- [`image\gpu\sg_query_view_state`](../../docs/core_catalog/bindings/image.lm2#L52067)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_view_state(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6353](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6353)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8b18b6daf69b9996).

- [`image\gpu\sg_query_view_type`](../../docs/core_catalog/bindings/image.lm2#L52094)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_query_view_type(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6386](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6386)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6a915d035def106d).

- [`image\gpu\sg_wgpu_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L51536)

  WebGPU: get internal buffer resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_buffer_info(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6592](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6592) · [sokol_gfx.h:6593](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6593)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_18305fb882b7ad49).

- [`image\gpu\sg_wgpu_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L51684)

  WebGPU: get internal image resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_image_info(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6594](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6594) · [sokol_gfx.h:6595](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6595)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4b55d9ca865250f0).

- [`image\gpu\sg_wgpu_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L51799)

  WebGPU: get internal pipeline resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_pipeline_info(pip := input_pip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6600](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6600) · [sokol_gfx.h:6601](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c0878d80c07b28f0).

- [`image\gpu\sg_wgpu_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L51905)

  WebGPU: get internal sampler resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_sampler_info(smp := input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6596](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6596) · [sokol_gfx.h:6597](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6597)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3943318bf9880b17).

- [`image\gpu\sg_wgpu_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L51996)

  WebGPU: get internal shader resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_shader_info(shd := input_shd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6598](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6598) · [sokol_gfx.h:6599](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6599)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_40f5fd03c87f1157).

- [`image\gpu\sg_wgpu_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L52104)

  WebGPU: get internal view resource objects

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_view_info(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6602](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6602) · [sokol_gfx.h:6603](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6603)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f0a3959dd25d13c2).

<a id="family-queries-settings"></a>
### Query parameters and state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `object`, `target`, `queryType`, `pname` | Query/object and selected measurement kind or property. |
| `param`, `buffer`, `count` | Output value/array and array capacity. |
| `name`, `tagId`, `tagString` | Measurement tag ID/name and text description. |

- [`image\gpu\glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/image.lm2#L21276)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glQueryObjectParameteruiAMD(target := input_target; id := input_id; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5949)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f0f3c00411d6d55).

- [`image\gpu\glQueryResourceNV`](../../docs/core_catalog/bindings/image.lm2#L18761)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glQueryResourceNV(queryType := input_queryType; tagId := input_tagId; count := input_count; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a6317bd97ea766e).

- [`image\gpu\glQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L26442)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glQueryResourceTagNV(tagId := input_tagId; tagString := input_tagString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11211)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62959aeffa71e016).

- [`image\gpu\glTestObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L20780)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTestObjectAPPLE(object := input_object; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d7faf29bd9b1386).

<a id="family-queries-statistics"></a>
### Enabling statistics collection

**Arguments**

No arguments: these methods enable, disable or query frame-statistics collection in the current Sokol context.

- [`image\gpu\sg_disable_stats`](../../docs/core_catalog/bindings/image.lm2#L54597)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_disable_stats()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6424](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6424)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4ae8db1f0b6a6dd8).

- [`image\gpu\sg_enable_stats`](../../docs/core_catalog/bindings/image.lm2#L54603)

  frame and total stats

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_enable_stats()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6422](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6422) · [sokol_gfx.h:6423](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6423)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0f85543de587714e).

- [`image\gpu\sg_stats_enabled`](../../docs/core_catalog/bindings/image.lm2#L53972)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_stats_enabled()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6425](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6425)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_51fd64087da44d49).

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
