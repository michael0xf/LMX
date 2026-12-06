# Diagnostics and implementation information

Diagnostics and implementation information — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L50695) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2277) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-diagnostics"></a>
## Diagnostics and implementation information

Driver and capability information guides configuration. Debug labels and groups associate GPU diagnostics with particular objects and frame stages; a callback receives diagnostic messages.

For example, label a buffer and bracket a frame stage with a debug group. A driver message can then be associated with the named resource and processing stage.

<a id="family-diagnostics-markers"></a>
### Object labels and message groups

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `identifier`, `object`, `name`, `ptr`, `id` | Object kind/ID, sync address or message-group ID. |
| `label`, `message`, `marker`, `string`, `text`, `length`, `len`, `bufSize` | Label/message text and length; for reads, bufSize bounds output storage and length returns actual length. |
| `source`, `type`, `range`, `command_buffer` | Message source/type, named-object range or command buffer receiving the marker. |

- [`image\gpu\InsertGPUDebugLabel`](../../docs/core_catalog/bindings/image.lm2#L41816)

  Inserts an arbitrary string label into the command buffer callstream.

  **Call shape:**

  ```lm2
  image\gpu\sdl\InsertGPUDebugLabel(command_buffer := input_command_buffer; text := input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:2984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2984) · [SDL_gpu.h:3000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3000)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0678c502ace02201).

- [`image\gpu\PopGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L44544)

  Ends the most-recently pushed debug group.

  **Call shape:**

  ```lm2
  image\gpu\sdl\PopGPUDebugGroup(command_buffer := input_command_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:3034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3034) · [SDL_gpu.h:3048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b2e4bdc5810f645).

- [`image\gpu\PushGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L41805)

  Begins a debug group with an arbitrary name.

  **Call shape:**

  ```lm2
  image\gpu\sdl\PushGPUDebugGroup(command_buffer := input_command_buffer; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:3004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3004) · [SDL_gpu.h:3030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e96422d3f2b6247).

- [`image\gpu\glAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L6968)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glAsyncMarkerSGIX(marker := input_marker)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12581)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82d75b9c50f2de04).

- [`image\gpu\glDeleteAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L36728)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteAsyncMarkersSGIX(marker := input_marker; range := input_range)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12585)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b0ca935efce9835).

- [`image\gpu\glGenAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L6245)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGenAsyncMarkersSGIX(range := input_range)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12584)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_665aa3e8bd97889e).

- [`image\gpu\glGetObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L21755)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetObjectLabel(identifier := input_identifier; name := input_name; bufSize := input_bufSize; length := input_length; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2809)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8753daf2e299660).

- [`image\gpu\glGetObjectLabelEXT`](../../docs/core_catalog/bindings/image.lm2#L21772)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetObjectLabelEXT(type := input_type; object := input_object; bufSize := input_bufSize; length := input_length; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7068)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5cfa8fb3fefda302).

- [`image\gpu\glGetObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L21738)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetObjectLabelKHR(identifier := input_identifier; name := input_name; bufSize := input_bufSize; length := input_length; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f810203c55fb3e9a).

- [`image\gpu\glGetObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L41546)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetObjectPtrLabel(ptr := input_ptr; bufSize := input_bufSize; length := input_length; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2811)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3a08173c9de62bf).

- [`image\gpu\glGetObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L41561)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetObjectPtrLabelKHR(ptr := input_ptr; bufSize := input_bufSize; length := input_length; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e59075d43de0502).

- [`image\gpu\glInsertEventMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L26943)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glInsertEventMarkerEXT(length := input_length; marker := input_marker)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7078)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33ee9e6c298434e5).

- [`image\gpu\glIsAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L6959)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsAsyncMarkerSGIX(marker := input_marker)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12586)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9653442c48e7a59e).

- [`image\gpu\glLabelObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L21563)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLabelObjectEXT(type := input_type; object := input_object; length := input_length; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7067)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e370064ec8a28002).

- [`image\gpu\glObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L21503)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glObjectLabel(identifier := input_identifier; name := input_name; length := input_length; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2808)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25903e32b91b893e).

- [`image\gpu\glObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L21518)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glObjectLabelKHR(identifier := input_identifier; name := input_name; length := input_length; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70f5c6dd6fde358f).

- [`image\gpu\glObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L41517)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glObjectPtrLabel(ptr := input_ptr; length := input_length; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b516d637a0b41738).

