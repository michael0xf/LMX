# Textures, images and samplers — 2

Textures, images and samplers — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L50695) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2277) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-textures"></a>
## Textures, images and samplers

A texture describes image dimensions and format; a sampler controls reading, filtering and boundary handling. Allocate storage, upload pixels, configure the required mip levels and bind the resource to its consuming stage.

<a id="family-textures-lifetime"></a>
### Creation, dimensions and storage

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `width`, `height`, `depth`, `layers`, `levels`, `samples`, `colorSamples`, `coverageSamples`, `fixedSampleLocations`, `fixedsamplelocations` | Texture dimensions, layers and mip levels. level/lod selects a level; samples is the multisample count, and fixedSampleLocations controls sample positions. SDL depth_or_layer_count is 3D depth or array-layer count. |
| `internalformat`, `internalFormat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `attrib_list`, `flags` | Texture/sampler description, storage usage and allowed access. |
| `memory`, `offset` | External memory object with byte offset, or an existing native image/surface. |
| `coord`, `texCoordSet`, `genMode`, `coeffs`, `components`, `mode`, `param`, `params`, `pname` | Coordinate generation or a selected texture property: coordinate set/components, coefficients and value. |

- [`image\gpu\glMultiTexGendEXT`](../../docs/core_catalog/bindings/image.lm2#L11978)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexGendEXT(texunit := input_texunit; coord := input_coord; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7398)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c63ab15163a24fba).

- [`image\gpu\glMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L12528)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexGendvEXT(texunit := input_texunit; coord := input_coord; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7244cbc317750260).

- [`image\gpu\glMultiTexGenfEXT`](../../docs/core_catalog/bindings/image.lm2#L12076)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexGenfEXT(texunit := input_texunit; coord := input_coord; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b44de040feef8824).

- [`image\gpu\glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L12559)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexGenfvEXT(texunit := input_texunit; coord := input_coord; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3791ea1fca9d4a0).

- [`image\gpu\glMultiTexGeniEXT`](../../docs/core_catalog/bindings/image.lm2#L12115)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexGeniEXT(texunit := input_texunit; coord := input_coord; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7402)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95f61983999ad280).

- [`image\gpu\glMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L12598)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexGenivEXT(texunit := input_texunit; coord := input_coord; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7403)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_974f320a8004b1c9).

- [`image\gpu\glPathTexGenNV`](../../docs/core_catalog/bindings/image.lm2#L13956)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPathTexGenNV(texCoordSet := input_texCoordSet; genMode := input_genMode; components := input_components; coeffs := input_coeffs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8b37d5519c728229).

- [`image\gpu\glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L16483)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameterfSGIS(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12439)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2e773af9e26a3fa).

- [`image\gpu\glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L23297)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameterfvSGIS(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_45daa90bef597209).

- [`image\gpu\glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/image.lm2#L16957)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameteriSGIS(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8acf0d2200a24188).

- [`image\gpu\glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L23508)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameterivSGIS(pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12438)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c438901a103f84e).

- [`image\gpu\glPixelTexGenSGIX`](../../docs/core_catalog/bindings/image.lm2#L3480)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPixelTexGenSGIX(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12799)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b14e160e54998478).

- [`image\gpu\glTexGend`](../../docs/core_catalog/bindings/image.lm2#L11962)

  Texture mapping

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexGend(coord := input_coord; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1281) · [SDL_opengl.h:1285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1285)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0388f95fc06316f3).

- [`image\gpu\glTexGendv`](../../docs/core_catalog/bindings/image.lm2#L14849)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexGendv(coord := input_coord; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1289)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_75496b4e89e4486b).

- [`image\gpu\glTexGenf`](../../docs/core_catalog/bindings/image.lm2#L13021)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexGenf(coord := input_coord; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1286)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b4fe086452c27ff).

- [`image\gpu\glTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L14930)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexGenfv(coord := input_coord; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7c3c0e9bbde3aee).

- [`image\gpu\glTexGeni`](../../docs/core_catalog/bindings/image.lm2#L13153)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexGeni(coord := input_coord; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1287)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b09cdf96ae32cd1a).

- [`image\gpu\glTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L15084)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexGeniv(coord := input_coord; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_384b078209f79a33).

- [`image\gpu\glTexGenxOES`](../../docs/core_catalog/bindings/image.lm2#L12947)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexGenxOES(coord := input_coord; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5620)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68a3b2ecc3094e7b).

- [`image\gpu\glTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L14863)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexGenxvOES(coord := input_coord; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5621)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd9382f3c2ddfd83).

- [`image\gpu\glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L20169)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexImage2DMultisampleCoverageNV(target := input_target; coverageSamples := input_coverageSamples; colorSamples := input_colorSamples; internalFormat := input_internalFormat; width := input_width; height := input_height; fixedSampleLocations := input_fixedSampleLocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11541)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58b748f8d48f78a4).

- [`image\gpu\glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L20193)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexImage3DMultisampleCoverageNV(target := input_target; coverageSamples := input_coverageSamples; colorSamples := input_colorSamples; internalFormat := input_internalFormat; width := input_width; height := input_height; depth := input_depth; fixedSampleLocations := input_fixedSampleLocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11542)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf063216633242df).

- [`image\gpu\glTexStorage1D`](../../docs/core_catalog/bindings/image.lm2#L19369)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorage1D(target := input_target; levels := input_levels; internalformat := input_internalformat; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2455)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faddc368fc63d651).

- [`image\gpu\glTexStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19377)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorage1DEXT(target := input_target; levels := input_levels; internalformat := input_internalformat; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8971)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ddb855d97e31270).

- [`image\gpu\glTexStorage2D`](../../docs/core_catalog/bindings/image.lm2#L19395)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorage2D(target := input_target; levels := input_levels; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2456)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d32397b3c2ae333).

- [`image\gpu\glTexStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19404)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorage2DEXT(target := input_target; levels := input_levels; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8972)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1cf73ef094ad6bf).

- [`image\gpu\glTexStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L19504)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorage2DMultisample(target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height; fixedsamplelocations := input_fixedsamplelocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2793)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac9712e959dae167).

- [`image\gpu\glTexStorage3D`](../../docs/core_catalog/bindings/image.lm2#L19548)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorage3D(target := input_target; levels := input_levels; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2457)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44be42a31a062dae).

- [`image\gpu\glTexStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19558)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorage3DEXT(target := input_target; levels := input_levels; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8973)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d4db3346bf801bf).

- [`image\gpu\glTexStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L19638)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorage3DMultisample(target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth; fixedsamplelocations := input_fixedsamplelocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2794)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92d10290d32f271e).

- [`image\gpu\glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/image.lm2#L19606)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorage3DMultisampleOES(target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth; fixedsamplelocations := input_fixedsamplelocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_283cef5115614ba6).

- [`image\gpu\glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19726)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorageAttribs2DEXT(target := input_target; levels := input_levels; internalformat := input_internalformat; width := input_width; height := input_height; attrib_list := input_attrib_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2320)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f55b95eee4e2f53).

- [`image\gpu\glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19684)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorageAttribs3DEXT(target := input_target; levels := input_levels; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth; attrib_list := input_attrib_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faf573d434c0eadf).

- [`image\gpu\glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19746)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorageMem1DEXT(target := input_target; levels := input_levels; internalFormat := input_internalFormat; width := input_width; memory := input_memory; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8091)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_722c89f00d71be5f).

