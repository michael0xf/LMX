# Coordinates and transformations

Coordinates and transformations — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L50695) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2277) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-transforms"></a>
## Coordinates and transformations

Transforms change coordinate systems; the viewport defines the output region and the scissor rectangle limits writes. Keep the matrix, region dimensions and coordinate units consistent.

Values for an 800-by-600 viewport and an inner scissor rectangle. These structures hold parameters for the graphics method.

```lmx
Viewport:
    int: x 0
    int: y 0
    int: width 800
    int: height 600

Scissor:
    int: x 100
    int: y 50
    int: width 200
    int: height 150
```

<a id="family-transforms-viewport"></a>
### Viewport and scissor

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `width`, `height`, `w`, `h`, `left`, `bottom`, `v`, `viewport`, `scissor` | Viewport/scissor origin and dimensions, separately or in a structure/array, using render-target coordinates. |
| `first`, `count`, `index`, `gpu` | First viewport, consecutive region count, individual region index or GPU. |
| `render_pass`, `cb`, `origin_top_left` | Render pass/command buffer and whether the origin is top-left. |
| `xcoeff`, `ycoeff` | Per-axis viewport-correction coefficients. |

- [`image\gpu\SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L42680)

  Sets the current scissor state on a command buffer.

  **Call shape:**

  ```lm2
  image\gpu\sdl\SetGPUScissor(render_pass := input_render_pass; scissor := input_scissor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:3316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3316) · [SDL_gpu.h:3324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3324)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_351edea5ef675107).

- [`image\gpu\SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L42654)

  Sets the current viewport state on a command buffer.

  **Call shape:**

  ```lm2
  image\gpu\sdl\SetGPUViewport(render_pass := input_render_pass; viewport := input_viewport)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:3304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3304) · [SDL_gpu.h:3312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3312)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_990fc23d2f0fa137).

- [`image\gpu\glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L39391)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMulticastScissorArrayvNVX(gpu := input_gpu; first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9816)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be8af08240e28906).

- [`image\gpu\glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L39375)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMulticastViewportArrayvNVX(gpu := input_gpu; first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9814)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f6cc2075399c7de).

- [`image\gpu\glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/image.lm2#L38898)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMulticastViewportPositionWScaleNVX(gpu := input_gpu; index := input_index; xcoeff := input_xcoeff; ycoeff := input_ycoeff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9815)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_744ff04aff94a034).

- [`image\gpu\glScissor`](../../docs/core_catalog/bindings/image.lm2#L25353)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissor(x := input_x; y := input_y; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L825)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76b1bb012cfefc12).

- [`image\gpu\glScissorArrayv`](../../docs/core_catalog/bindings/image.lm2#L37449)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissorArrayv(first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59ad89ba04c3e047).

- [`image\gpu\glScissorArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L37469)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissorArrayvNV(first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3739)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09c69453404b3d1c).

- [`image\gpu\glScissorArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L37476)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissorArrayvOES(first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L779)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d857a4fbd25c24fa).

- [`image\gpu\glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L37456)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissorExclusiveArrayvNV(first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11349)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_74e10a321ac06215).

