# Color, depth and raster state — 1

Color, depth and raster state — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2277) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-raster-state"></a>
## Color, depth and raster state

Raster state determines which fragments pass the tests and how their color reaches the result. Color, blending, depth and stencil settings work with the selected geometry and render target.

<a id="family-raster-state-depth"></a>
### Depth and stencil

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `func`, `face` | Depth/stencil comparison function and primitive face. frontfunc/backfunc sets separate face tests. |
| `reference` | Stencil reference and mask of compared or writable bits. |
| `near_val`, `far_val`, `zNear`, `zFar`, `zmin`, `zmax`, `n`, `f`, `v` | Near/far depth-range bounds or an array of ranges. |
| `first`, `count`, `index` | First viewport, range count and an individual viewport index. |
| `d`, `depth`, `s` | Depth/stencil clear value, or clear-extension tag and its bit count. |
| `flag`, `render_pass` | Depth-write enable flag, or SDL pass whose stencil reference is set. |

- [`image\gpu\SetGPUStencilReference`](../../docs/core_catalog/bindings/image.lm2#L42642)

  Sets the current stencil reference value on a command buffer.

  **Call shape:**

  ```lm2
  image\gpu\sdl\SetGPUStencilReference(render_pass := input_render_pass; reference := input_reference)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:3343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3343) · [SDL_gpu.h:3351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b78b409cca7aa9c5).

- [`image\gpu\glActiveStencilFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L3353)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glActiveStencilFaceEXT(face := input_face)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8565)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d3e8a71a9714967).

- [`image\gpu\glClearDepth`](../../docs/core_catalog/bindings/image.lm2#L2731)

  Depth Buffer

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearDepth(depth := input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L879) · [SDL_opengl.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L883)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3de5b7a742d010ba).