- [`image\gpu\glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19706)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorageMem2DEXT(target := input_target; levels := input_levels; internalFormat := input_internalFormat; width := input_width; height := input_height; memory := input_memory; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8081)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f588ffdd0d2652d8).

- [`image\gpu\glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L19528)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorageMem2DMultisampleEXT(target := input_target; samples := input_samples; internalFormat := input_internalFormat; width := input_width; height := input_height; fixedSampleLocations := input_fixedSampleLocations; memory := input_memory; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8082)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dce880dc213416cc).

- [`image\gpu\glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19662)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorageMem3DEXT(target := input_target; levels := input_levels; internalFormat := input_internalFormat; width := input_width; height := input_height; depth := input_depth; memory := input_memory; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8083)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3d25f08de6f8e0a).

- [`image\gpu\glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L19584)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorageMem3DMultisampleEXT(target := input_target; samples := input_samples; internalFormat := input_internalFormat; width := input_width; height := input_height; depth := input_depth; fixedSampleLocations := input_fixedSampleLocations; memory := input_memory; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8084)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0309ce1bc13edda).

- [`image\gpu\glTexStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L14285)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexStorageSparseAMD(target := input_target; internalFormat := input_internalFormat; width := input_width; height := input_height; depth := input_depth; layers := input_layers; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fc095b63fedaa27).

- [`image\gpu\glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L30784)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureImage2DMultisampleCoverageNV(texture := input_texture; target := input_target; coverageSamples := input_coverageSamples; colorSamples := input_colorSamples; internalFormat := input_internalFormat; width := input_width; height := input_height; fixedSampleLocations := input_fixedSampleLocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11545)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3f837d57b56573e).

- [`image\gpu\glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L30760)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureImage3DMultisampleCoverageNV(texture := input_texture; target := input_target; coverageSamples := input_coverageSamples; colorSamples := input_colorSamples; internalFormat := input_internalFormat; width := input_width; height := input_height; depth := input_depth; fixedSampleLocations := input_fixedSampleLocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11546)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd59666dec56b3e5).

<a id="family-textures-pixels"></a>
### Pixel transfer and reading

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `xoffset`, `yoffset`, `zoffset`, `dstX`, `dstY`, `dstZ`, `srcX`, `srcY`, `srcZ`, `width`, `height`, `depth`, `srcWidth`, `srcHeight`, `srcDepth` | Region origin and dimensions in pixels or texels. src/dst refer to source and destination images; 3D regions also have depth. |
| `format`, `internalformat`, `internalFormat`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `pixels` | Pixel storage: input to Upload/Image/SubImage and output of Get/Read. With a pixel-buffer object bound, the pointer can specify a buffer offset. |
| `size4d`, `border`, `woffset` | Readback capacity in bytes, compressed-image size, fourth-dimension extent/offset and the operation’s border. |
| `level`, `dstLevel`, `srcLevel` | Mip level, layer or cubemap face; sourceBaseLevel/sourceLevelCount selects a mip-level range. |
| `srcName`, `dstName`, `srcTarget`, `dstTarget`, `srcGpu`, `dstGpuMask` | Copy pass and source/destination images or region descriptions; multi-GPU copies select source GPU and destination mask separately. |
| `samples`, `fixedSampleLocations`, `fixedsamplelocations` | Multisample count/positions, or scaling filter for a copy. |

- [`image\gpu\glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L13812)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexImage1DEXT(texunit := input_texunit; target := input_target; level := input_level; internalformat := input_internalformat; width := input_width; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7413)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_821a9b7945eb8af9).

- [`image\gpu\glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L13879)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexImage2DEXT(texunit := input_texunit; target := input_target; level := input_level; internalformat := input_internalformat; width := input_width; height := input_height; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7414)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f479e23b3bb804e2).

- [`image\gpu\glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L13909)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexImage3DEXT(texunit := input_texunit; target := input_target; level := input_level; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7426)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4800a2165706868).

- [`image\gpu\glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L13762)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexSubImage1DEXT(texunit := input_texunit; target := input_target; level := input_level; xoffset := input_xoffset; width := input_width; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7415)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_101baf37d80c6e6d).

- [`image\gpu\glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L13657)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexSubImage2DEXT(texunit := input_texunit; target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; width := input_width; height := input_height; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7416)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3328a1a97c40095d).

- [`image\gpu\glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L13597)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexSubImage3DEXT(texunit := input_texunit; target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; width := input_width; height := input_height; depth := input_depth; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7427)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a88c698ca4696f6).

- [`image\gpu\glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L28329)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMulticastCopyImageSubDataNV(srcGpu := input_srcGpu; dstGpuMask := input_dstGpuMask; srcName := input_srcName; srcTarget := input_srcTarget; srcLevel := input_srcLevel; srcX := input_srcX; srcY := input_srcY; srcZ := input_srcZ; dstName := input_dstName; dstTarget := input_dstTarget; dstLevel := input_dstLevel; dstX := input_dstX; dstY := input_dstY; dstZ := input_dstZ; srcWidth := input_srcWidth; srcHeight := input_srcHeight; srcDepth := input_srcDepth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e32448a2e77ed87).