- [`image\gpu\glScissorExclusiveNV`](../../docs/core_catalog/bindings/image.lm2#L25338)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissorExclusiveNV(x := input_x; y := input_y; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11348)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4ae57719af57dbb).

- [`image\gpu\glScissorIndexed`](../../docs/core_catalog/bindings/image.lm2#L34911)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissorIndexed(index := input_index; left := input_left; bottom := input_bottom; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2312)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09f0ae7c91b1d2b2).

- [`image\gpu\glScissorIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L34928)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissorIndexedNV(index := input_index; left := input_left; bottom := input_bottom; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3740)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a56ddfaf95a65b0a).

- [`image\gpu\glScissorIndexedOES`](../../docs/core_catalog/bindings/image.lm2#L34937)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissorIndexedOES(index := input_index; left := input_left; bottom := input_bottom; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71aefafcdde57300).

- [`image\gpu\glScissorIndexedv`](../../docs/core_catalog/bindings/image.lm2#L40539)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissorIndexedv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2313)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efef9609c2e2c68d).

- [`image\gpu\glScissorIndexedvNV`](../../docs/core_catalog/bindings/image.lm2#L40622)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissorIndexedvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3741)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7e46c86e270cc1c).

- [`image\gpu\glScissorIndexedvOES`](../../docs/core_catalog/bindings/image.lm2#L40628)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScissorIndexedvOES(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L781)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8aad921febdd29a2).

- [`image\gpu\glViewport`](../../docs/core_catalog/bindings/image.lm2#L25361)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glViewport(x := input_x; y := input_y; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L915)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea06f3e35a61e3f5).

- [`image\gpu\glViewportArrayv`](../../docs/core_catalog/bindings/image.lm2#L37319)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glViewportArrayv(first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2308)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32f4ea19a7d44d17).

- [`image\gpu\glViewportArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L37346)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glViewportArrayvNV(first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3736)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54646a04d2e1c014).

- [`image\gpu\glViewportArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L37353)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glViewportArrayvOES(first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L776)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85747f09a58eb85a).

- [`image\gpu\glViewportIndexedf`](../../docs/core_catalog/bindings/image.lm2#L33187)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glViewportIndexedf(index := input_index; x := input_x; y := input_y; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2309)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_306402e52fc437c1).

- [`image\gpu\glViewportIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L33204)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glViewportIndexedfNV(index := input_index; x := input_x; y := input_y; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3737)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c478ee3a85295a3).

