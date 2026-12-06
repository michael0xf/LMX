# Color, depth and raster state — 2

Color, depth and raster state — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L50695) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2277) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-raster-state"></a>
## Color, depth and raster state

Raster state determines which fragments pass the tests and how their color reaches the result. Color, blending, depth and stencil settings work with the selected geometry and render target.

<a id="family-raster-state-depth"></a>
### Depth and stencil

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `func`, `frontfunc`, `backfunc`, `face` | Depth/stencil comparison function and primitive face. frontfunc/backfunc sets separate face tests. |
| `ref`, `mask` | Stencil reference and mask of compared or writable bits. |
| `sfail`, `dpfail`, `dppass`, `fail`, `zfail`, `zpass` | Stencil actions on stencil-test failure, depth-test failure and success of both tests. |
| `value`, `stencilClearTag`, `stencilTagBits` | Depth/stencil clear value, or clear-extension tag and its bit count. |

- [`image\gpu\glStencilClearTagEXT`](../../docs/core_catalog/bindings/image.lm2#L26931)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStencilClearTagEXT(stencilTagBits := input_stencilTagBits; stencilClearTag := input_stencilClearTag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8555)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_349acff02622c621).

- [`image\gpu\glStencilFunc`](../../docs/core_catalog/bindings/image.lm2#L18745)

  Stenciling

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStencilFunc(func := input_func; ref := input_ref; mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1267) · [SDL_opengl.h:1271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcedef29b0bbc262).

- [`image\gpu\glStencilFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L13925)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStencilFuncSeparate(face := input_face; func := input_func; ref := input_ref; mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1043)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b506428b3421efce).

- [`image\gpu\glStencilFuncSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L13940)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStencilFuncSeparateATI(frontfunc := input_frontfunc; backfunc := input_backfunc; ref := input_ref; mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6573)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_634ee5458463a777).

- [`image\gpu\glStencilMask`](../../docs/core_catalog/bindings/image.lm2#L6991)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStencilMask(mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1273)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ba503513477260f).

- [`image\gpu\glStencilMaskSeparate`](../../docs/core_catalog/bindings/image.lm2#L20708)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStencilMaskSeparate(face := input_face; mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1044)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0963318e37df099).

- [`image\gpu\glStencilOp`](../../docs/core_catalog/bindings/image.lm2#L3377)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStencilOp(fail := input_fail; zfail := input_zfail; zpass := input_zpass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1275)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_215cd45de4aa08da).

- [`image\gpu\glStencilOpSeparate`](../../docs/core_catalog/bindings/image.lm2#L3336)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStencilOpSeparate(face := input_face; sfail := input_sfail; dpfail := input_dpfail; dppass := input_dppass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1042)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88125d134d51b3b4).

- [`image\gpu\glStencilOpSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L3344)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStencilOpSeparateATI(face := input_face; sfail := input_sfail; dpfail := input_dpfail; dppass := input_dppass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6572)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98fe1563e0d68ab3).

- [`image\gpu\glStencilOpValueAMD`](../../docs/core_catalog/bindings/image.lm2#L20719)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStencilOpValueAMD(face := input_face; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6067)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_715f86be713d4b0f).

<a id="family-raster-state-lighting"></a>
### Lighting and materials

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mode` | Lighting/fog mode and fog coordinate or value. |

- [`image\gpu\glShadeModel`](../../docs/core_catalog/bindings/image.lm2#L3547)

  Lighting

  **Call shape:**

  ```lm2
  image\gpu\sdl\glShadeModel(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1192) · [SDL_opengl.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1196)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1fcba6aaf5014fb6).

<a id="family-raster-state-raster"></a>
### Rasterization and multisampling

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pname`, `index`, `val` | Selected raster/sample-state parameter, index and value or output array. |

- [`image\gpu\glSetMultisamplefvAMD`](../../docs/core_catalog/bindings/image.lm2#L22459)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSetMultisamplefvAMD(pname := input_pname; index := input_index; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6004)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28cb27ca66634b1b).

<a id="family-raster-state-color"></a>
### Colors and write masks

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `rgba`, `color`, `v` | Color components, vector or packed value. In ColorMask, components enable writing the corresponding channels. |
| `type` | Color table/property and transferred component format. |
| `size`, `stride` | Color array, record count/size, byte stride, output capacity and copy region. |
| `color_a`, `color_b`, `amount`, `scale` | Two source colors, interpolation amount or color-component scale. |

- [`image\gpu\glSecondaryColor3dEXT`](../../docs/core_catalog/bindings/image.lm2#L2944)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3dEXT(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8359)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5697c9d7fa9a79ed).

- [`image\gpu\glSecondaryColor3dv`](../../docs/core_catalog/bindings/image.lm2#L8188)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3dv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L728)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7ef31a91bb40ffe).

- [`image\gpu\glSecondaryColor3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L8193)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3dvEXT(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8360)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd22ac468be9fd47).

- [`image\gpu\glSecondaryColor3f`](../../docs/core_catalog/bindings/image.lm2#L4742)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3f(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L729)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0eb990846874e456).

- [`image\gpu\glSecondaryColor3fEXT`](../../docs/core_catalog/bindings/image.lm2#L4749)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3fEXT(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8361)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee1aea88b10776d7).

- [`image\gpu\glSecondaryColor3fv`](../../docs/core_catalog/bindings/image.lm2#L8637)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3fv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L730)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50abb27f8e0d069c).

- [`image\gpu\glSecondaryColor3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L8642)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3fvEXT(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8362)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb8f402949254571).

- [`image\gpu\glSecondaryColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L5299)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3hNV(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10615)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22ecd7588b0fe163).

- [`image\gpu\glSecondaryColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L8794)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3hvNV(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10616)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7387fab40bfb3e96).

- [`image\gpu\glSecondaryColor3i`](../../docs/core_catalog/bindings/image.lm2#L5700)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3i(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L731)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d67b87501e007c89).

- [`image\gpu\glSecondaryColor3iEXT`](../../docs/core_catalog/bindings/image.lm2#L5707)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3iEXT(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac5b58597e9d30b8).

- [`image\gpu\glSecondaryColor3iv`](../../docs/core_catalog/bindings/image.lm2#L8873)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3iv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L732)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f17d73a6a8780006).

- [`image\gpu\glSecondaryColor3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L8878)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ivEXT(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3a83249fd59d058).

- [`image\gpu\glSecondaryColor3s`](../../docs/core_catalog/bindings/image.lm2#L6014)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3s(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L733)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0916cd9cc7ba3c3).

- [`image\gpu\glSecondaryColor3sEXT`](../../docs/core_catalog/bindings/image.lm2#L6021)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3sEXT(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8365)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3c022a9f4938a53).

- [`image\gpu\glSecondaryColor3sv`](../../docs/core_catalog/bindings/image.lm2#L9022)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3sv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L734)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f1a75dda308597b).

- [`image\gpu\glSecondaryColor3svEXT`](../../docs/core_catalog/bindings/image.lm2#L9027)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3svEXT(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8366)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59d98091a81cfb7b).

- [`image\gpu\glSecondaryColor3ub`](../../docs/core_catalog/bindings/image.lm2#L6362)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ub(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L735)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa4ec0c90d140ee8).

- [`image\gpu\glSecondaryColor3ubEXT`](../../docs/core_catalog/bindings/image.lm2#L6369)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ubEXT(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8367)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55b779fcf4e148c3).

- [`image\gpu\glSecondaryColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L9174)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ubv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L736)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_384f6359ad786681).

- [`image\gpu\glSecondaryColor3ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L9179)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ubvEXT(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8368)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe06901bd4b3d5f9).

- [`image\gpu\glSecondaryColor3ui`](../../docs/core_catalog/bindings/image.lm2#L7308)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ui(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L737)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c04c104a13f7aa5d).

- [`image\gpu\glSecondaryColor3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L7315)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3uiEXT(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb17315c0dd5a0a2).

- [`image\gpu\glSecondaryColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L9212)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3uiv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e70f7849a02072e9).

- [`image\gpu\glSecondaryColor3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L9217)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3uivEXT(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8370)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a5e0af2e0b14a57).

- [`image\gpu\glSecondaryColor3us`](../../docs/core_catalog/bindings/image.lm2#L7830)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3us(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L739)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5eba27ef87712d77).

- [`image\gpu\glSecondaryColor3usEXT`](../../docs/core_catalog/bindings/image.lm2#L7837)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3usEXT(red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ccac57d5762a3c9e).

- [`image\gpu\glSecondaryColor3usv`](../../docs/core_catalog/bindings/image.lm2#L9250)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3usv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L740)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11146f7164637bb6).

- [`image\gpu\glSecondaryColor3usvEXT`](../../docs/core_catalog/bindings/image.lm2#L9255)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColor3usvEXT(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8372)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0898448d36f9364).

- [`image\gpu\glSecondaryColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L24805)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColorFormatNV(size := input_size; type := input_type; stride := input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11924)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_18e1f8baf5543c33).

- [`image\gpu\glSecondaryColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L21066)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColorP3ui(type := input_type; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1924)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_945a08486802df6c).

- [`image\gpu\glSecondaryColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L23873)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSecondaryColorP3uiv(type := input_type; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1925)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8f1c849af55d371).

- [`image\gpu\sg_color_lerp`](../../docs/core_catalog/bindings/image.lm2#L52997)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_color_lerp(color_a := input_color_a; color_b := input_color_b; amount := input_amount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_color.h:157](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f135ca15f0fa0ae5).

- [`image\gpu\sg_color_lerp_precise`](../../docs/core_catalog/bindings/image.lm2#L53004)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_color_lerp_precise(color_a := input_color_a; color_b := input_color_b; amount := input_amount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_color.h:158](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_47d704b9cc76d005).

- [`image\gpu\sg_color_multiply`](../../docs/core_catalog/bindings/image.lm2#L53016)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_color_multiply(color := input_color; scale := input_scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_color.h:159](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_487ac5882f456983).

- [`image\gpu\sg_make_color`](../../docs/core_catalog/bindings/image.lm2#L52295)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_make_color(r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_color.h:1043](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L1043)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_63b3246c7935454a).

- [`image\gpu\sg_make_color_1i`](../../docs/core_catalog/bindings/image.lm2#L52179)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_make_color_1i(rgba := input_rgba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_color.h:156](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_847faeaf4c70010c).

- [`image\gpu\sg_make_color_4b`](../../docs/core_catalog/bindings/image.lm2#L52303)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sg_make_color_4b(r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_color.h:155](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_17b988bbf92b4c34).

- [`image\gpu\sgl_c3b`](../../docs/core_catalog/bindings/image.lm2#L52280)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_c3b(r := input_r; g := input_g; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:901](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L901)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_62abe40058fd790c).

- [`image\gpu\sgl_c3f`](../../docs/core_catalog/bindings/image.lm2#L52507)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_c3f(r := input_r; g := input_g; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:899](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L899)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7f47b2c9c7242c45).

- [`image\gpu\sgl_c4b`](../../docs/core_catalog/bindings/image.lm2#L52340)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_c4b(r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:902](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L902)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_be05953a21f7e275).

- [`image\gpu\sgl_c4f`](../../docs/core_catalog/bindings/image.lm2#L52545)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_c4f(r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:900](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8118c21883364acc).

<a id="family-raster-state-extra-color"></a>
### Color and write masks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `rgba` | Packed current-vertex color. |
| `res`, `in`, `outX`, `outY`, `outZ`, `outW` | Result register, source and component write selectors. |

- [`image\gpu\glWriteMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L38476)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWriteMaskEXT(res := input_res; in := input_in; outX := input_outX; outY := input_outY; outZ := input_outZ; outW := input_outW)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9294)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39fc351cf33824f7).

- [`image\gpu\sgl_c1i`](../../docs/core_catalog/bindings/image.lm2#L52192)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_c1i(rgba := input_rgba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:903](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L903)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f47f52aeae8533b4).

<a id="family-raster-state-precision"></a>
### Tiles, sprites and subpixel precision

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `width`, `height`, `preserveMask` | Tiled-rendering rectangle and mask of contents preserved at begin/end. |
| `pname`, `param`, `params` | Sprite property and value/array. |
| `xbits`, `ybits` | Subpixel precision bits for each axis. |

- [`image\gpu\glSpriteParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L16513)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSpriteParameterfSGIX(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12886)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e77be3a9512010b).

- [`image\gpu\glSpriteParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L23327)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSpriteParameterfvSGIX(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12887)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_109ff5a38a2ac1f1).

- [`image\gpu\glSpriteParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L16975)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSpriteParameteriSGIX(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12888)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05621d297c56e77d).

- [`image\gpu\glSpriteParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L23526)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSpriteParameterivSGIX(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12889)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92d15f496e5dc9b2).

- [`image\gpu\glStartTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L39801)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glStartTilingQCOM(x := input_x; y := input_y; width := input_width; height := input_height; preserveMask := input_preserveMask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:4014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L4014)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88bdcb0da48a6d6c).

- [`image\gpu\glSubpixelPrecisionBiasNV`](../../docs/core_catalog/bindings/image.lm2#L7688)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSubpixelPrecisionBiasNV(xbits := input_xbits; ybits := input_ybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9de870c347138979).

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