- [`image\gpu\glTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L18479)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexImage1D(target := input_target; level := input_level; internalFormat := input_internalFormat; width := input_width; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1327)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b66b4a440db24d14).

- [`image\gpu\glTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L18505)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexImage2D(target := input_target; level := input_level; internalFormat := input_internalFormat; width := input_width; height := input_height; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1333)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8ace0ef2dad245c).

- [`image\gpu\glTexImage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L19494)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexImage2DMultisample(target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height; fixedsamplelocations := input_fixedsamplelocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_860f1a48a61d1965).

- [`image\gpu\glTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L18533)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexImage3D(target := input_target; level := input_level; internalFormat := input_internalFormat; width := input_width; height := input_height; depth := input_depth; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2237)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e82f5e769e7b1b19).

- [`image\gpu\glTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17405)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexImage3DEXT(target := input_target; level := input_level; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8646)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_163eb90a7f8d3ec1).

- [`image\gpu\glTexImage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L19627)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexImage3DMultisample(target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth; fixedsamplelocations := input_fixedsamplelocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_537480a7ab5693cf).

- [`image\gpu\glTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L17378)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexImage3DOES(target := input_target; level := input_level; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90797a9e3a276404).

- [`image\gpu\glTexImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L17512)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexImage4DSGIS(target := input_target; level := input_level; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth; size4d := input_size4d; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12501)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_528b8910a4af19ff).

- [`image\gpu\glTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L18389)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexSubImage1D(target := input_target; level := input_level; xoffset := input_xoffset; width := input_width; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f3a4e2c3bc85787).

- [`image\gpu\glTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L18411)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexSubImage1DEXT(target := input_target; level := input_level; xoffset := input_xoffset; width := input_width; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f24f286d22ced8f1).

- [`image\gpu\glTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L18341)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexSubImage2D(target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; width := input_width; height := input_height; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87a39f44bfb6af48).

- [`image\gpu\glTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L18367)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexSubImage2DEXT(target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; width := input_width; height := input_height; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7dcfbe07daa8aa13).

- [`image\gpu\glTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L18204)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexSubImage3D(target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; width := input_width; height := input_height; depth := input_depth; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35bcdb43c5d83762).

- [`image\gpu\glTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L18263)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexSubImage3DEXT(target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; width := input_width; height := input_height; depth := input_depth; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8647)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7175d1a5ddeefc38).

- [`image\gpu\glTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L18234)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexSubImage3DOES(target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; width := input_width; height := input_height; depth := input_depth; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L589)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c0758fab9381b46).

- [`image\gpu\glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L17933)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexSubImage4DSGIS(target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; woffset := input_woffset; width := input_width; height := input_height; depth := input_depth; size4d := input_size4d; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12502)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_262ff5b4ff5e27b2).

- [`image\gpu\glTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L30396)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureImage1DEXT(texture := input_texture; target := input_target; level := input_level; internalformat := input_internalformat; width := input_width; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7376)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_219547696d1fa5ee).

- [`image\gpu\glTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L30424)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureImage2DEXT(texture := input_texture; target := input_target; level := input_level; internalformat := input_internalformat; width := input_width; height := input_height; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7377)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_146fa2d5ef3af2dd).

- [`image\gpu\glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L30686)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureImage2DMultisampleNV(texture := input_texture; target := input_target; samples := input_samples; internalFormat := input_internalFormat; width := input_width; height := input_height; fixedSampleLocations := input_fixedSampleLocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11543)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04f225492a53dd96).

- [`image\gpu\glTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L30454)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureImage3DEXT(texture := input_texture; target := input_target; level := input_level; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth; border := input_border; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7389)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48fe3480af5b563a).

- [`image\gpu\glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L30710)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureImage3DMultisampleNV(texture := input_texture; target := input_target; samples := input_samples; internalFormat := input_internalFormat; width := input_width; height := input_height; depth := input_depth; fixedSampleLocations := input_fixedSampleLocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11544)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_674ec5134ff9d72c).

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `texunit`, `sampler`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `n` | Texture/sampler pairs, pass, first slot and binding/object count. |
| `filter`, `weights` | Selected filter and its weight array. |
| `layer`, `focalPoint`, `focalX`, `focalY`, `gainX`, `gainY`, `foveaArea` | Foveated-rendering layer/focal point: position, per-axis gain and high-detail area. |

- [`image\gpu\glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L12621)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexParameterIivEXT(texunit := input_texunit; target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_428abd86e2e9506c).

- [`image\gpu\glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L12645)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexParameterIuivEXT(texunit := input_texunit; target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7496)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6e870b021af95e8).

- [`image\gpu\glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L12099)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexParameterfEXT(texunit := input_texunit; target := input_target; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7411)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df2c02384ba6e28a).

- [`image\gpu\glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L12582)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexParameterfvEXT(texunit := input_texunit; target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7412)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e0ccf1f64a9d9d2).

- [`image\gpu\glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L12138)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexParameteriEXT(texunit := input_texunit; target := input_target; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7409)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_698f8bc2e7226bec).

- [`image\gpu\glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L12629)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexParameterivEXT(texunit := input_texunit; target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7410)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27872552cf3e07b3).

- [`image\gpu\glSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L31717)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplerParameterIiv(sampler := input_sampler; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1878)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f50c965869993630).

- [`image\gpu\glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L31737)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplerParameterIivEXT(sampler := input_sampler; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acd3a534d6d8fb71).

- [`image\gpu\glSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L31744)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplerParameterIivOES(sampler := input_sampler; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8488bb975b583f7f).

- [`image\gpu\glSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L31811)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplerParameterIuiv(sampler := input_sampler; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1879)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f93b76da84b59e4).

- [`image\gpu\glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L31824)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplerParameterIuivEXT(sampler := input_sampler; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f8d1ca3d80e6de0).

- [`image\gpu\glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L31831)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplerParameterIuivOES(sampler := input_sampler; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L615)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bed35bf6fdcb77b).

- [`image\gpu\glSamplerParameterf`](../../docs/core_catalog/bindings/image.lm2#L29637)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplerParameterf(sampler := input_sampler; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1876)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_010a505b0fc986c2).

- [`image\gpu\glSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L31651)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplerParameterfv(sampler := input_sampler; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1877)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_224b1491a2392165).