- [`image\gpu\glObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L41530)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glObjectPtrLabelKHR(ptr := input_ptr; length := input_length; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56f64d2464fdcd6e).

- [`image\gpu\glPopDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L44258)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPopDebugGroup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:2807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2807)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a71c71e2b97a0190).

- [`image\gpu\glPopDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L44408)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPopDebugGroupKHR()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengles2_gl2ext.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4f89d879f9c346f).

- [`image\gpu\glPopGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L44263)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPopGroupMarkerEXT()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:7080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7080)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c994696837fe8a6b).

- [`image\gpu\glPushDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L21533)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPushDebugGroup(source := input_source; id := input_id; length := input_length; message := input_message)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2806)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_456cb9e8bb862ee4).

- [`image\gpu\glPushDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L21548)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPushDebugGroupKHR(source := input_source; id := input_id; length := input_length; message := input_message)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea09c3ff0a5776d4).

- [`image\gpu\glPushGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L26949)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPushGroupMarkerEXT(length := input_length; marker := input_marker)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7079)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b119a95ca527527d).

- [`image\gpu\glStringMarkerGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L27570)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStringMarkerGREMEDY(len := input_len; string := input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73fb423d9ea931bf).

- [`image\gpu\sg_pop_debug_group`](../../docs/core_catalog/bindings/image.lm2#L54613)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_pop_debug_group()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6292](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6292)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_37265cdaeacc12d3).

- [`image\gpu\sg_push_debug_group`](../../docs/core_catalog/bindings/image.lm2#L50796)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_push_debug_group(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6291](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6291)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_553395a61496c229).

<a id="family-diagnostics-messages"></a>
### Receiving and controlling messages

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `callback`, `userParam`, `user_data`, `ctx` | Message callback and its user data/context. Keep the data alive until the callback is removed. |
| `source`, `sources`, `type`, `types`, `severity`, `severities`, `category`, `categories`, `id`, `ids`, `count`, `enabled` | Source/type/severity/message-ID filters; enabled selects whether matching messages are enabled, and count gives entry count. |
| `message`, `messageLog`, `buf`, `bufSize`, `length`, `lengths` | Message text or log buffer, byte capacity and returned message lengths. |
| `renderer`, `str`, `x`, `y` | Renderer, text and screen coordinates for debug printing. |
| `fmt`, `varargs`, `filename`, `line_nr`, `tag`, `log_item`, `log_level` | Message format/arguments, file/line, subsystem and log item/level. |

- [`image\gpu\RenderDebugText`](../../docs/core_catalog/bindings/image.lm2#L43043)

  Draw debug text to an SDL_Renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  image\gpu\sdl\RenderDebugText(renderer := input_renderer; x := input_x; y := input_y; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_render.h:2817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2817) · [SDL_render.h:2856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2856)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9909b83c0c330c66).

- [`image\gpu\RenderDebugTextFormat`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad3ee8c3b4f8cb2b)

  Draw debug text to an SDL_Renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [SDL_render.h:2858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2858) · [SDL_render.h:2884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2884)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad3ee8c3b4f8cb2b).

- [`image\gpu\glDebugMessageCallback`](../../docs/core_catalog/bindings/image.lm2#L11229)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageCallback(callback := input_callback; userParam := input_userParam)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8465ab63cb5faf44).

- [`image\gpu\glDebugMessageCallbackAMD`](../../docs/core_catalog/bindings/image.lm2#L11193)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageCallbackAMD(callback := input_callback; userParam := input_userParam)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5719)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43461cddb74d8aad).

- [`image\gpu\glDebugMessageCallbackARB`](../../docs/core_catalog/bindings/image.lm2#L11205)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageCallbackARB(callback := input_callback; userParam := input_userParam)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3370)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f8ee3fb86ca90e6).

- [`image\gpu\glDebugMessageCallbackKHR`](../../docs/core_catalog/bindings/image.lm2#L11217)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageCallbackKHR(callback := input_callback; userParam := input_userParam)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0171df224bc5bab1).

- [`image\gpu\glDebugMessageControl`](../../docs/core_catalog/bindings/image.lm2#L12177)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageControl(source := input_source; type := input_type; severity := input_severity; count := input_count; ids := input_ids; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2802)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d13d382c10bca226).

- [`image\gpu\glDebugMessageControlARB`](../../docs/core_catalog/bindings/image.lm2#L12187)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageControlARB(source := input_source; type := input_type; severity := input_severity; count := input_count; ids := input_ids; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3368)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecf61f198be926ee).

- [`image\gpu\glDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L12158)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageControlKHR(source := input_source; type := input_type; severity := input_severity; count := input_count; ids := input_ids; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b4cc2741c92c867).

- [`image\gpu\glDebugMessageEnableAMD`](../../docs/core_catalog/bindings/image.lm2#L14319)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageEnableAMD(category := input_category; severity := input_severity; count := input_count; ids := input_ids; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5717)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f2491980211e5a7).

- [`image\gpu\glDebugMessageInsert`](../../docs/core_catalog/bindings/image.lm2#L14528)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageInsert(source := input_source; type := input_type; id := input_id; severity := input_severity; length := input_length; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2803)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37c4bacbc1125c1e).

- [`image\gpu\glDebugMessageInsertAMD`](../../docs/core_catalog/bindings/image.lm2#L14815)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageInsertAMD(category := input_category; severity := input_severity; id := input_id; length := input_length; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5ce28063105d9e6).

- [`image\gpu\glDebugMessageInsertARB`](../../docs/core_catalog/bindings/image.lm2#L14538)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageInsertARB(source := input_source; type := input_type; id := input_id; severity := input_severity; length := input_length; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a74c07ece553b95).

- [`image\gpu\glDebugMessageInsertKHR`](../../docs/core_catalog/bindings/image.lm2#L14557)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDebugMessageInsertKHR(source := input_source; type := input_type; id := input_id; severity := input_severity; length := input_length; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb3de46ff5aab074).

- [`image\gpu\glGetDebugMessageLog`](../../docs/core_catalog/bindings/image.lm2#L37810)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetDebugMessageLog(count := input_count; bufSize := input_bufSize; sources := input_sources; types := input_types; ids := input_ids; severities := input_severities; lengths := input_lengths; messageLog := input_messageLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84a649ea6bd4eebf).

- [`image\gpu\glGetDebugMessageLogAMD`](../../docs/core_catalog/bindings/image.lm2#L37867)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetDebugMessageLogAMD(count := input_count; bufSize := input_bufSize; categories := input_categories; severities := input_severities; ids := input_ids; lengths := input_lengths; message := input_message)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ebb4fbb669750fe).

- [`image\gpu\glGetDebugMessageLogARB`](../../docs/core_catalog/bindings/image.lm2#L37822)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetDebugMessageLogARB(count := input_count; bufSize := input_bufSize; sources := input_sources; types := input_types; ids := input_ids; severities := input_severities; lengths := input_lengths; messageLog := input_messageLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c1326e68d11e15a).

- [`image\gpu\glGetDebugMessageLogKHR`](../../docs/core_catalog/bindings/image.lm2#L37845)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetDebugMessageLogKHR(count := input_count; bufSize := input_bufSize; sources := input_sources; types := input_types; ids := input_ids; severities := input_severities; lengths := input_lengths; messageLog := input_messageLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2144c92a8341c85).

- [`image\gpu\glGetError`](../../docs/core_catalog/bindings/image.lm2#L44101)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetError()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl.h:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L868)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bd5ca52e65cd25b).

- [`image\gpu\sgl_context_error`](../../docs/core_catalog/bindings/image.lm2#L52137)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_context_error(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:837](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L837)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e63e39ccee0d5ee3).

- [`image\gpu\sgl_error`](../../docs/core_catalog/bindings/image.lm2#L54368)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_error()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:836](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L836)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3153398117d01318).

- [`image\gpu\slog_func`](../../docs/core_catalog/bindings/image.lm2#L52960)

  Plug this function into the 'logger.func' struct item when initializing any of the sokol headers. For instance for sokol_audio.h it would look like this:

  **Call shape:**

  ```lm2
  image\gpu\sokol\slog_func(tag := input_tag; log_level := input_log_level; log_item := input_log_item; message := input_message; line_nr := input_line_nr; filename := input_filename; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_log.h:124](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_log.h#L124) · [sokol_log.h:134](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_log.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ccf8395681f46c77).

<a id="family-diagnostics-capabilities"></a>
### Drivers and capabilities

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `name`, `index` | Requested capability/driver string and index. |
| `driverControl`, `driverControls`, `num`, `size` | Driver-control ID or output list, capacity and returned count. |
| `driverControlString`, `bufSize`, `length` | Control-description buffer, capacity and returned string length. |

- [`image\gpu\GetGPUDriver`](../../docs/core_catalog/bindings/image.lm2#L9324)

  Get the name of a built in GPU driver.

  **Result:** the name of the GPU driver with the given **index**.

  **Call shape:**

  ```lm2
  image\gpu\sdl\GetGPUDriver(index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:2448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2448) · [SDL_gpu.h:2465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2465)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b11dee73f3ca112e).

- [`image\gpu\GetNumGPUDrivers`](../../docs/core_catalog/bindings/image.lm2#L44423)

  Get the number of GPU drivers compiled into SDL.

  **Result:** the number of built in GPU drivers.

  **Call shape:**

  ```lm2
  image\gpu\sdl\GetNumGPUDrivers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_gpu.h:2437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2437) · [SDL_gpu.h:2446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2446)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30764ace3500210b).

- [`image\gpu\GetNumRenderDrivers`](../../docs/core_catalog/bindings/image.lm2#L44430)

  Get the number of 2D rendering drivers available for the current display.

  **Result:** the number of built in render drivers.

  **Call shape:**

  ```lm2
  image\gpu\sdl\GetNumRenderDrivers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_render.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L174) · [SDL_render.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91a2ffae1ecc01b5).

- [`image\gpu\GetRenderDriver`](../../docs/core_catalog/bindings/image.lm2#L9331)

  Use this function to get the name of a built in 2D rendering driver.

  **Result:** the name of the rendering driver at the requested index, or NULL
  if an invalid index was specified.

  **Call shape:**

  ```lm2
  image\gpu\sdl\GetRenderDriver(index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_render.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L194) · [SDL_render.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7aca7f490b0227d).

- [`image\gpu\glDisableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L6568)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDisableDriverControlQCOM(driverControl := input_driverControl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3832)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8a8034f3eb4d2ef).

- [`image\gpu\glEnableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L6573)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEnableDriverControlQCOM(driverControl := input_driverControl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3831)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fea27627aa57b98).

- [`image\gpu\glGetDriverControlStringQCOM`](../../docs/core_catalog/bindings/image.lm2#L37883)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetDriverControlStringQCOM(driverControl := input_driverControl; bufSize := input_bufSize; length := input_length; driverControlString := input_driverControlString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3830)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_596aa07deae38a24).

- [`image\gpu\glGetDriverControlsQCOM`](../../docs/core_catalog/bindings/image.lm2#L41626)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetDriverControlsQCOM(num := input_num; size := input_size; driverControls := input_driverControls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3829)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8bb992ef73f403d).

- [`image\gpu\glGetString`](../../docs/core_catalog/bindings/image.lm2#L3565)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetString(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L870)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5005b01d03aca8f1).

- [`image\gpu\glGetStringi`](../../docs/core_catalog/bindings/image.lm2#L20769)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetStringi(name := input_name; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1559)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fab46294236d331).

<a id="family-diagnostics-names"></a>
### Graphics-resource names

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `buffer`, `text` | SDL device, its buffer and debug name assigned to the buffer. |

- [`image\gpu\SetGPUBufferName`](../../docs/core_catalog/bindings/image.lm2#L42244)

  Sets an arbitrary string constant to label a buffer.

  **Call shape:**

  ```lm2
  image\gpu\sdl\SetGPUBufferName(device := input_device; buffer := input_buffer; text := input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.c:1431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/gpu/SDL_gpu.c#L1431) · [SDL_gpu.h:2939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2939)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d875618aea54ec70).

<a id="family-diagnostics-valid"></a>
### Subsystem validity

**Arguments**

No arguments: sg_isvalid reports whether the current Sokol graphics subsystem is initialized.

- [`image\gpu\sg_isvalid`](../../docs/core_catalog/bindings/image.lm2#L53967)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_isvalid()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gfx.h:6288](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6288)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5ba9f62d7d2ec7ef).

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