- [`image\gpu\glViewportIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L33213)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glViewportIndexedfOES(index := input_index; x := input_x; y := input_y; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L777)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db7ac86be835a5f3).

- [`image\gpu\glViewportIndexedfv`](../../docs/core_catalog/bindings/image.lm2#L40439)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glViewportIndexedfv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2310)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86dcef32980d62e3).

- [`image\gpu\glViewportIndexedfvNV`](../../docs/core_catalog/bindings/image.lm2#L40450)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glViewportIndexedfvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73c3083a2e9ae903).

- [`image\gpu\glViewportIndexedfvOES`](../../docs/core_catalog/bindings/image.lm2#L40456)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glViewportIndexedfvOES(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0da1d044b089a2d4).

- [`image\gpu\glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/image.lm2#L33109)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glViewportPositionWScaleNV(index := input_index; xcoeff := input_xcoeff; ycoeff := input_ycoeff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9993)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbb46f0171d8c85e).

- [`image\gpu\scb_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L53182)

  record apply-viewport command (integer variant)

  **Call shape:**

  ```lm2
  image\gpu\sokol\scb_apply_viewport(cb := input_cb; x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_cmdbuf.h:417](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L417) · [sokol_cmdbuf.h:418](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5d0e3812176532b4).

- [`image\gpu\scb_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L53106)

  record apply-viewport command (float variant)

  **Call shape:**

  ```lm2
  image\gpu\sokol\scb_apply_viewportf(cb := input_cb; x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_cmdbuf.h:419](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L419) · [sokol_cmdbuf.h:420](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8f6b065fa88c7568).

- [`image\gpu\sg_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L53836)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_apply_viewport(x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6312](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6312)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fbde6b549d6a895c).

- [`image\gpu\sg_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L53618)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_apply_viewportf(x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gfx.h:6313](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6313)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b8ac36f1eb9b01b3).

- [`image\gpu\sgl_viewport`](../../docs/core_catalog/bindings/image.lm2#L53811)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_viewport(x := input_x; y := input_y; w := input_w; h := input_h; origin_top_left := input_origin_top_left)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:863](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L863)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6d7c8c06e2cf9134).

- [`image\gpu\sgl_viewportf`](../../docs/core_catalog/bindings/image.lm2#L53593)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_viewportf(x := input_x; y := input_y; w := input_w; h := input_h; origin_top_left := input_origin_top_left)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:864](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L864)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ca2b1b2fbbae3085).

<a id="family-transforms-matrix"></a>
### Matrices and transform stack

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `m`, `matrix`, `transform` | Transform matrix; Load replaces the current matrix, while Mult multiplies it by the supplied matrix. |
| `mode`, `matrixMode`, `target`, `index`, `indices`, `size`, `address` | Matrix-stack/palette selection, index or index array, and matrix address for a query. |
| `x`, `y`, `z`, `angle` | Per-axis translation/scale, or rotation axis and angle. glRotate uses degrees. |
| `left`, `right`, `bottom`, `top`, `zNear`, `zFar` | Projection-volume bounds. |
| `pname`, `params`, `mantissa`, `exponent` | Selected matrix/property and outputs; fixed-point matrix queries return mantissas and exponents separately. |

- [`image\gpu\glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/image.lm2#L5544)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCurrentPaletteMatrixARB(index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3980)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4aaacbd352152e81).

- [`image\gpu\glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/image.lm2#L21347)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetTrackMatrixivNV(target := input_target; address := input_address; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12091)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cada34454d83f9f2).

- [`image\gpu\glLoadIdentity`](../../docs/core_catalog/bindings/image.lm2#L44356)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLoadIdentity()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L922)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf2c5410693e72f6).

- [`image\gpu\glLoadMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8144)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLoadMatrixd(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L924)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92791e268cf7d482).

- [`image\gpu\glLoadMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8516)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLoadMatrixf(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L925)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a67a5ce60d961614).

- [`image\gpu\glLoadMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8404)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLoadMatrixxOES(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5543)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df71ba893e9b1959).

- [`image\gpu\glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8083)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixd(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2792)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_990ff1934328b521).

- [`image\gpu\glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L8130)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixdARB(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4899)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67fab33c3c73495e).

- [`image\gpu\glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8440)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixf(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2794)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_020df8f2f183ce73).

- [`image\gpu\glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L8502)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixfARB(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_685fa3510c08c6d7).

- [`image\gpu\glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8409)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixxOES(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5584)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_322066f797d704d5).

- [`image\gpu\glMatrixFrustumEXT`](../../docs/core_catalog/bindings/image.lm2#L11792)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixFrustumEXT(mode := input_mode; left := input_left; right := input_right; bottom := input_bottom; top := input_top; zNear := input_zNear; zFar := input_zFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7366)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a93d994a2172bab8).

- [`image\gpu\glMatrixIndexubvARB`](../../docs/core_catalog/bindings/image.lm2#L26550)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixIndexubvARB(size := input_size; indices := input_indices)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3981)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01526a460b616017).

- [`image\gpu\glMatrixIndexuivARB`](../../docs/core_catalog/bindings/image.lm2#L26573)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixIndexuivARB(size := input_size; indices := input_indices)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_932059093bb0b027).

- [`image\gpu\glMatrixIndexusvARB`](../../docs/core_catalog/bindings/image.lm2#L26596)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixIndexusvARB(size := input_size; indices := input_indices)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3982)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50fa55e57783c998).

- [`image\gpu\glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L23193)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixLoad3x2fNV(matrixMode := input_matrixMode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78b6f6f7978eac17).

- [`image\gpu\glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23199)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixLoad3x3fNV(matrixMode := input_matrixMode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11089)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6f7c2a39167ff95).

- [`image\gpu\glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/image.lm2#L3465)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixLoadIdentityEXT(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7359)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_669d30ebefd91f79).

- [`image\gpu\glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23205)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixLoadTranspose3x3fNV(matrixMode := input_matrixMode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11090)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd701296980d4978).

- [`image\gpu\glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L22995)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixLoadTransposedEXT(mode := input_mode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7454)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e1ec3fb2f8385c1).

- [`image\gpu\glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L23234)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixLoadTransposefEXT(mode := input_mode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2f22b038094880b).

- [`image\gpu\glMatrixLoaddEXT`](../../docs/core_catalog/bindings/image.lm2#L23001)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixLoaddEXT(mode := input_mode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7356)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09757bcd16b48d84).

- [`image\gpu\glMatrixLoadfEXT`](../../docs/core_catalog/bindings/image.lm2#L23240)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixLoadfEXT(mode := input_mode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7355)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_157d9d7af896c94a).

- [`image\gpu\glMatrixMode`](../../docs/core_catalog/bindings/image.lm2#L3536)

  Transformation

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixMode(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L901) · [SDL_opengl.h:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L905)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_507b59813c4fb107).

- [`image\gpu\glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L23211)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixMult3x2fNV(matrixMode := input_matrixMode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11091)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b86b99784b4e7f27).

- [`image\gpu\glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23217)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixMult3x3fNV(matrixMode := input_matrixMode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b30e3b9b759da3e).

- [`image\gpu\glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23223)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixMultTranspose3x3fNV(matrixMode := input_matrixMode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f934e64ea2295729).

- [`image\gpu\glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L23007)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixMultTransposedEXT(mode := input_mode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7456)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1743660f19348c8).

- [`image\gpu\glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L23246)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixMultTransposefEXT(mode := input_mode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7455)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1af185071ad5ac20).

- [`image\gpu\glMatrixMultdEXT`](../../docs/core_catalog/bindings/image.lm2#L23013)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixMultdEXT(mode := input_mode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7358)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_173af8ad726e9e85).

- [`image\gpu\glMatrixMultfEXT`](../../docs/core_catalog/bindings/image.lm2#L23252)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixMultfEXT(mode := input_mode; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7357)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5049ff2d685e65cc).

- [`image\gpu\glMatrixOrthoEXT`](../../docs/core_catalog/bindings/image.lm2#L11803)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixOrthoEXT(mode := input_mode; left := input_left; right := input_right; bottom := input_bottom; top := input_top; zNear := input_zNear; zFar := input_zFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7367)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7586cd2476c0ba02).

- [`image\gpu\glMatrixPopEXT`](../../docs/core_catalog/bindings/image.lm2#L3470)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixPopEXT(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7368)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_654c1277979658b4).

- [`image\gpu\glMatrixPushEXT`](../../docs/core_catalog/bindings/image.lm2#L3475)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixPushEXT(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef3b38e471f53ed4).

- [`image\gpu\glMatrixRotatedEXT`](../../docs/core_catalog/bindings/image.lm2#L11727)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixRotatedEXT(mode := input_mode; angle := input_angle; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7361)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_450a6c12ccdac47f).

- [`image\gpu\glMatrixRotatefEXT`](../../docs/core_catalog/bindings/image.lm2#L16717)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixRotatefEXT(mode := input_mode; angle := input_angle; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7360)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa144613950d2b74).

- [`image\gpu\glMatrixScaledEXT`](../../docs/core_catalog/bindings/image.lm2#L11648)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixScaledEXT(mode := input_mode; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c905a455e4054eb).

- [`image\gpu\glMatrixScalefEXT`](../../docs/core_catalog/bindings/image.lm2#L16638)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixScalefEXT(mode := input_mode; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7362)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2b40cd1ad74f76b).

- [`image\gpu\glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/image.lm2#L11656)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixTranslatedEXT(mode := input_mode; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7365)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40518710624739d2).

- [`image\gpu\glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/image.lm2#L16646)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMatrixTranslatefEXT(mode := input_mode; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7099ebf98e674113).

- [`image\gpu\glMultMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8149)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultMatrixd(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L927)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab110b82618623d8).

- [`image\gpu\glMultMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8521)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultMatrixf(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L928)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b220b16a5021bee4).

- [`image\gpu\glMultMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8414)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultMatrixxOES(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5546)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51bf0aecbb7b77fb).

- [`image\gpu\glMultTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8088)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixd(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2796)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c59bf0e175e4e42).

- [`image\gpu\glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L8135)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixdARB(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4901)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40bc02e251781a05).

- [`image\gpu\glMultTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8445)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixf(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2798)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21797f4b6f035bc8).

- [`image\gpu\glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L8507)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixfARB(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4900)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dcca8edbc01055a).

- [`image\gpu\glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8419)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixxOES(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5589)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbf5c53d0e13982a).

- [`image\gpu\glPopMatrix`](../../docs/core_catalog/bindings/image.lm2#L44372)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPopMatrix()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L920)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2adb746e2a86885).

- [`image\gpu\glPushMatrix`](../../docs/core_catalog/bindings/image.lm2#L44382)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPushMatrix()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L918)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c56b506bf5f4d16e).

- [`image\gpu\glTrackMatrixNV`](../../docs/core_catalog/bindings/image.lm2#L21212)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTrackMatrixNV(target := input_target; address := input_address; matrix := input_matrix; transform := input_transform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12105)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f40730b0ef504cb).

- [`image\gpu\sgl_load_identity`](../../docs/core_catalog/bindings/image.lm2#L54692)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_load_identity()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:882](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L882)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e6ea5810975c532d).

- [`image\gpu\sgl_load_matrix`](../../docs/core_catalog/bindings/image.lm2#L50840)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_load_matrix(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:883](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L883)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_114204db07b44085).

- [`image\gpu\sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L50845)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_load_transpose_matrix(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:884](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L884)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_52ab74fe47b08481).

- [`image\gpu\sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/image.lm2#L54698)

  matrix stack functions

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_modelview()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:878](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L878) · [sokol_gl.h:879](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L879)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f2c03cdfe2596e14).

- [`image\gpu\sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/image.lm2#L54703)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_projection()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:880](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L880)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_80f250092446b22c).

- [`image\gpu\sgl_mult_matrix`](../../docs/core_catalog/bindings/image.lm2#L50850)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_mult_matrix(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:885](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L885)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1390ad21c9340cb8).

- [`image\gpu\sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L50855)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_mult_transpose_matrix(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:886](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L886)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e4783de7923e0a49).

- [`image\gpu\sgl_pop_matrix`](../../docs/core_catalog/bindings/image.lm2#L54713)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_pop_matrix()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:895](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L895)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ab7cd9c4a2056b1a).

- [`image\gpu\sgl_push_matrix`](../../docs/core_catalog/bindings/image.lm2#L54723)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_push_matrix()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sokol_gl.h:894](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L894)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5107f3af15bbc6e2).

- [`image\gpu\glQueryMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L41599)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glQueryMatrixxOES(mantissa := input_mantissa; exponent := input_exponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5635)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5b41173fa916076).

<a id="family-transforms-projection"></a>
### Projection and coordinate transforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `l`, `r`, `b`, `t` | Left/right and bottom/top projection-volume boundaries. |
| `near_val`, `far_val`, `z_near`, `z_far`, `n`, `f` | Near and far clipping planes. |
| `fov_y`, `aspect` | Vertical field of view and viewport width/height ratio. sgl_perspective uses radians. |
| `angle`, `angle_rad`, `x`, `y`, `z` | Rotation angle/axis, or translation/scale components. angle_rad is radians; glRotate takes degrees. |

- [`image\gpu\glFrustum`](../../docs/core_catalog/bindings/image.lm2#L2886)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFrustum(left := input_left; right := input_right; bottom := input_bottom; top := input_top; near_val := input_near_val; far_val := input_far_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L911)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9347509ba1b2c7f0).

- [`image\gpu\glFrustumfOES`](../../docs/core_catalog/bindings/image.lm2#L4552)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFrustumfOES(l := input_l; r := input_r; b := input_b; t := input_t; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5657)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9556ab7f07f056f5).

- [`image\gpu\glFrustumxOES`](../../docs/core_catalog/bindings/image.lm2#L4117)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFrustumxOES(l := input_l; r := input_r; b := input_b; t := input_t; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5533)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be6fa2e16c517a55).

- [`image\gpu\glOrtho`](../../docs/core_catalog/bindings/image.lm2#L2896)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glOrtho(left := input_left; right := input_right; bottom := input_bottom; top := input_top; near_val := input_near_val; far_val := input_far_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L907)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7ae7f750ef3665c).

- [`image\gpu\glOrthofOES`](../../docs/core_catalog/bindings/image.lm2#L4562)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glOrthofOES(l := input_l; r := input_r; b := input_b; t := input_t; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5659)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_582d2da20de94d6d).

- [`image\gpu\glOrthoxOES`](../../docs/core_catalog/bindings/image.lm2#L4127)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glOrthoxOES(l := input_l; r := input_r; b := input_b; t := input_t; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5549)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fcbad0b99a280a6).

- [`image\gpu\glRotated`](../../docs/core_catalog/bindings/image.lm2#L2813)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRotated(angle := input_angle; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L930)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_037d79f0f329f1e3).

- [`image\gpu\glRotatef`](../../docs/core_catalog/bindings/image.lm2#L4415)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRotatef(angle := input_angle; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L932)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66b57e5494625f3a).

- [`image\gpu\glRotatexOES`](../../docs/core_catalog/bindings/image.lm2#L4069)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRotatexOES(angle := input_angle; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41abffb3c5d96898).

- [`image\gpu\glScaled`](../../docs/core_catalog/bindings/image.lm2#L3140)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScaled(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L935)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91dcff622fea147c).

- [`image\gpu\glScalef`](../../docs/core_catalog/bindings/image.lm2#L5189)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScalef(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L936)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d539f82c917a6273).

- [`image\gpu\glScalexOES`](../../docs/core_catalog/bindings/image.lm2#L4370)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glScalexOES(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5554)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bb30aaf0543ef61).

- [`image\gpu\glTranslated`](../../docs/core_catalog/bindings/image.lm2#L3147)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTranslated(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L938)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed20c1ae7c563253).

- [`image\gpu\glTranslatef`](../../docs/core_catalog/bindings/image.lm2#L5196)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTranslatef(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L939)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37e42a9992b101c3).

- [`image\gpu\glTranslatexOES`](../../docs/core_catalog/bindings/image.lm2#L4377)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTranslatexOES(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5559)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57b028184627d62e).

- [`image\gpu\sgl_frustum`](../../docs/core_catalog/bindings/image.lm2#L52456)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_frustum(l := input_l; r := input_r; b := input_b; t := input_t; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:890](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L890)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6e054836e5104b3c).

- [`image\gpu\sgl_ortho`](../../docs/core_catalog/bindings/image.lm2#L52466)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_ortho(l := input_l; r := input_r; b := input_b; t := input_t; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:891](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_051856950e7a1a62).

- [`image\gpu\sgl_rotate`](../../docs/core_catalog/bindings/image.lm2#L52365)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_rotate(angle_rad := input_angle_rad; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:887](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L887)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b373d66068341da0).

- [`image\gpu\sgl_scale`](../../docs/core_catalog/bindings/image.lm2#L52709)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_scale(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:888](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L888)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f57fcb274e8f8044).

- [`image\gpu\sgl_translate`](../../docs/core_catalog/bindings/image.lm2#L52716)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_translate(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:889](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L889)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_76b55558e06d95e2).

- [`image\gpu\sgl_perspective`](../../docs/core_catalog/bindings/image.lm2#L52438)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_perspective(fov_y := input_fov_y; aspect := input_aspect; z_near := input_z_near; z_far := input_z_far)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:892](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L892)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c46cb4ddf352ce7a).

<a id="family-transforms-raster-position"></a>
### Raster-data position

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Raster position as components or an array. RasterPos applies current matrices; WindowPos specifies window coordinates directly. |

- [`image\gpu\glRasterPos2d`](../../docs/core_catalog/bindings/image.lm2#L3087)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos2d(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57135c5021e73743).

- [`image\gpu\glRasterPos2dv`](../../docs/core_catalog/bindings/image.lm2#L8257)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos2dv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db2d3fecf672ce7c).

- [`image\gpu\glRasterPos2f`](../../docs/core_catalog/bindings/image.lm2#L5136)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos2f(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0068f932eb6330e8).

- [`image\gpu\glRasterPos2fv`](../../docs/core_catalog/bindings/image.lm2#L8706)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos2fv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c7854fc84cfef5b).

- [`image\gpu\glRasterPos2i`](../../docs/core_catalog/bindings/image.lm2#L5835)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos2i(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90ba56476e154b1e).

- [`image\gpu\glRasterPos2iv`](../../docs/core_catalog/bindings/image.lm2#L8942)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos2iv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66d5ad4f62d128c5).

- [`image\gpu\glRasterPos2s`](../../docs/core_catalog/bindings/image.lm2#L6144)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos2s(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1119)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_929eb8fc947c617a).

- [`image\gpu\glRasterPos2sv`](../../docs/core_catalog/bindings/image.lm2#L9091)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos2sv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7142213d24d27030).

- [`image\gpu\glRasterPos2xOES`](../../docs/core_catalog/bindings/image.lm2#L4344)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos2xOES(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0efa136192d18fa1).

- [`image\gpu\glRasterPos2xvOES`](../../docs/core_catalog/bindings/image.lm2#L8350)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos2xvOES(coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5605)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d40fa24979b19c88).

- [`image\gpu\glRasterPos3d`](../../docs/core_catalog/bindings/image.lm2#L3133)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos3d(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7f8cab4b09448bf).

- [`image\gpu\glRasterPos3dv`](../../docs/core_catalog/bindings/image.lm2#L8262)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos3dv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1136)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_601984ca69d1b677).

- [`image\gpu\glRasterPos3f`](../../docs/core_catalog/bindings/image.lm2#L5182)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos3f(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1122)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fef497fc9e2f6483).

- [`image\gpu\glRasterPos3fv`](../../docs/core_catalog/bindings/image.lm2#L8711)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos3fv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1137)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b26866dc3eb243ef).

- [`image\gpu\glRasterPos3i`](../../docs/core_catalog/bindings/image.lm2#L5881)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos3i(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11b741d489d00fe3).

- [`image\gpu\glRasterPos3iv`](../../docs/core_catalog/bindings/image.lm2#L8947)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos3iv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df92b39f5106b15a).

- [`image\gpu\glRasterPos3s`](../../docs/core_catalog/bindings/image.lm2#L6190)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos3s(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1124)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55811f7fde16d376).

- [`image\gpu\glRasterPos3sv`](../../docs/core_catalog/bindings/image.lm2#L9096)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos3sv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ee09ce7e3ce85d5).

- [`image\gpu\glRasterPos3xOES`](../../docs/core_catalog/bindings/image.lm2#L4363)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos3xOES(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5606)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5517e3b722dd1ee1).

- [`image\gpu\glRasterPos3xvOES`](../../docs/core_catalog/bindings/image.lm2#L8355)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos3xvOES(coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5607)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5b602ff09e0ab2b).

- [`image\gpu\glRasterPos4d`](../../docs/core_catalog/bindings/image.lm2#L3184)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos4d(x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4ea488cfc1bc8d9).

- [`image\gpu\glRasterPos4dv`](../../docs/core_catalog/bindings/image.lm2#L8267)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos4dv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68ac8419540a2598).

- [`image\gpu\glRasterPos4f`](../../docs/core_catalog/bindings/image.lm2#L5233)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos4f(x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1127)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_776996f869b3aa00).

- [`image\gpu\glRasterPos4fv`](../../docs/core_catalog/bindings/image.lm2#L8716)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos4fv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1142)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d48c6d4b36423661).

- [`image\gpu\glRasterPos4i`](../../docs/core_catalog/bindings/image.lm2#L5918)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos4i(x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b71febdf54a592f5).

- [`image\gpu\glRasterPos4iv`](../../docs/core_catalog/bindings/image.lm2#L8952)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos4iv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_134675e96679f259).

- [`image\gpu\glRasterPos4s`](../../docs/core_catalog/bindings/image.lm2#L6227)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos4s(x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4244e1895fde2cad).

- [`image\gpu\glRasterPos4sv`](../../docs/core_catalog/bindings/image.lm2#L9101)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos4sv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2eab46f86171edf0).

- [`image\gpu\glRasterPos4xOES`](../../docs/core_catalog/bindings/image.lm2#L4399)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos4xOES(x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5608)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5cc8b78847603067).

- [`image\gpu\glRasterPos4xvOES`](../../docs/core_catalog/bindings/image.lm2#L8360)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterPos4xvOES(coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5609)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aadf8e95f34db28c).

<a id="family-transforms-camera"></a>
### Camera, angles and aspect-fit regions

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `eye_x`, `eye_y`, `eye_z`, `center_x`, `center_y`, `center_z`, `up_x`, `up_y`, `up_z` | Camera position, look-at point and up vector for a view matrix. |
| `deg`, `rad` | Angle to convert between degrees and radians. |
| `width`, `height`, `desc` | Source dimensions and fit-to-target settings. |

- [`image\gpu\sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L52475)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_deg(rad := input_rad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:835](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L835)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1b1e43f67d853d6d).

- [`image\gpu\sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L52424)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_lookat(eye_x := input_eye_x; eye_y := input_eye_y; eye_z := input_eye_z; center_x := input_center_x; center_y := input_center_y; center_z := input_center_z; up_x := input_up_x; up_y := input_up_y; up_z := input_up_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:893](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L893)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_60f40314cb1fe33a).

- [`image\gpu\sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L52374)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_rad(deg := input_deg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:834](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L834)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4faca2e3f5517be9).

- [`image\gpu\slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L53785)

  compute viewport for 'letterboxing' fixed-aspect content in a variable-aspect framebuffer

  **Call shape:**

  ```lm2
  image\gpu\sokol\slbx_letterbox(width := input_width; height := input_height; desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_letterbox.h:173](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_letterbox.h#L173) · [sokol_letterbox.h:174](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_letterbox.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ae8f8b92a0a336f2).

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