- [`image\gpu\glSamplerParameteri`](../../docs/core_catalog/bindings/image.lm2#L29750)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplerParameteri(sampler := input_sampler; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee8dc88e184560a6).

- [`image\gpu\glSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L31724)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSamplerParameteriv(sampler := input_sampler; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1875)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76939814d7e4f41f).

- [`image\gpu\glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L23274)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexBumpParameterfvATI(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6377)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2402a4595ca6819).

- [`image\gpu\glTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L23485)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexBumpParameterivATI(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6376)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd238948843d98da).

- [`image\gpu\glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L14301)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexFilterFuncSGIS(target := input_target; filter := input_filter; n := input_n; weights := input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12533)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca4bf79e21b0dade).

- [`image\gpu\glTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L15184)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameterIiv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1551)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e571667132529e28).

- [`image\gpu\glTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L15191)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameterIivEXT(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8823)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e974704f0f89d12).

- [`image\gpu\glTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L15238)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameterIivOES(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L610)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6d03d1c24f0fa15).

- [`image\gpu\glTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L15252)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameterIuiv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1552)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e9be3e5730f9369e).

- [`image\gpu\glTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L15259)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameterIuivEXT(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8824)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f18d66b3c573c41f).

- [`image\gpu\glTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L15272)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameterIuivOES(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L611)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88c2db4060d58e9e).

- [`image\gpu\glTexParameterf`](../../docs/core_catalog/bindings/image.lm2#L13113)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameterf(target := input_target; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1308)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4656582175b4050c).

- [`image\gpu\glTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L15070)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameterfv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c381eca0bf8a4ab).

- [`image\gpu\glTexParameteri`](../../docs/core_catalog/bindings/image.lm2#L13266)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameteri(target := input_target; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1309)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb33075e589ec1ba).

- [`image\gpu\glTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L15225)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameteriv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1313)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d57d50bf9fc6fe37).

- [`image\gpu\glTexParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L13007)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameterxOES(target := input_target; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5557)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8eef13ff652dabaf).

- [`image\gpu\glTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L14916)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexParameterxvOES(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5558)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98ae4bb993ae5cb1).

- [`image\gpu\glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L39663)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureFoveationParametersQCOM(texture := input_texture; layer := input_layer; focalPoint := input_focalPoint; focalX := input_focalX; focalY := input_focalY; gainX := input_gainX; gainY := input_gainY; foveaArea := input_foveaArea)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3962)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2737e31b4926b2dd).

- [`image\gpu\glTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L31783)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureParameterIiv(texture := input_texture; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3081)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa17da109305ac59).

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `s`, `t`, `r`, `q`, `v`, `w`, `x`, `y`, `z`, `coords`, `p` | Texture-coordinate components or their array. Vector variants read the number of components stated in the method name. |
| `target`, `texture`, `texunit` | Texture unit or object whose coordinates are set/read. |
| `pointer`, `ptr`, `stride`, `ptrstride`, `size`, `type` | Coordinate array or buffer with offset; size is component count, type is component type, and stride is record spacing in bytes. vaobj selects a vertex array. |
| `coord`, `count`, `n`, `tc`, `rc`, `swizzle`, `dst` | Selected coordinate, record count, component swizzle and result storage. |
| `nx`, `ny`, `nz`, `g`, `b`, `a`, `c` | Additional normal or color in combined vertex-submission methods. |

- [`image\gpu\glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/image.lm2#L23088)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2dvARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2968)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_602e204526cfef2a).

- [`image\gpu\glMultiTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L16615)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2f(target := input_target; s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2747)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15b0f3a2528d5ace).

- [`image\gpu\glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/image.lm2#L16622)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2fARB(target := input_target; s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2969)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97e925c5d96f4642).

- [`image\gpu\glMultiTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L23413)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2fv(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2749)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b56df0598530f1ae).

- [`image\gpu\glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/image.lm2#L23419)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2fvARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2970)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c538731e8912e56).

- [`image\gpu\glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L16870)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2hNV(target := input_target; s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10607)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edfc517b59453729).

- [`image\gpu\glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L23461)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2hvNV(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10608)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7f72c13fa39cecc).

- [`image\gpu\glMultiTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L17654)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2i(target := input_target; s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2751)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38f5d9e9b20de3be).

- [`image\gpu\glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/image.lm2#L17661)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2iARB(target := input_target; s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2971)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5567d2ce376cf1b5).

- [`image\gpu\glMultiTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L23601)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2iv(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2753)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_831de5efb65a5ef3).

- [`image\gpu\glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/image.lm2#L23607)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2ivARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2972)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08070b47a88a8cf4).

- [`image\gpu\glMultiTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L19182)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2s(target := input_target; s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2755)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cea54d25182bdd4).

- [`image\gpu\glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/image.lm2#L19189)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2sARB(target := input_target; s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2973)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42949b437e8c036c).

- [`image\gpu\glMultiTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L23729)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2sv(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2757)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4788358aa91df6e).

- [`image\gpu\glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/image.lm2#L23735)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2svARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2974)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fcfd9aaa72427bca).

- [`image\gpu\glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L16360)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2xOES(texture := input_texture; s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5592)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa37bab347dad5ae).

- [`image\gpu\glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L23169)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2xvOES(texture := input_texture; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3a3d8fbce09e8ff).

- [`image\gpu\glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L11517)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3bOES(texture := input_texture; s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5382)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f356c97871fba3a9).

- [`image\gpu\glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L22965)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3bvOES(texture := input_texture; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5383)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e81b6f3e9d324912).

- [`image\gpu\glMultiTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L11701)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3d(target := input_target; s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2759)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3044121bf182ff31).

- [`image\gpu\glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/image.lm2#L11709)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3dARB(target := input_target; s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2975)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9f9e85bc6fe4b17).

- [`image\gpu\glMultiTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L23094)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3dv(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2761)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6618875c69eb8e89).

- [`image\gpu\glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/image.lm2#L23100)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3dvARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2976)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eca29dac40af0e58).

- [`image\gpu\glMultiTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L16691)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3f(target := input_target; s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_74f1af255008e5b5).