- [`image\gpu\glClearDepthdNV`](../../docs/core_catalog/bindings/image.lm2#L2858)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearDepthdNV(depth := input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10154)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a0d122206aa248c).

- [`image\gpu\glClearDepthf`](../../docs/core_catalog/bindings/image.lm2#L4466)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearDepthf(d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2234)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f8543e943cd7703f).

- [`image\gpu\glClearDepthfOES`](../../docs/core_catalog/bindings/image.lm2#L2763)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearDepthfOES(depth := input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5654)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e3c0b6d581ef3ff).

- [`image\gpu\glClearDepthxOES`](../../docs/core_catalog/bindings/image.lm2#L4087)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearDepthxOES(depth := input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05bf58a8932bfcd8).

- [`image\gpu\glClearStencil`](../../docs/core_catalog/bindings/image.lm2#L5729)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearStencil(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0923adc96b0d9b11).

- [`image\gpu\glDepthBoundsEXT`](../../docs/core_catalog/bindings/image.lm2#L2753)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthBoundsEXT(zmin := input_zmin; zmax := input_zmax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7090)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_873e29bae078075d).

- [`image\gpu\glDepthBoundsdNV`](../../docs/core_catalog/bindings/image.lm2#L3214)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthBoundsdNV(zmin := input_zmin; zmax := input_zmax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10155)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14e6f840c0551fe9).

- [`image\gpu\glDepthFunc`](../../docs/core_catalog/bindings/image.lm2#L3395)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthFunc(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L885)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae2d6f4667d2593c).

- [`image\gpu\glDepthMask`](../../docs/core_catalog/bindings/image.lm2#L2483)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthMask(flag := input_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L887)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1bccc29a9c295b2).

- [`image\gpu\glDepthRange`](../../docs/core_catalog/bindings/image.lm2#L2742)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRange(near_val := input_near_val; far_val := input_far_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L889)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_431a4040f573a430).

- [`image\gpu\glDepthRangeArraydvNV`](../../docs/core_catalog/bindings/image.lm2#L37208)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangeArraydvNV(first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5194)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef3c2fb73cdd79c1).

- [`image\gpu\glDepthRangeArrayfvNV`](../../docs/core_catalog/bindings/image.lm2#L37332)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangeArrayfvNV(first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3742)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03893a2c9553e9b3).

- [`image\gpu\glDepthRangeArrayfvOES`](../../docs/core_catalog/bindings/image.lm2#L37339)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangeArrayfvOES(first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L782)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50514acfa5c095a1).

- [`image\gpu\glDepthRangeArrayv`](../../docs/core_catalog/bindings/image.lm2#L37215)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangeArrayv(first := input_first; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86505d17345af217).

- [`image\gpu\glDepthRangeIndexed`](../../docs/core_catalog/bindings/image.lm2#L28484)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexed(index := input_index; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2315)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcb0097f645bec6a).

- [`image\gpu\glDepthRangeIndexeddNV`](../../docs/core_catalog/bindings/image.lm2#L28491)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexeddNV(index := input_index; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ac649bf61260ad2).

- [`image\gpu\glDepthRangeIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L33062)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexedfNV(index := input_index; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3743)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53713ceb0be96711).

- [`image\gpu\glDepthRangeIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L33069)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexedfOES(index := input_index; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L783)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2e7866d38f8acb8).

- [`image\gpu\glDepthRangedNV`](../../docs/core_catalog/bindings/image.lm2#L3203)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangedNV(zNear := input_zNear; zFar := input_zFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10153)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e35b8774de0fdf73).

- [`image\gpu\glDepthRangef`](../../docs/core_catalog/bindings/image.lm2#L4631)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangef(n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2233)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05715a8c7ac17fec).

- [`image\gpu\glDepthRangefOES`](../../docs/core_catalog/bindings/image.lm2#L2774)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangefOES(n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5656)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_568a7ce1dde3884d).

- [`image\gpu\glDepthRangexOES`](../../docs/core_catalog/bindings/image.lm2#L4138)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDepthRangexOES(n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5530)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2796db04f07b400).

- [`image\gpu\glResolveDepthValuesNV`](../../docs/core_catalog/bindings/image.lm2#L44283)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glResolveDepthValuesNV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:11333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11333)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b4db42cc256ee5e9).

<a id="family-raster-state-blend"></a>
### Blending and alpha

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `func`, `ref` | Alpha-test comparison function and reference alpha. |
| `mode`, `factor` | Alpha-combination/blending mode and selected operation factor. |

- [`image\gpu\glAlphaFunc`](../../docs/core_catalog/bindings/image.lm2#L11558)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glAlphaFunc(func := input_func; ref := input_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L797)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb4c4adf41be3042).

- [`image\gpu\glAlphaFuncQCOM`](../../docs/core_catalog/bindings/image.lm2#L11569)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glAlphaFuncQCOM(func := input_func; ref := input_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7629c75708fc740).

- [`image\gpu\glAlphaFuncxOES`](../../docs/core_catalog/bindings/image.lm2#L16295)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glAlphaFuncxOES(func := input_func; ref := input_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_566335281fb6b6bd).

- [`image\gpu\glAlphaToCoverageDitherControlNV`](../../docs/core_catalog/bindings/image.lm2#L3450)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glAlphaToCoverageDitherControlNV(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9858)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_587fd732c17e0cb8).

- [`image\gpu\glGlobalAlphaFactorbSUN`](../../docs/core_catalog/bindings/image.lm2#L2559)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorbSUN(factor := input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13049)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b250577348a46f3).

- [`image\gpu\glGlobalAlphaFactordSUN`](../../docs/core_catalog/bindings/image.lm2#L2867)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactordSUN(factor := input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13053)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87502bd702c1bda8).

- [`image\gpu\glGlobalAlphaFactorfSUN`](../../docs/core_catalog/bindings/image.lm2#L4486)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorfSUN(factor := input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13052)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3943e5b50aefb63).

- [`image\gpu\glGlobalAlphaFactoriSUN`](../../docs/core_catalog/bindings/image.lm2#L5501)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactoriSUN(factor := input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13051)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efc11e68ed89a344).

- [`image\gpu\glGlobalAlphaFactorsSUN`](../../docs/core_catalog/bindings/image.lm2#L5973)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorsSUN(factor := input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13050)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07b7730f07be69f8).

- [`image\gpu\glGlobalAlphaFactorubSUN`](../../docs/core_catalog/bindings/image.lm2#L6334)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorubSUN(factor := input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_039900b5ba7e15a9).

- [`image\gpu\glGlobalAlphaFactoruiSUN`](../../docs/core_catalog/bindings/image.lm2#L6582)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactoruiSUN(factor := input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13056)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f6d05e58e70e859).

- [`image\gpu\glGlobalAlphaFactorusSUN`](../../docs/core_catalog/bindings/image.lm2#L7802)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorusSUN(factor := input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13055)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33a9fb27d4263ee3).

<a id="family-raster-state-lighting"></a>
### Lighting and materials

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `light`, `face`, `pname`, `param`, `params` | Light index or material face, property selector and value/component array. |
| `mode`, `coord`, `fog`, `value` | Lighting/fog mode and fog coordinate or value. |
| `points`, `type`, `stride`, `n` | Fog-coordinate array, component type and byte stride; n counts fog-function table entries. |
| `device`, `allowed_frames_in_flight` | SDL device and allowed frames in flight, limiting presentation latency. |

- [`image\gpu\SetGPUAllowedFramesInFlight`](../../docs/core_catalog/bindings/image.lm2#L42099)

  Configures the maximum allowed number of frames in flight.

  **Result:** true if successful, false on error; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  image\gpu\sdl\SetGPUAllowedFramesInFlight(device := input_device; allowed_frames_in_flight := input_allowed_frames_in_flight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:4198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4198) · [SDL_gpu.h:4223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4223)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_347235a1e1c2b617).

- [`image\gpu\glBindLightParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L3415)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBindLightParameterEXT(light := input_light; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8d866507a70c201).

- [`image\gpu\glBindMaterialParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L3364)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBindMaterialParameterEXT(face := input_face; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9312)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7f9f5506847451f).

- [`image\gpu\glColorMaterial`](../../docs/core_catalog/bindings/image.lm2#L3304)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorMaterial(face := input_face; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1223)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f2ab086e8257eb7).

- [`image\gpu\glFogCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L19310)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogCoordFormatNV(type := input_type; stride := input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11925)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21daf686c801b0df).

- [`image\gpu\glFogCoordd`](../../docs/core_catalog/bindings/image.lm2#L2844)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogCoordd(coord := input_coord)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L722)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_182f927015ab38ff).

- [`image\gpu\glFogCoorddEXT`](../../docs/core_catalog/bindings/image.lm2#L2849)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogCoorddEXT(coord := input_coord)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7670)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be0df5537c2ca5c9).

- [`image\gpu\glFogCoorddv`](../../docs/core_catalog/bindings/image.lm2#L8107)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogCoorddv(coord := input_coord)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L723)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf7233f2872e1d6e).

- [`image\gpu\glFogCoorddvEXT`](../../docs/core_catalog/bindings/image.lm2#L8112)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogCoorddvEXT(coord := input_coord)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7671)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a25dac4249f2142).

- [`image\gpu\glFogCoordf`](../../docs/core_catalog/bindings/image.lm2#L4452)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogCoordf(coord := input_coord)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_633c462096a87316).

- [`image\gpu\glFogCoordfEXT`](../../docs/core_catalog/bindings/image.lm2#L4457)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogCoordfEXT(coord := input_coord)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7668)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8348d36a7d91cea1).

- [`image\gpu\glFogCoordfv`](../../docs/core_catalog/bindings/image.lm2#L8477)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogCoordfv(coord := input_coord)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L721)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2f5f7917c866867).

- [`image\gpu\glFogCoordfvEXT`](../../docs/core_catalog/bindings/image.lm2#L8482)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogCoordfvEXT(coord := input_coord)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7669)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d341040b3dc5066).

- [`image\gpu\glFogCoordhNV`](../../docs/core_catalog/bindings/image.lm2#L5251)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogCoordhNV(fog := input_fog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10613)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7fd852e1ce0e1eee).

- [`image\gpu\glFogCoordhvNV`](../../docs/core_catalog/bindings/image.lm2#L8770)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogCoordhvNV(fog := input_fog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0250d633f7b3973b).

- [`image\gpu\glFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L27002)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogFuncSGIS(n := input_n; points := input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12387)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5439de69acf8c93c).

- [`image\gpu\glFogf`](../../docs/core_catalog/bindings/image.lm2#L16531)

  Fog

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogf(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1453) · [SDL_opengl.h:1457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1457)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7901da728e022a2).

- [`image\gpu\glFogfv`](../../docs/core_catalog/bindings/image.lm2#L23338)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogfv(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba8eda07e36d71e3).

- [`image\gpu\glFogi`](../../docs/core_catalog/bindings/image.lm2#L16998)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogi(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1459)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de9a88678df05954).

- [`image\gpu\glFogiv`](../../docs/core_catalog/bindings/image.lm2#L23537)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogiv(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1463)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e56ec6d92a757bf).

- [`image\gpu\glFogxOES`](../../docs/core_catalog/bindings/image.lm2#L16317)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogxOES(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5531)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f707fdc7d96e6a3).

- [`image\gpu\glFogxvOES`](../../docs/core_catalog/bindings/image.lm2#L23135)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFogxvOES(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5532)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ffc1ede21fa068dd).

- [`image\gpu\glFragmentColorMaterialSGIX`](../../docs/core_catalog/bindings/image.lm2#L3281)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentColorMaterialSGIX(face := input_face; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12704)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_164f2a6740695734).

- [`image\gpu\glFragmentLightModelfSGIX`](../../docs/core_catalog/bindings/image.lm2#L16471)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentLightModelfSGIX(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12709)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc73ddaa951e3339).

- [`image\gpu\glFragmentLightModelfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L23291)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentLightModelfvSGIX(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12710)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_884eff02afa4ceac).

- [`image\gpu\glFragmentLightModeliSGIX`](../../docs/core_catalog/bindings/image.lm2#L16939)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentLightModeliSGIX(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12711)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76077c1a16a75374).

- [`image\gpu\glFragmentLightModelivSGIX`](../../docs/core_catalog/bindings/image.lm2#L23502)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentLightModelivSGIX(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12712)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3153d2f436dc263).

- [`image\gpu\glFragmentLightfSGIX`](../../docs/core_catalog/bindings/image.lm2#L13060)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentLightfSGIX(light := input_light; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12705)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d804b0dd7088885).

- [`image\gpu\glFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L14969)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentLightfvSGIX(light := input_light; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12706)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42e4e4bdf5b00c04).

- [`image\gpu\glFragmentLightiSGIX`](../../docs/core_catalog/bindings/image.lm2#L13192)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentLightiSGIX(light := input_light; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12707)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a973d366e534a7).

- [`image\gpu\glFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L15123)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentLightivSGIX(light := input_light; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12708)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb3004c5d603e155).

- [`image\gpu\glFragmentMaterialfSGIX`](../../docs/core_catalog/bindings/image.lm2#L13034)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentMaterialfSGIX(face := input_face; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12713)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57d0aecc08e72b32).

- [`image\gpu\glFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L14943)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentMaterialfvSGIX(face := input_face; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12714)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c4ce308a8e9c933).

- [`image\gpu\glFragmentMaterialiSGIX`](../../docs/core_catalog/bindings/image.lm2#L13166)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentMaterialiSGIX(face := input_face; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1f7c97e2f163ef7).

- [`image\gpu\glFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L15097)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentMaterialivSGIX(face := input_face; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12716)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_318cc9e8e911586e).

- [`image\gpu\glGetFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L44448)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFogFuncSGIS(points := input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12388)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94eadc7d37c9dc2a).

- [`image\gpu\glGetFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L15638)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFragmentLightfvSGIX(light := input_light; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12717)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_481d7207759c3645).

- [`image\gpu\glGetFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L15905)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFragmentLightivSGIX(light := input_light; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bfd3e42da5e7002).

- [`image\gpu\glGetFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L15612)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFragmentMaterialfvSGIX(face := input_face; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12719)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5062ded9ea0bda0).

- [`image\gpu\glGetFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L15879)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFragmentMaterialivSGIX(face := input_face; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5b063dce314714f).

- [`image\gpu\glGetLightfv`](../../docs/core_catalog/bindings/image.lm2#L15651)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetLightfv(light := input_light; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1205)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_114accdaa5067b38).

- [`image\gpu\glGetLightiv`](../../docs/core_catalog/bindings/image.lm2#L15918)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetLightiv(light := input_light; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1207)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9db952339d5138bb).

- [`image\gpu\glGetLightxOES`](../../docs/core_catalog/bindings/image.lm2#L15512)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetLightxOES(light := input_light; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5576)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_72723ceee78da0a1).

- [`image\gpu\glGetMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L15625)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMaterialfv(face := input_face; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1220)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1544ee857b04ae00).

- [`image\gpu\glGetMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L15892)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMaterialiv(face := input_face; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f012fd47dbb8265d).

- [`image\gpu\glGetMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L12960)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMaterialxOES(face := input_face; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5578)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca6ec4ceb63518a4).

- [`image\gpu\glLightEnviSGIX`](../../docs/core_catalog/bindings/image.lm2#L16945)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightEnviSGIX(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12721)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2138216ec12e8390).

- [`image\gpu\glLightModelf`](../../docs/core_catalog/bindings/image.lm2#L16537)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightModelf(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1210)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_189270896166ab1a).

- [`image\gpu\glLightModelfv`](../../docs/core_catalog/bindings/image.lm2#L23344)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightModelfv(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1212)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1cd0324ee6dff66f).

- [`image\gpu\glLightModeli`](../../docs/core_catalog/bindings/image.lm2#L17004)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightModeli(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1211)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de4dc32b91e913ca).

- [`image\gpu\glLightModeliv`](../../docs/core_catalog/bindings/image.lm2#L23543)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightModeliv(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1213)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_237b3fb13c68aa56).

- [`image\gpu\glLightModelxOES`](../../docs/core_catalog/bindings/image.lm2#L16323)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightModelxOES(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5538)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecbb68aaae4723a6).

- [`image\gpu\glLightModelxvOES`](../../docs/core_catalog/bindings/image.lm2#L23141)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightModelxvOES(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5539)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa793fe76cd55dcd).

- [`image\gpu\glLightf`](../../docs/core_catalog/bindings/image.lm2#L13073)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightf(light := input_light; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1198)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29afa7a06e0739a8).

- [`image\gpu\glLightfv`](../../docs/core_catalog/bindings/image.lm2#L14982)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightfv(light := input_light; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1200)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e9b46075daeaf9ad).

- [`image\gpu\glLighti`](../../docs/core_catalog/bindings/image.lm2#L13205)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLighti(light := input_light; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6b5a65814c92fcf).

- [`image\gpu\glLightiv`](../../docs/core_catalog/bindings/image.lm2#L15136)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightiv(light := input_light; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1202)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8af5ed9af337f70).

- [`image\gpu\glLightxOES`](../../docs/core_catalog/bindings/image.lm2#L12980)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightxOES(light := input_light; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5540)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c21fd1a98948aa6b).

- [`image\gpu\glLightxvOES`](../../docs/core_catalog/bindings/image.lm2#L14889)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLightxvOES(light := input_light; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5541)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d135fe5b355b13da).

- [`image\gpu\glMaterialf`](../../docs/core_catalog/bindings/image.lm2#L13047)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMaterialf(face := input_face; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1215)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa1b486347122064).

- [`image\gpu\glMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L14956)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMaterialfv(face := input_face; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1217)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_030eac80613da420).

- [`image\gpu\glMateriali`](../../docs/core_catalog/bindings/image.lm2#L13179)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMateriali(face := input_face; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1216)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6da5831c8ac07732).

- [`image\gpu\glMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L15110)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMaterialiv(face := input_face; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1218)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_555032c428a68d87).

- [`image\gpu\glMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L12967)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMaterialxOES(face := input_face; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5544)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce672b9fbdcd3735).

- [`image\gpu\glMaterialxvOES`](../../docs/core_catalog/bindings/image.lm2#L14876)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMaterialxvOES(face := input_face; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5545)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dd08367b3502eca3).

<a id="family-raster-state-raster"></a>
### Rasterization and multisampling

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `factor`, `units`, `clamp`, `bias` | In PolygonOffset, depth-offset scale, constant term and clamp. In LineStipple, factor is the repeat count for each bit of the 16-bit line pattern. |
| `face`, `mode`, `width` | Polygon face/rendering mode or line width. |
| `mask`, `maskNumber`, `invert`, `value`, `samples`, `fixedsamplelocations` | Sample mask/index, inversion/coverage fraction, sample count and fixed sample-location setting. |
| `pname`, `param`, `params`, `target`, `index`, `val`, `v` | Selected raster/sample-state parameter, index and value or output array. |
| `plane`, `equation`, `color`, `depth`, `origin`, `interp`, `pattern` | Plane and equation, color/depth interpolation mode, coordinate origin or raster pattern. |
| `bufSize`, `internalformat`, `count`, `n`, `components`, `dst`, `swizzle`, `operation` | Array capacity/format, component count and swizzle/operation settings for the selected extension. |

- [`image\gpu\glClipControl`](../../docs/core_catalog/bindings/image.lm2#L3603)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClipControl(origin := input_origin; depth := input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3017)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56db0392efd380b8).

- [`image\gpu\glClipControlEXT`](../../docs/core_catalog/bindings/image.lm2#L3614)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClipControlEXT(origin := input_origin; depth := input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5c998228a92149b).

- [`image\gpu\glClipPlane`](../../docs/core_catalog/bindings/image.lm2#L23024)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClipPlane(plane := input_plane; equation := input_equation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L827)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2485526b433063fe).

- [`image\gpu\glClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L23263)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClipPlanefOES(plane := input_plane; equation := input_equation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91f9b944ad4540eb).

- [`image\gpu\glClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L23124)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClipPlanexOES(plane := input_plane; equation := input_equation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5528)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_abc6be66a55e1b5b).

- [`image\gpu\glCoverageMaskNV`](../../docs/core_catalog/bindings/image.lm2#L2497)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCoverageMaskNV(mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2747)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_320250911ccc7ad0).

- [`image\gpu\glCoverageModulationNV`](../../docs/core_catalog/bindings/image.lm2#L3270)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCoverageModulationNV(components := input_components)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10388)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3305567a665bc9d9).

- [`image\gpu\glCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L27013)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCoverageModulationTableNV(n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10386)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_20928ded19d4064d).

- [`image\gpu\glCoverageOperationNV`](../../docs/core_catalog/bindings/image.lm2#L3583)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCoverageOperationNV(operation := input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2748)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc4fc9e4f194d965).

- [`image\gpu\glCullFace`](../../docs/core_catalog/bindings/image.lm2#L3520)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCullFace(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L803)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f6121489ae1d5f9).

- [`image\gpu\glCullParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L24149)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCullParameterdvEXT(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7051)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4642df6c3a4c15d4).

- [`image\gpu\glCullParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L24228)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCullParameterfvEXT(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7052)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4d34afa946beec4).

- [`image\gpu\glFragmentCoverageColorNV`](../../docs/core_catalog/bindings/image.lm2#L6545)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFragmentCoverageColorNV(color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10319)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ca3d042fba7bdfe).

- [`image\gpu\glFrontFace`](../../docs/core_catalog/bindings/image.lm2#L3530)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFrontFace(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_812015f94d5b828d).

- [`image\gpu\glGetClipPlane`](../../docs/core_catalog/bindings/image.lm2#L24138)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetClipPlane(plane := input_plane; equation := input_equation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L829)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b55083be7641d3b).

- [`image\gpu\glGetClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L24206)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetClipPlanefOES(plane := input_plane; equation := input_equation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5658)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_932bc69ae29170ba).

- [`image\gpu\glGetClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L24172)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetClipPlanexOES(plane := input_plane; equation := input_equation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5534)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d63cdc154ba14a3).

- [`image\gpu\glGetCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L27625)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetCoverageModulationTableNV(bufSize := input_bufSize; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10387)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5dde15399840bee7).

- [`image\gpu\glGetInternalformatSampleivNV`](../../docs/core_catalog/bindings/image.lm2#L14147)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetInternalformatSampleivNV(target := input_target; internalformat := input_internalformat; samples := input_samples; pname := input_pname; count := input_count; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10642)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea12fd5179aab86f).

- [`image\gpu\glGetMultisamplefv`](../../docs/core_catalog/bindings/image.lm2#L22693)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMultisamplefv(pname := input_pname; index := input_index; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1786)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32af1971fa7bb17d).

- [`image\gpu\glGetMultisamplefvNV`](../../docs/core_catalog/bindings/image.lm2#L22700)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetMultisamplefvNV(pname := input_pname; index := input_index; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10253)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b97989ca05f5476).

- [`image\gpu\glGetPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L44468)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetPolygonStipple(mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L819)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a11223ab5b061a4).

- [`image\gpu\glGetnPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L27660)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnPolygonStipple(bufSize := input_bufSize; pattern := input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_113a8b11d4cb1cee).

- [`image\gpu\glGetnPolygonStippleARB`](../../docs/core_catalog/bindings/image.lm2#L27666)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnPolygonStippleARB(bufSize := input_bufSize; pattern := input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4273)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60e5f07dfbd2c27e).

- [`image\gpu\glMinSampleShading`](../../docs/core_catalog/bindings/image.lm2#L5043)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMinSampleShading(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2055)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1adf07c75e2141fd).

- [`image\gpu\glMinSampleShadingARB`](../../docs/core_catalog/bindings/image.lm2#L5048)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMinSampleShadingARB(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4312)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e16a2acce1287148).

- [`image\gpu\glMinSampleShadingOES`](../../docs/core_catalog/bindings/image.lm2#L5057)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMinSampleShadingOES(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fb43e9b6e5df181).

- [`image\gpu\glPolygonMode`](../../docs/core_catalog/bindings/image.lm2#L3310)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPolygonMode(face := input_face; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L813)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_908a641b94a1062d).

- [`image\gpu\glPolygonModeNV`](../../docs/core_catalog/bindings/image.lm2#L3321)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPolygonModeNV(face := input_face; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3524)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a7522e6a5748e8e).

- [`image\gpu\glPolygonOffset`](../../docs/core_catalog/bindings/image.lm2#L4533)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPolygonOffset(factor := input_factor; units := input_units)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L815)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c242300853ff8e5).

- [`image\gpu\glPolygonOffsetClamp`](../../docs/core_catalog/bindings/image.lm2#L4504)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPolygonOffsetClamp(factor := input_factor; units := input_units; clamp := input_clamp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_355ddcf3ed431f69).

- [`image\gpu\glPolygonOffsetClampEXT`](../../docs/core_catalog/bindings/image.lm2#L4511)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPolygonOffsetClampEXT(factor := input_factor; units := input_units; clamp := input_clamp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0aca5835d4cb9f5a).

- [`image\gpu\glPolygonOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L4477)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPolygonOffsetEXT(factor := input_factor; bias := input_bias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8282)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8b3b1775d9c376a).

- [`image\gpu\glPolygonOffsetxOES`](../../docs/core_catalog/bindings/image.lm2#L4098)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPolygonOffsetxOES(factor := input_factor; units := input_units)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5552)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c30ae2b0c567ab17).

- [`image\gpu\glPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L9165)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPolygonStipple(mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L817)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28b71425305a957b).

- [`image\gpu\glSampleCoverage`](../../docs/core_catalog/bindings/image.lm2#L11325)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSampleCoverage(value := input_value; invert := input_invert)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcc4db00ed961e96).

- [`image\gpu\glSampleCoverageARB`](../../docs/core_catalog/bindings/image.lm2#L24436)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSampleCoverageARB(value := input_value; invert := input_invert)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4009)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25811555d38f8724).

- [`image\gpu\glSampleMapATI`](../../docs/core_catalog/bindings/image.lm2#L38446)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSampleMapATI(dst := input_dst; interp := input_interp; swizzle := input_swizzle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bc63a322c57f019).

- [`image\gpu\glSampleMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L11308)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSampleMaskEXT(value := input_value; invert := input_invert)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8160)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddc05b5578d9fbf3).

- [`image\gpu\glSampleMaskIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L28197)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSampleMaskIndexedNV(index := input_index; mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_588c6119b85d91f7).

- [`image\gpu\glSampleMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L11314)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSampleMaskSGIS(value := input_value; invert := input_invert)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12419)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_028d1a2fc672ed4e).

- [`image\gpu\glSampleMaski`](../../docs/core_catalog/bindings/image.lm2#L28208)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSampleMaski(maskNumber := input_maskNumber; mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1787)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c318bd28f95fcb69).

- [`image\gpu\glSamplePatternEXT`](../../docs/core_catalog/bindings/image.lm2#L3623)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplePatternEXT(pattern := input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f65f89aec08f9c2).

- [`image\gpu\glSamplePatternSGIS`](../../docs/core_catalog/bindings/image.lm2#L3628)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplePatternSGIS(pattern := input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12420)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f5e48070d8134f7).

- [`image\gpu\glConservativeRasterParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L16560)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glConservativeRasterParameterfNV(pname := input_pname; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10099)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_821719bfe9eafbc3).

- [`image\gpu\glConservativeRasterParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L16933)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glConservativeRasterParameteriNV(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10115)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_762411638fcde026).

- [`image\gpu\glLineStipple`](../../docs/core_catalog/bindings/image.lm2#L26382)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLineStipple(factor := input_factor; pattern := input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L811)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02a3183d82095834).

- [`image\gpu\glLineWidth`](../../docs/core_catalog/bindings/image.lm2#L5075)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLineWidth(width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L809)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2ad1de2e9bf2907).

- [`image\gpu\glLineWidthxOES`](../../docs/core_catalog/bindings/image.lm2#L4298)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLineWidthxOES(width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5542)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9c178f1f2f3e9d3).

- [`image\gpu\glPointParameterf`](../../docs/core_catalog/bindings/image.lm2#L16489)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameterf(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L716)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28be38e17ee62bd2).

- [`image\gpu\glPointParameterfARB`](../../docs/core_catalog/bindings/image.lm2#L16495)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameterfARB(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4194)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3092a427d3fed988).

- [`image\gpu\glPointParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L16501)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameterfEXT(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8270)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a1afd1f12e5c0d3).

- [`image\gpu\glPointParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L16507)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameterfSGIS(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12467)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_222c257dd11bc433).

- [`image\gpu\glPointParameterfv`](../../docs/core_catalog/bindings/image.lm2#L23303)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameterfv(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L717)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83c5f3ae444c1c59).

- [`image\gpu\glPointParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L23309)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameterfvARB(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23d8ea99a13dbb5e).

- [`image\gpu\glPointParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23315)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameterfvEXT(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1525ddc24fab2a0f).

- [`image\gpu\glPointParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L23321)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameterfvSGIS(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12468)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f6d7f4fa01311fe).

- [`image\gpu\glPointParameteri`](../../docs/core_catalog/bindings/image.lm2#L16963)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameteri(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_609b7085c40c4a57).

- [`image\gpu\glPointParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L16969)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameteriNV(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11142)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a6841e959a331ac).

- [`image\gpu\glPointParameteriv`](../../docs/core_catalog/bindings/image.lm2#L23514)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameteriv(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L719)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_706d522c31030c3a).

- [`image\gpu\glPointParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L23520)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameterivNV(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e89e17a84d682c74).

- [`image\gpu\glPointParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L23152)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPointParameterxvOES(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5550)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e93358131e35748).

- [`image\gpu\glRasterSamplesEXT`](../../docs/core_catalog/bindings/image.lm2#L28363)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glRasterSamplesEXT(samples := input_samples; fixedsamplelocations := input_fixedsamplelocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_338cc919d69ac2a7).

<a id="family-raster-state-color"></a>
### Colors and write masks

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `alpha`, `color`, `v` | Color components, vector or packed value. In ColorMask, components enable writing the corresponding channels. |
| `index`, `clamp` | Color-buffer index or color-range clamping mode. |
| `target`, `table`, `pname`, `params`, `format`, `internalformat`, `internalFormat`, `type` | Color table/property and transferred component format. |
| `data`, `count`, `size`, `stride`, `bufSize`, `start`, `width`, `x`, `y` | Color array, record count/size, byte stride, output capacity and copy region. |
| `components`, `op`, `value` | Component set and color-accumulation operation with factor value. |

- [`image\gpu\glAccum`](../../docs/core_catalog/bindings/image.lm2#L16454)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glAccum(op := input_op; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0aa43c860d64dc2f).

- [`image\gpu\glAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L16306)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glAccumxOES(op := input_op; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5560)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_47f028d34c5cea76).

- [`image\gpu\glClampColor`](../../docs/core_catalog/bindings/image.lm2#L3817)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClampColor(target := input_target; clamp := input_clamp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1514)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1dc2d4e775c6f6b).

- [`image\gpu\glClampColorARB`](../../docs/core_catalog/bindings/image.lm2#L3823)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClampColorARB(target := input_target; clamp := input_clamp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab47468aaf4eeb82).

- [`image\gpu\glClearAccum`](../../docs/core_catalog/bindings/image.lm2#L4721)

  Accumulation Buffer

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearAccum(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L892) · [SDL_opengl.h:896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L896)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f246fdf7faae376).

- [`image\gpu\glClearAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L4174)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearAccumxOES(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5563)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b00fa4435fbea0fc).

- [`image\gpu\glClearColor`](../../docs/core_catalog/bindings/image.lm2#L2797)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearColor(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L789)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d03808138e7a5b5d).

- [`image\gpu\glClearColorIiEXT`](../../docs/core_catalog/bindings/image.lm2#L5672)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearColorIiEXT(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8827)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_148f01c2b50a8bb4).

- [`image\gpu\glClearColorIuiEXT`](../../docs/core_catalog/bindings/image.lm2#L7280)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearColorIuiEXT(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8828)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c329ae29f6887114).

- [`image\gpu\glClearColorxOES`](../../docs/core_catalog/bindings/image.lm2#L4182)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearColorxOES(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5526)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dccb8a2736fd048b).

- [`image\gpu\glColor3b`](../../docs/core_catalog/bindings/image.lm2#L2620)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3b(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1029)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_337ddf9629e8513b).

- [`image\gpu\glColor3bv`](../../docs/core_catalog/bindings/image.lm2#L8053)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3bv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1056)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92ed648f877a3f9b).

- [`image\gpu\glColor3d`](../../docs/core_catalog/bindings/image.lm2#L2957)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3d(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b694add004abe01).

- [`image\gpu\glColor3dv`](../../docs/core_catalog/bindings/image.lm2#L8242)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3dv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1057)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1f52ae079eecb0e).

- [`image\gpu\glColor3f`](../../docs/core_catalog/bindings/image.lm2#L4762)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3f(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1031)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_917766fea51aec52).

- [`image\gpu\glColor3fv`](../../docs/core_catalog/bindings/image.lm2#L8691)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3fv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1058)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3a1321d935cc1bf).

- [`image\gpu\glColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L5292)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3hNV(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d70aa675057ae63d).

- [`image\gpu\glColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L8779)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3hvNV(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10594)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b06edec0f9fbe93d).

- [`image\gpu\glColor3i`](../../docs/core_catalog/bindings/image.lm2#L5720)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3i(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1032)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7bdc10921ef7575c).

- [`image\gpu\glColor3iv`](../../docs/core_catalog/bindings/image.lm2#L8927)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3iv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1059)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_089f82d08f6b0fa9).

- [`image\gpu\glColor3s`](../../docs/core_catalog/bindings/image.lm2#L6034)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3s(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1033)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d6955b9bef1d83b).

- [`image\gpu\glColor3sv`](../../docs/core_catalog/bindings/image.lm2#L9076)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3sv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1060)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d9e841602777f42).

- [`image\gpu\glColor3ub`](../../docs/core_catalog/bindings/image.lm2#L6382)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3ub(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1034)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19a68644d8b6fdc2).

- [`image\gpu\glColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L9188)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3ubv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1061)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a50d895c86c13633).

- [`image\gpu\glColor3ui`](../../docs/core_catalog/bindings/image.lm2#L7328)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3ui(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1035)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7500938d6f7fe841).

- [`image\gpu\glColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L9226)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3uiv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1062)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b12c95cc87617f0).

- [`image\gpu\glColor3us`](../../docs/core_catalog/bindings/image.lm2#L7850)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3us(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1036)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_218ed8b0d7b8d4d8).

- [`image\gpu\glColor3usv`](../../docs/core_catalog/bindings/image.lm2#L9264)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3usv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1063)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e610db77a7df2c0f).

- [`image\gpu\glColor3xOES`](../../docs/core_catalog/bindings/image.lm2#L4203)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3xOES(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5564)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1b1f26294b7ba95).

- [`image\gpu\glColor3xvOES`](../../docs/core_catalog/bindings/image.lm2#L8321)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor3xvOES(components := input_components)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5565)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b2499e1ba9621a9).

- [`image\gpu\glColor4b`](../../docs/core_catalog/bindings/image.lm2#L2587)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4b(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1038)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0526b41494c20d63).

- [`image\gpu\glColor4bv`](../../docs/core_catalog/bindings/image.lm2#L8058)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4bv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0aafba2a4eeffa18).

- [`image\gpu\glColor4d`](../../docs/core_catalog/bindings/image.lm2#L2924)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4d(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1040)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_963e7692fd4085d7).

- [`image\gpu\glColor4dv`](../../docs/core_catalog/bindings/image.lm2#L8247)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4dv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1066)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c7d6417709d49a8).

- [`image\gpu\glColor4f`](../../docs/core_catalog/bindings/image.lm2#L4729)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4f(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1042)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5cc0ae1adc903864).

- [`image\gpu\glColor4fv`](../../docs/core_catalog/bindings/image.lm2#L8696)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4fv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1067)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3b0854479c61e57).

- [`image\gpu\glColor4hNV`](../../docs/core_catalog/bindings/image.lm2#L5279)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4hNV(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10595)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51343c3f9f726ee1).

- [`image\gpu\glColor4hvNV`](../../docs/core_catalog/bindings/image.lm2#L8784)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4hvNV(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10596)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c20c0f9cadd95a5).

- [`image\gpu\glColor4i`](../../docs/core_catalog/bindings/image.lm2#L5687)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4i(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1044)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ee2e61191583d09).

- [`image\gpu\glColor4iv`](../../docs/core_catalog/bindings/image.lm2#L8932)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4iv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1068)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b740c7ca8e18acc).

- [`image\gpu\glColor4s`](../../docs/core_catalog/bindings/image.lm2#L6001)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4s(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1046)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c9932cb0919508a).

- [`image\gpu\glColor4sv`](../../docs/core_catalog/bindings/image.lm2#L9081)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4sv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1069)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65f91ef09c70b55b).

- [`image\gpu\glColor4ub`](../../docs/core_catalog/bindings/image.lm2#L6349)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4ub(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d42371f4485d735).

- [`image\gpu\glColor4ubv`](../../docs/core_catalog/bindings/image.lm2#L9193)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4ubv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1070)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_159d986dd11da50d).

- [`image\gpu\glColor4ui`](../../docs/core_catalog/bindings/image.lm2#L7295)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4ui(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1050)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7793030a1a25b2e).

- [`image\gpu\glColor4uiv`](../../docs/core_catalog/bindings/image.lm2#L9231)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4uiv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1071)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ff4505377c4c707).

- [`image\gpu\glColor4us`](../../docs/core_catalog/bindings/image.lm2#L7817)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4us(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1052)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_052126233ddec51e).

- [`image\gpu\glColor4usv`](../../docs/core_catalog/bindings/image.lm2#L9269)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4usv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1072)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6e49f8a6a7f89a1).

- [`image\gpu\glColor4xOES`](../../docs/core_catalog/bindings/image.lm2#L4190)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4xOES(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5529)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a347f8338c5fb479).

- [`image\gpu\glColor4xvOES`](../../docs/core_catalog/bindings/image.lm2#L8326)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColor4xvOES(components := input_components)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5566)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b05076d5388ab5ed).

- [`image\gpu\glColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L24798)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorFormatNV(size := input_size; type := input_type; stride := input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11920)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69c160029f0da13c).

- [`image\gpu\glColorMask`](../../docs/core_catalog/bindings/image.lm2#L2527)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorMask(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L795)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d48b7d750e180bb2).

- [`image\gpu\glColorMaskIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L28381)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorMaskIndexedEXT(index := input_index; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7617)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3e85777bab0b4856).

- [`image\gpu\glColorMaski`](../../docs/core_catalog/bindings/image.lm2#L28390)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorMaski(index := input_index; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1502)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd69ac61eef30b65).

- [`image\gpu\glColorMaskiEXT`](../../docs/core_catalog/bindings/image.lm2#L28407)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorMaskiEXT(index := input_index; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1370)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15e8566269f9641f).

- [`image\gpu\glColorMaskiOES`](../../docs/core_catalog/bindings/image.lm2#L28416)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorMaskiOES(index := input_index; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5846896d1c9d49a).

- [`image\gpu\glColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L21054)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorP3ui(type := input_type; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1920)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec2138c19e8ccdca).

- [`image\gpu\glColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L23861)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorP3uiv(type := input_type; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1921)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b2f4493f5606b72).

- [`image\gpu\glColorP4ui`](../../docs/core_catalog/bindings/image.lm2#L21060)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorP4ui(type := input_type; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1922)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_447ddc4842a4f76a).

- [`image\gpu\glColorP4uiv`](../../docs/core_catalog/bindings/image.lm2#L23867)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorP4uiv(type := input_type; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1923)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a7020cae7a960d4).

- [`image\gpu\glColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L20088)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorSubTable(target := input_target; start := input_start; count := input_count; format := input_format; type := input_type; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2378)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35485bdcbcd3297b).

- [`image\gpu\glColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L20108)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorSubTableEXT(target := input_target; start := input_start; count := input_count; format := input_format; type := input_type; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6894)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_916f41e1630c8354).

- [`image\gpu\glColorTable`](../../docs/core_catalog/bindings/image.lm2#L14069)

  GL_ARB_imaging

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorTable(target := input_target; internalformat := input_internalformat; width := input_width; format := input_format; type := input_type; table := input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2291) · [SDL_opengl.h:2374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2374)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b9482d31bab161b).

- [`image\gpu\glColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L14089)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorTableEXT(target := input_target; internalFormat := input_internalFormat; width := input_width; format := input_format; type := input_type; table := input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8215)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e7e835c181de833).

- [`image\gpu\glColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L15049)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorTableParameterfv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2386)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6b9452d44bb4399).

- [`image\gpu\glColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L15008)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorTableParameterfvSGI(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13006)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_255e9f2f61191a81).

- [`image\gpu\glColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L15204)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorTableParameteriv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2383)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4ffa1d07ebdb257).

- [`image\gpu\glColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L15149)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorTableParameterivSGI(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13007)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf55600f7bb681ad).

- [`image\gpu\glColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L14127)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glColorTableSGI(target := input_target; internalformat := input_internalformat; width := input_width; format := input_format; type := input_type; table := input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13005)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8b34b4cdfac6caa).

- [`image\gpu\glCopyColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L20068)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCopyColorSubTable(target := input_target; start := input_start; x := input_x; y := input_y; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2389)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb61109d9bc3d45a).

- [`image\gpu\glCopyColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L20051)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCopyColorSubTableEXT(target := input_target; start := input_start; x := input_x; y := input_y; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6895)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f86a85faf001d4f).

- [`image\gpu\glCopyColorTable`](../../docs/core_catalog/bindings/image.lm2#L13703)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCopyColorTable(target := input_target; internalformat := input_internalformat; x := input_x; y := input_y; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2392)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b23fb8f43c5d51b5).

- [`image\gpu\glCopyColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L13729)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCopyColorTableSGI(target := input_target; internalformat := input_internalformat; x := input_x; y := input_y; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13008)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55a2331d5418ab6e).

- [`image\gpu\glGetColorTable`](../../docs/core_catalog/bindings/image.lm2#L12913)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetColorTable(target := input_target; format := input_format; type := input_type; table := input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2395)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_739db359eaee3d98).

- [`image\gpu\glGetColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L12661)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetColorTableEXT(target := input_target; format := input_format; type := input_type; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8216)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d5c34a51eaa0735).

- [`image\gpu\glGetColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L15752)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterfv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2398)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_290b4b8307f9235f).

- [`image\gpu\glGetColorTableParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L15690)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterfvEXT(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8218)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33cbebb5d45c3346).

- [`image\gpu\glGetColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L15697)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterfvSGI(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13010)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f76a759c430657e9).

- [`image\gpu\glGetColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16070)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetColorTableParameteriv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_856f940f090c5b03).

- [`image\gpu\glGetColorTableParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L15945)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterivEXT(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8217)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e86619355ad1366a).

- [`image\gpu\glGetColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L15952)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterivSGI(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13011)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb9659d7fb6e163b).

- [`image\gpu\glGetColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L12691)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetColorTableSGI(target := input_target; format := input_format; type := input_type; table := input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13009)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a89feba70cf0baa7).

- [`image\gpu\glGetnColorTable`](../../docs/core_catalog/bindings/image.lm2#L12231)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnColorTable(target := input_target; format := input_format; type := input_type; bufSize := input_bufSize; table := input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb4edcf2d5802d79).

- [`image\gpu\glGetnColorTableARB`](../../docs/core_catalog/bindings/image.lm2#L12240)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetnColorTableARB(target := input_target; format := input_format; type := input_type; bufSize := input_bufSize; table := input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30cc372977d03073).

- [`image\gpu\glSecondaryColor3b`](../../docs/core_catalog/bindings/image.lm2#L2600)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3b(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L725)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f4e2e3bb282099e).

- [`image\gpu\glSecondaryColor3bEXT`](../../docs/core_catalog/bindings/image.lm2#L2607)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3bEXT(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8357)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a81c3b78907925e).

- [`image\gpu\glSecondaryColor3bv`](../../docs/core_catalog/bindings/image.lm2#L8034)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3bv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L726)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cfca901391ee1849).

- [`image\gpu\glSecondaryColor3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L8039)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3bvEXT(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8358)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4482c518b271b595).

- [`image\gpu\glSecondaryColor3d`](../../docs/core_catalog/bindings/image.lm2#L2937)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3d(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L727)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae54b1c1e36c8900).

<a id="family-raster-state-enable"></a>
### Enabling and querying modes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cap`, `target`, `array` | Selected GPU capability or client-array kind. |
| `index` | Buffer/slot index for an indexed capability. |

- [`image\gpu\glDisable`](../../docs/core_catalog/bindings/image.lm2#L3233)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDisable(cap := input_cap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L837)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c11df8e33a1999b).

- [`image\gpu\glDisableClientState`](../../docs/core_catalog/bindings/image.lm2#L3239)

  1.1

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDisableClientState(cap := input_cap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L844) · [SDL_opengl.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L844)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f7dcff799067091).

- [`image\gpu\glDisableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L20679)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDisableClientStateIndexedEXT(array := input_array; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7430)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8818f97b96998c9b).

- [`image\gpu\glDisableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L20685)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDisableClientStateiEXT(array := input_array; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7517)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6c45f0a08ea7076).

- [`image\gpu\glDisableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L20888)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDisableIndexedEXT(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7435)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3ff46128f153412).

- [`image\gpu\glDisablei`](../../docs/core_catalog/bindings/image.lm2#L20894)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDisablei(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1506)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1aada61d9391d64).

- [`image\gpu\glDisableiEXT`](../../docs/core_catalog/bindings/image.lm2#L20946)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDisableiEXT(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1365)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7420c61e36be5966).

- [`image\gpu\glDisableiNV`](../../docs/core_catalog/bindings/image.lm2#L20952)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDisableiNV(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3746)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37df9e44dce1bcc3).

- [`image\gpu\glDisableiOES`](../../docs/core_catalog/bindings/image.lm2#L20958)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDisableiOES(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b75ae896c9c99e46).

- [`image\gpu\glEnable`](../../docs/core_catalog/bindings/image.lm2#L3244)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEnable(cap := input_cap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L835)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8df119f41fcb55a1).

- [`image\gpu\glEnableClientState`](../../docs/core_catalog/bindings/image.lm2#L3250)

  1.1

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEnableClientState(cap := input_cap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L842) · [SDL_opengl.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L842)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dfc473768f2f64ea).

- [`image\gpu\glEnableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L20691)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEnableClientStateIndexedEXT(array := input_array; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7429)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_befad0a2b4298ffd).

- [`image\gpu\glEnableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L20697)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEnableClientStateiEXT(array := input_array; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7516)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2ea3b12be7fbd41).

- [`image\gpu\glEnableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L20900)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEnableIndexedEXT(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e05aae3b765765f).

- [`image\gpu\glEnablei`](../../docs/core_catalog/bindings/image.lm2#L20906)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEnablei(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1505)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6535bcc7c1c552c5).

- [`image\gpu\glEnableiEXT`](../../docs/core_catalog/bindings/image.lm2#L20964)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEnableiEXT(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5eb54f81ce19bfaa).

- [`image\gpu\glEnableiNV`](../../docs/core_catalog/bindings/image.lm2#L20970)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEnableiNV(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3745)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f164902ac081713).

- [`image\gpu\glEnableiOES`](../../docs/core_catalog/bindings/image.lm2#L20976)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glEnableiOES(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54b4e9e96e123445).

- [`image\gpu\glIsEnabled`](../../docs/core_catalog/bindings/image.lm2#L3224)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsEnabled(cap := input_cap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L839)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5438b9409dc0f5a6).

- [`image\gpu\glIsEnabledIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L20871)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsEnabledIndexedEXT(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7436)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d411471754b078e3).

- [`image\gpu\glIsEnabledi`](../../docs/core_catalog/bindings/image.lm2#L20877)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsEnabledi(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58bd219cda15f690).

- [`image\gpu\glIsEnablediEXT`](../../docs/core_catalog/bindings/image.lm2#L20923)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsEnablediEXT(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a0a8027b93bf880).

- [`image\gpu\glIsEnablediNV`](../../docs/core_catalog/bindings/image.lm2#L20929)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsEnablediNV(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3747)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe55765309b662df).

- [`image\gpu\glIsEnablediOES`](../../docs/core_catalog/bindings/image.lm2#L20935)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsEnablediOES(target := input_target; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d693d7b59291f913).

<a id="family-raster-state-logic"></a>
### Logic operations and implementation hints

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `opcode` | Logic operation combining source color with destination contents. |
| `target`, `mode` | Driver-hint category and preferred quality/speed mode. |

- [`image\gpu\glHint`](../../docs/core_catalog/bindings/image.lm2#L3845)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glHint(target := input_target; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L876)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d12abf6198d0b42a).

- [`image\gpu\glHintPGI`](../../docs/core_catalog/bindings/image.lm2#L17094)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glHintPGI(target := input_target; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12315)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff1613ec7bb6ae69).

- [`image\gpu\glLogicOp`](../../docs/core_catalog/bindings/image.lm2#L3574)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glLogicOp(opcode := input_opcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L801)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89f391518e0b091d).

<a id="family-raster-state-extra-color"></a>
### Color and write masks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c` | Clear value for an indexed-color buffer. |

- [`image\gpu\glClearIndex`](../../docs/core_catalog/bindings/image.lm2#L4438)

  Miscellaneous

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClearIndex(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L782) · [SDL_opengl.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L787)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce0b300749791127).

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