- [`image\gpu\glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/image.lm2#L16699)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3fARB(target := input_target; s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2977)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c35b4ad32bc2795).

- [`image\gpu\glMultiTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L23425)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3fv(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2765)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2eb2061be52c7d9).

- [`image\gpu\glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/image.lm2#L23431)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3fvARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2978)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12cf2cd3adbb66eb).

- [`image\gpu\glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L16886)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3hNV(target := input_target; s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10609)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89df083b4bacf2b3).

- [`image\gpu\glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L23467)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3hvNV(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10610)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73bbdd8c501a41c5).

- [`image\gpu\glMultiTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L17707)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3i(target := input_target; s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2767)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77341d54a7574c3b).

- [`image\gpu\glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/image.lm2#L17715)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3iARB(target := input_target; s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2979)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_262dc2dcaa95d7fb).

- [`image\gpu\glMultiTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L23613)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3iv(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2769)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a4300f51375b7a8).

- [`image\gpu\glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/image.lm2#L23619)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3ivARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2980)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00198742827d86c8).

- [`image\gpu\glMultiTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L19235)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3s(target := input_target; s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2771)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9e6fed052a3c680).

- [`image\gpu\glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/image.lm2#L19243)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3sARB(target := input_target; s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2981)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_471d87ff97646478).

- [`image\gpu\glMultiTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L23741)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3sv(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2773)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ace57743d33a5ed).

- [`image\gpu\glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/image.lm2#L23747)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3svARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2982)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad8801e669cfa09d).

- [`image\gpu\glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L16376)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3xOES(texture := input_texture; s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5594)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_559f6fadd22c8517).

- [`image\gpu\glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L23175)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3xvOES(texture := input_texture; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5595)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea7c637b290641af).

- [`image\gpu\glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L11535)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4bOES(texture := input_texture; s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5384)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a22bc5482464732).

- [`image\gpu\glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L22971)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4bvOES(texture := input_texture; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5385)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_373430fad436f370).

- [`image\gpu\glMultiTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L11761)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4d(target := input_target; s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc508c71983355bc).

- [`image\gpu\glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/image.lm2#L11770)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4dARB(target := input_target; s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10b28031612927b5).

- [`image\gpu\glMultiTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L23106)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4dv(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2777)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a31a938fac707fe).

- [`image\gpu\glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/image.lm2#L23112)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4dvARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2984)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ced73e4e2c174f6).

- [`image\gpu\glMultiTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L16751)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4f(target := input_target; s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2779)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d4c12460ddee078).

- [`image\gpu\glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/image.lm2#L16760)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4fARB(target := input_target; s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2985)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_abf945e2f70d2ebd).

- [`image\gpu\glMultiTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L23437)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4fv(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2781)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d4d4e4378da4766f).

- [`image\gpu\glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/image.lm2#L23443)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4fvARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2986)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a84764e180262506).

- [`image\gpu\glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L16904)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4hNV(target := input_target; s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10611)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f692d6bdf7f12345).

- [`image\gpu\glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L23473)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4hvNV(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ac97e6cceb74282).

- [`image\gpu\glMultiTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L17767)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4i(target := input_target; s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2783)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cbdb25044fdac1a).

- [`image\gpu\glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/image.lm2#L17776)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4iARB(target := input_target; s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a586adb5aaa0d550).

- [`image\gpu\glMultiTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L23625)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4iv(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e07fe2f0862f4ca3).

- [`image\gpu\glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/image.lm2#L23631)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4ivARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2988)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e124cc857bdca33).

- [`image\gpu\glMultiTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L19278)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4s(target := input_target; s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2787)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0559c8c398a0074d).

- [`image\gpu\glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/image.lm2#L19287)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4sARB(target := input_target; s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2989)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7af7159e5e0d9f5e).

- [`image\gpu\glMultiTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L23753)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4sv(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2789)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96de3de7762e0fd0).

- [`image\gpu\glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/image.lm2#L23759)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4svARB(target := input_target; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:2990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2990)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0cf347bb627135eb).

- [`image\gpu\glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L16394)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4xOES(texture := input_texture; s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5547)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f15f769f1e65cba8).

- [`image\gpu\glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L23181)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4xvOES(texture := input_texture; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5596)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4dbcb8e99321d368).

- [`image\gpu\glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L14461)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP1ui(texture := input_texture; type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1910)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a916483e5c16a199).

- [`image\gpu\glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L15285)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP1uiv(texture := input_texture; type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1911)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28d02b13c977a735).

- [`image\gpu\glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L14468)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP2ui(texture := input_texture; type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1912)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d0abc7567817697).

- [`image\gpu\glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L15292)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP2uiv(texture := input_texture; type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1913)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b8e02fc7d5d13b7).

- [`image\gpu\glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L14475)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP3ui(texture := input_texture; type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1914)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c5e5a65a0dad1c2).

- [`image\gpu\glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L15299)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP3uiv(texture := input_texture; type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1915)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d512c4dbc0c7454e).

- [`image\gpu\glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L14482)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP4ui(texture := input_texture; type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1916)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd37e86fa980d25a).

- [`image\gpu\glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L15306)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP4uiv(texture := input_texture; type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1917)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f0ceee008d86885).

- [`image\gpu\glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L17550)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexCoordPointerEXT(texunit := input_texunit; size := input_size; type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7393)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_359bf4a8685ac682).

- [`image\gpu\glPassTexCoordATI`](../../docs/core_catalog/bindings/image.lm2#L38433)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPassTexCoordATI(dst := input_dst; coord := input_coord; swizzle := input_swizzle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6509)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92c846bb0f05352e).

- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L33371)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN(rc := input_rc; s := input_s; t := input_t; r := input_r; g := input_g; b := input_b; a := input_a; nx := input_nx; ny := input_ny; nz := input_nz; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13193)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efa166866a358435).

- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L41342)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN(rc := input_rc; tc := input_tc; c := input_c; n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13194)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ae2ba9fd72685f9).

- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L33337)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN(rc := input_rc; s := input_s; t := input_t; nx := input_nx; ny := input_ny; nz := input_nz; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13191)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5625ae68c9bee8eb).

- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L41427)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN(rc := input_rc; tc := input_tc; n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13192)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4449bb7e5e6a6c84).

- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L33268)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fVertex3fSUN(rc := input_rc; s := input_s; t := input_t; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_369fbd051cf0d51a).

- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L41382)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fVertex3fvSUN(rc := input_rc; tc := input_tc; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13190)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7529e9849cbe5213).

- [`image\gpu\glTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L2629)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1bOES(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5386)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_caae2c2c7f3c807b).

- [`image\gpu\glTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L7990)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1bvOES(coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5387)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78aa5807c236c3b1).

- [`image\gpu\glTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L2966)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1d(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1075)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9dd30f84f3802fc).

- [`image\gpu\glTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L8272)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1dv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1095)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5977602c174cfa7).

- [`image\gpu\glTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L4881)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1f(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3bc97d5a6f52dbc).

- [`image\gpu\glTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L8721)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1fv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1096)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11f94a5c9a678f9f).

- [`image\gpu\glTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L5308)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1hNV(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10597)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1ccd3dc5f5b3af0).

- [`image\gpu\glTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L8799)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1hvNV(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10598)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d748c1e9c528e70).

- [`image\gpu\glTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L5734)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1i(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78277937fbac35af).

- [`image\gpu\glTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L8957)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1iv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1097)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe8b46897b59cc8a).

- [`image\gpu\glTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L6043)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1s(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1078)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11378276e088a36e).

- [`image\gpu\glTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L9106)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1sv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1098)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed32032b28c43260).

- [`image\gpu\glTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L4212)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1xOES(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8911dcb3e74780c7).

- [`image\gpu\glTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L8365)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord1xvOES(coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5613)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a00c0e9746176263).

- [`image\gpu\glTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L2640)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2bOES(s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5388)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3201cbda89d22ce).

- [`image\gpu\glTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L7995)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2bvOES(coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5389)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a54490fbfe0d69a).

- [`image\gpu\glTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L2977)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2d(s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1080)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_025fea4a3a712c17).

- [`image\gpu\glTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L8277)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2dv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1100)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94519a0e8989178e).

- [`image\gpu\glTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L4901)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2f(s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1081)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da391eb081125e0f).

- [`image\gpu\glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L4960)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor3fVertex3fSUN(s := input_s; t := input_t; r := input_r; g := input_g; b := input_b; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13171)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab3f8ae00e46c58b).

- [`image\gpu\glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L8568)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor3fVertex3fvSUN(tc := input_tc; c := input_c; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13172)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c701efaf888227bc).

- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L4872)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4fNormal3fVertex3fSUN(s := input_s; t := input_t; r := input_r; g := input_g; b := input_b; a := input_a; nx := input_nx; ny := input_ny; nz := input_nz; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2243baa02ca6c144).

- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L8547)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4fNormal3fVertex3fvSUN(tc := input_tc; c := input_c; n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13176)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b96a20db71c9c5b9).

- [`image\gpu\glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L24462)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4ubVertex3fSUN(s := input_s; t := input_t; r := input_r; g := input_g; b := input_b; a := input_a; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13169)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5281a5909fac2c37).

- [`image\gpu\glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L41288)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4ubVertex3fvSUN(tc := input_tc; c := input_c; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13170)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9852c0f6ea50c34e).

- [`image\gpu\glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L4804)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2fNormal3fVertex3fSUN(s := input_s; t := input_t; nx := input_nx; ny := input_ny; nz := input_nz; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6dceb86a38dd6bc).

- [`image\gpu\glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L8581)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2fNormal3fVertex3fvSUN(tc := input_tc; n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33cf9b553ae41312).

- [`image\gpu\glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L4992)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2fVertex3fSUN(s := input_s; t := input_t; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13165)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_227c8d6df9ea3b6d).

- [`image\gpu\glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L8592)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2fVertex3fvSUN(tc := input_tc; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13166)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed94fe13f1f9fae3).

- [`image\gpu\glTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L8726)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2fv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca345d9e74690176).

- [`image\gpu\glTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L5319)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2hNV(s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10599)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23bcacc6d5897d19).

- [`image\gpu\glTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L8804)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2hvNV(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10600)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89831dd9caceddba).

- [`image\gpu\glTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L5745)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2i(s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1082)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22cc9ece256010d5).

- [`image\gpu\glTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L8962)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2iv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1102)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb024cf6a9f42673).

- [`image\gpu\glTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L6054)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2s(s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1083)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_883605b6d77afd86).

- [`image\gpu\glTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L9111)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2sv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d89eb2b067d0875f).

- [`image\gpu\glTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L4232)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2xOES(s := input_s; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_101bf85dbffc0255).

- [`image\gpu\glTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L8370)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord2xvOES(coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5615)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec4cb99488c41401).

- [`image\gpu\glTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L2653)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3bOES(s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5390)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_354466c2d4283774).

- [`image\gpu\glTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L8000)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3bvOES(coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5391)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee9fd2638ec075e3).

- [`image\gpu\glTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L2990)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3d(s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1085)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c5ed0081a214e4e).

- [`image\gpu\glTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L8282)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3dv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1105)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32f553076ab66b95).

- [`image\gpu\glTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L4937)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3f(s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1086)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3ae6fb3221cb07f).

- [`image\gpu\glTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L8731)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3fv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1106)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6848dd4985aeeaa).

- [`image\gpu\glTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L5332)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3hNV(s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10601)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29b1d945d285e5dd).

- [`image\gpu\glTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L8809)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3hvNV(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10602)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7ac431143aa1f0c).

- [`image\gpu\glTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L5758)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3i(s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1087)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c4efa9f694dff25).

- [`image\gpu\glTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L8967)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3iv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f16a4d7a8be60638).

- [`image\gpu\glTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L6067)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3s(s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19348523590a1645).

- [`image\gpu\glTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L9116)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3sv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_081abacb34de6814).

- [`image\gpu\glTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L4245)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3xOES(s := input_s; t := input_t; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5616)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad72431690868880).

- [`image\gpu\glTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L8375)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord3xvOES(coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5617)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_182254344440b7b2).

- [`image\gpu\glTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L2668)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4bOES(s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5392)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0f1febe07c8d575).

- [`image\gpu\glTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L8005)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4bvOES(coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5393)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdedb01c3279fcae).

- [`image\gpu\glTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L3005)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4d(s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1090)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_788e4d9d71d5650d).

- [`image\gpu\glTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L8287)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4dv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1110)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7bfb6411866442f9).

- [`image\gpu\glTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L4975)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4f(s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1091)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5df7e811300eda7).

- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L4841)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4fColor4fNormal3fVertex4fSUN(s := input_s; t := input_t; p := input_p; q := input_q; r := input_r; g := input_g; b := input_b; a := input_a; nx := input_nx; ny := input_ny; nz := input_nz; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13177)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7938fe1e00f1913f).

- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L8555)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4fColor4fNormal3fVertex4fvSUN(tc := input_tc; c := input_c; n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c84b349ac7bcf92).

- [`image\gpu\glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L4924)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4fVertex4fSUN(s := input_s; t := input_t; p := input_p; q := input_q; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13167)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_066e07a6379561ab).

- [`image\gpu\glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L8598)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4fVertex4fvSUN(tc := input_tc; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:13168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13168)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1172e46b79b62729).

- [`image\gpu\glTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L8736)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4fv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f293756f84c058c).

- [`image\gpu\glTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L5347)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4hNV(s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10603)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71491e66aa5d0a58).

- [`image\gpu\glTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L8814)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4hvNV(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_764e3cb1bd87677f).

- [`image\gpu\glTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L5773)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4i(s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1092)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b781ada12008e91).

- [`image\gpu\glTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L8972)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4iv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1112)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32effadda6f6bf87).

- [`image\gpu\glTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L6082)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4s(s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1093)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e73931b6d5cbb44).

- [`image\gpu\glTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L9121)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4sv(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dc7c1392f79f69f).

- [`image\gpu\glTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L4260)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4xOES(s := input_s; t := input_t; r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5618)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3046765843728de).

- [`image\gpu\glTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L8380)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoord4xvOES(coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5619)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b42defe9d3af586).

- [`image\gpu\glTexCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L24812)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordFormatNV(size := input_size; type := input_type; stride := input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11922)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f8fddf68fb03fd0e).

- [`image\gpu\glTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L21083)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordP1ui(type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1902)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c1e059ecefc75dc).

- [`image\gpu\glTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L23890)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordP1uiv(type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1903)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5e45a445b615665).

- [`image\gpu\glTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L21089)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordP2ui(type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1904)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca097969e67209c6).

- [`image\gpu\glTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L23896)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordP2uiv(type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1905)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71d90f370dc98990).

- [`image\gpu\glTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L21095)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordP3ui(type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1906)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_557c28dfc1242d80).

- [`image\gpu\glTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L23902)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordP3uiv(type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1907)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c1d4ba0ef69ece7).

- [`image\gpu\glTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L21101)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordP4ui(type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1908)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52d875dafe8dd0d3).

- [`image\gpu\glTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L23908)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordP4uiv(type := input_type; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1909)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_462a6dd39a7e732c).

- [`image\gpu\glTexCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L24879)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordPointer(size := input_size; type := input_type; stride := input_stride; ptr := input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54f3ac2561559cf1).

- [`image\gpu\glTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L24846)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordPointerEXT(size := input_size; type := input_type; stride := input_stride; count := input_count; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9083)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_294568361e48371b).

- [`image\gpu\glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L24775)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordPointerListIBM(size := input_size; type := input_type; stride := input_stride; pointer := input_pointer; ptrstride := input_ptrstride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9526)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2047797bb87904d6).

- [`image\gpu\glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L24957)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexCoordPointervINTEL(size := input_size; type := input_type; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9609)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9927166e6c172651).

<a id="family-textures-settings"></a>
### Color, sampling and environment settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `textures`, `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `alpha`, `red`, `green`, `blue` | Texture color-modulation factors. |
| `mode`, `face` | Blend/scale mode or selected face/texture-environment mode. |
| `n`, `priorities`, `points` | Texture count and priorities, color/control-point table or texture debug name. |

- [`image\gpu\glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/image.lm2#L12091)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexEnvfEXT(texunit := input_texunit; target := input_target; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7394)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_693cbc107edb33c6).

- [`image\gpu\glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L12574)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexEnvfvEXT(texunit := input_texunit; target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7395)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f581126dfe74ae3).

- [`image\gpu\glMultiTexEnviEXT`](../../docs/core_catalog/bindings/image.lm2#L12130)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexEnviEXT(texunit := input_texunit; target := input_target; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7396)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f871c26c99ae455).

- [`image\gpu\glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L12613)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMultiTexEnvivEXT(texunit := input_texunit; target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7397)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6225074f9acdcb18).

- [`image\gpu\glPrioritizeTextures`](../../docs/core_catalog/bindings/image.lm2#L27437)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPrioritizeTextures(n := input_n; textures := input_textures; priorities := input_priorities)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1352)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_419a705cf2fa5b2c).

- [`image\gpu\glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L27424)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPrioritizeTexturesEXT(n := input_n; textures := input_textures; priorities := input_priorities)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8865)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3737182e00aa17b6).

- [`image\gpu\glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/image.lm2#L27451)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPrioritizeTexturesxOES(n := input_n; textures := input_textures; priorities := input_priorities)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5603)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_defd266a66d437c9).

- [`image\gpu\glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L20328)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSharpenTexFuncSGIS(target := input_target; n := input_n; points := input_points)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12481)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3faef8b2329dec4).

- [`image\gpu\glTexEnvf`](../../docs/core_catalog/bindings/image.lm2#L13106)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexEnvf(target := input_target; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63a85b311b951b11).

- [`image\gpu\glTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L15063)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexEnvfv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1301)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1fd513832531a59).

- [`image\gpu\glTexEnvi`](../../docs/core_catalog/bindings/image.lm2#L13259)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexEnvi(target := input_target; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1299)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d9b21bad33feb61).

- [`image\gpu\glTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L15218)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexEnviv(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1302)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dfbb02deaddcbe8).

- [`image\gpu\glTexEnvxOES`](../../docs/core_catalog/bindings/image.lm2#L13000)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexEnvxOES(target := input_target; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5555)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4c10751d1472199).

- [`image\gpu\glTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L14909)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexEnvxvOES(target := input_target; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5556)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fd8b432dd08312e).

- [`image\gpu\glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L2512)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureColorMaskSGIS(red := input_red; green := input_green; blue := input_blue; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12516)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9afd767ce62d8e5).

- [`image\gpu\glTextureLightEXT`](../../docs/core_catalog/bindings/image.lm2#L3646)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureLightEXT(pname := input_pname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8036)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12b1b289fce08536).

- [`image\gpu\glTextureMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L3293)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureMaterialEXT(face := input_face; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8037)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d94da8ff031de45).

- [`image\gpu\glTextureNormalEXT`](../../docs/core_catalog/bindings/image.lm2#L3500)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureNormalEXT(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8875)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6783ae0d122eb03).

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `buffer`, `memory`, `offset`, `size` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |
| `level`, `layer`, `xoffset`, `yoffset`, `zoffset`, `width`, `height`, `depth`, `commit` | Sparse-texture region and whether its pages are committed or released. |

- [`image\gpu\glTexAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L21860)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexAttachMemoryNV(target := input_target; memory := input_memory; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10673)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e00e40b61d67390).

- [`image\gpu\glTexBuffer`](../../docs/core_catalog/bindings/image.lm2#L14421)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexBuffer(target := input_target; internalformat := input_internalformat; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1667)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae6da99d240e383e).

- [`image\gpu\glTexBufferARB`](../../docs/core_catalog/bindings/image.lm2#L14428)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexBufferARB(target := input_target; internalformat := input_internalformat; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4641)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_99be46fab6a9f73f).

- [`image\gpu\glTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L14435)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexBufferEXT(target := input_target; internalformat := input_internalformat; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8676)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbcf3fcd52458039).

- [`image\gpu\glTexBufferOES`](../../docs/core_catalog/bindings/image.lm2#L14448)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexBufferOES(target := input_target; internalformat := input_internalformat; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L640)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2464cf8570a31a38).

- [`image\gpu\glTexBufferRange`](../../docs/core_catalog/bindings/image.lm2#L14797)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexBufferRange(target := input_target; internalformat := input_internalformat; buffer := input_buffer; offset := input_offset; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2792)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83d8327f0b6f2f38).

- [`image\gpu\glTexBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L14771)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexBufferRangeEXT(target := input_target; internalformat := input_internalformat; buffer := input_buffer; offset := input_offset; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3230678b8f666c59).

- [`image\gpu\glTexBufferRangeOES`](../../docs/core_catalog/bindings/image.lm2#L14780)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexBufferRangeOES(target := input_target; internalformat := input_internalformat; buffer := input_buffer; offset := input_offset; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e67d38843023f644).

- [`image\gpu\glTexPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L18174)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexPageCommitmentARB(target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; width := input_width; height := input_height; depth := input_depth; commit := input_commit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4595)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6890ea4727e780fc).

- [`image\gpu\glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L18149)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexPageCommitmentEXT(target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; width := input_width; height := input_height; depth := input_depth; commit := input_commit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2037)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49f8d142de4b5cde).

- [`image\gpu\glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L17965)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexPageCommitmentMemNV(target := input_target; layer := input_layer; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; width := input_width; height := input_height; depth := input_depth; memory := input_memory; offset := input_offset; commit := input_commit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10688)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e9a56e84e3d284d).

- [`image\gpu\glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L39585)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureAttachMemoryNV(texture := input_texture; memory := input_memory; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10675)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a08cae8686404cd).

- [`image\gpu\glTextureBuffer`](../../docs/core_catalog/bindings/image.lm2#L30911)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureBuffer(texture := input_texture; internalformat := input_internalformat; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3062)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a352a1e41192642).

- [`image\gpu\glTextureBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L29334)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureBufferEXT(texture := input_texture; target := input_target; internalformat := input_internalformat; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7489)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb605ad52aaeabd2).

- [`image\gpu\glTextureBufferRange`](../../docs/core_catalog/bindings/image.lm2#L31170)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureBufferRange(texture := input_texture; internalformat := input_internalformat; buffer := input_buffer; offset := input_offset; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3063)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1456d801956b84ac).

- [`image\gpu\glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L29401)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureBufferRangeEXT(texture := input_texture; target := input_target; internalformat := input_internalformat; buffer := input_buffer; offset := input_offset; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7595)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_489bab85539d7e00).

- [`image\gpu\glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L34737)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexturePageCommitmentEXT(texture := input_texture; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; width := input_width; height := input_height; depth := input_depth; commit := input_commit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7608)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19ed3d408d666f76).

- [`image\gpu\glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L34549)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexturePageCommitmentMemNV(texture := input_texture; layer := input_layer; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; width := input_width; height := input_height; depth := input_depth; memory := input_memory; offset := input_offset; commit := input_commit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10690)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_722b73f83dc1b240).

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ref`, `target` | Equal-sized input images: GL_R8 or an EGLImage with a luminance plane. Dimensions are multiples of the motion-search block size. |
| `output` | GL_RGBA16F output texture with one texel per search block. R/G receives X/Y displacement in pixels. |
| `mask` | GL_R8UI texture matching output dimensions. Zero skips the corresponding block; a nonzero texel enables it. |

- [`image\gpu\glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/image.lm2#L7356)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexEstimateMotionQCOM(ref := input_ref; target := input_target; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3910)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49592a9b0a733a34).

- [`image\gpu\glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/image.lm2#L7343)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTexEstimateMotionRegionsQCOM(ref := input_ref; target := input_target; output := input_output; mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3911)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6974420eb79a3525).

<a id="family-textures-coordinates-extra"></a>
### Texture coordinates and matrix

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `u`, `v` | Two texture coordinates of the current vertex. The texture-matrix selection method takes no arguments. |

- [`image\gpu\sgl_t2f`](../../docs/core_catalog/bindings/image.lm2#L52565)

  these functions only set the internal 'current texcoord / color / point size' (valid inside or outside begin/end)

  **Call shape:**

  ```lm2
  image\gpu\sokol\sgl_t2f(u := input_u; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sokol_gl.h:897](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L897) · [sokol_gl.h:898](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L898)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_73998d482e47d47d).

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
