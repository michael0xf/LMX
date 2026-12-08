# graphics:sokol — method reference

Pinned source version: `09558a100857`. License: zlib.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_d8a3397a06caea26"></a>
## `lmx_sokol_compiled_backend`

### Arguments

No arguments.

**LMX result type:** `sg_backend`.

```c
sg_backend lmx_sokol_compiled_backend ( void )
```

The compiled API, queryable before the host creates a context/device. Upstream sg_query_backend() instead describes initialized sg_setup state.

**Native result:** `sg_backend`.

**Call shape [`lmx_sokol_compiled_backend`](../image.lm2#L59194):**

```lm2
image\gpu\sokol\lmx_sokol_compiled_backend()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [sokol_renderer.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Fsrc%2Fsokol_renderer.c&lang=en#line-9)

Source: [lmx_sokol_backend.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/graphics/include/lmx_sokol_backend.h#L7) · [lmx_sokol_backend.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/graphics/include/lmx_sokol_backend.h#L9)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ea5fcb05c0ab645d"></a>
## `sapp_acquire_swapchain`

### Arguments

No arguments.

**LMX result type:** `sapp_swapchain`.

```c
SOKOL_APP_API_DECL sapp_swapchain sapp_acquire_swapchain ( void )
```

acquire swapchain info for the next swapchain render pass, call exactly once per frame

**Native result:** `sapp_swapchain`.

**Call shape [`sapp_acquire_swapchain`](../image.lm2#L59119):**

```lm2
image\gpu\sokol\sapp_acquire_swapchain()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15066)

Source: [sokol_app.h:2200](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2200) · [sokol_app.h:2201](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2201)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_acquire_swapchain](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2201)


<a id="method-capi_0dc38fbfb164aaeb"></a>
## `sapp_android_get_native_activity`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_android_get_native_activity ( void )
```

Android: get native activity handle

**Native result:** `const void *`.

**Call shape [`sapp_android_get_native_activity`](../image.lm2#L58768):**

```lm2
image\gpu\sokol\sapp_android_get_native_activity()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15221)

Source: [sokol_app.h:2316](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2316) · [sokol_app.h:2317](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2317)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_android_get_native_activity](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2317)


<a id="method-capi_1caa34253c77e7de"></a>
## `sapp_android_get_native_window`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_android_get_native_window ( void )
```

Android: get native window handle

**Native result:** `const void *`.

**Call shape [`sapp_android_get_native_window`](../image.lm2#L58774):**

```lm2
image\gpu\sokol\sapp_android_get_native_window()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15231)

Source: [sokol_app.h:2318](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2318) · [sokol_app.h:2319](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2319)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_android_get_native_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2319)


<a id="method-capi_4280226fe6e1f2d1"></a>
## `sapp_bind_mouse_cursor_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Mouse cursor slot selected by its sapp_mouse_cursor value. † |
| `desc` | `@const_sapp_image_desc` | Image dimensions, pixel data and hotspot information for the custom cursor. † |

**LMX result type:** `sapp_mouse_cursor`.

```c
SOKOL_APP_API_DECL sapp_mouse_cursor sapp_bind_mouse_cursor_image ( sapp_mouse_cursor cursor , const sapp_image_desc * desc )
```

associate a custom mouse cursor image to a sapp_mouse_cursor enum entry

**Native result:** `sapp_mouse_cursor`.

**Call shape [`sapp_bind_mouse_cursor_image`](../image.lm2#L58269):**

```lm2
image\gpu\sokol\sapp_bind_mouse_cursor_image(input_cursor input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14823)

Source: [sokol_app.h:2243](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2243) · [sokol_app.h:2244](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2244) · [sokol_app.h:2244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2244)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_bind_mouse_cursor_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2244)


<a id="method-capi_20d3718a1efdda46"></a>
## `sapp_cancel_quit`

### Arguments

No arguments.

```c
SOKOL_APP_API_DECL void sapp_cancel_quit ( void )
```

cancel a pending quit (when SAPP_EVENTTYPE_QUIT_REQUESTED has been received)

**Native result:** `void`.

**Call shape [`sapp_cancel_quit`](../image.lm2#L59356):**

```lm2
image\gpu\sokol\sapp_cancel_quit()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14882)

Source: [sokol_app.h:2253](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2253) · [sokol_app.h:2254](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2254)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_cancel_quit](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2254)


<a id="method-capi_c82c74ae38032841"></a>
## `sapp_color_format`

### Arguments

No arguments.

**LMX result type:** `sapp_pixel_format`.

```c
SOKOL_APP_API_DECL sapp_pixel_format sapp_color_format ( void )
```

get default framebuffer color pixel format

**Native result:** `sapp_pixel_format`.

**Call shape [`sapp_color_format`](../image.lm2#L59104):**

```lm2
image\gpu\sokol\sapp_color_format()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14632)

Source: [sokol_app.h:2213](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2213) · [sokol_app.h:2214](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2214)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_color_format](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2214)


<a id="method-capi_80674dcc4a1400e8"></a>
## `sapp_consume_event`

### Arguments

No arguments.

```c
SOKOL_APP_API_DECL void sapp_consume_event ( void )
```

call from inside event callback to consume the current event (don't forward to platform)

**Native result:** `void`.

**Call shape [`sapp_consume_event`](../image.lm2#L59362):**

```lm2
image\gpu\sokol\sapp_consume_event()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14890)

Source: [sokol_app.h:2257](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2257) · [sokol_app.h:2258](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2258)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_consume_event](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2258)


<a id="method-capi_56db0f47188acfa0"></a>
## `sapp_d3d11_get_swap_chain`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_d3d11_get_swap_chain ( void )
```

D3D11: get pointer to IDXGISwapChain object

**Native result:** `const void *`.

**Call shape [`sapp_d3d11_get_swap_chain`](../image.lm2#L58780):**

```lm2
image\gpu\sokol\sapp_d3d11_get_swap_chain()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15161)

Source: [sokol_app.h:2298](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2298) · [sokol_app.h:2299](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2299)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_d3d11_get_swap_chain](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2299)


<a id="method-capi_fa045acd9bd93e4f"></a>
## `sapp_depth_format`

### Arguments

No arguments.

**LMX result type:** `sapp_pixel_format`.

```c
SOKOL_APP_API_DECL sapp_pixel_format sapp_depth_format ( void )
```

get default framebuffer depth pixel format

**Native result:** `sapp_pixel_format`.

**Call shape [`sapp_depth_format`](../image.lm2#L59110):**

```lm2
image\gpu\sokol\sapp_depth_format()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14701)

Source: [sokol_app.h:2215](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2215) · [sokol_app.h:2216](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2216)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_depth_format](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2216)


<a id="method-capi_9080c6cabed50b03"></a>
## `sapp_dpi_scale`

### Arguments

No arguments.

**LMX result type:** `float`.

```c
SOKOL_APP_API_DECL float sapp_dpi_scale ( void )
```

returns the dpi scaling factor (window pixels to framebuffer pixels)

**Native result:** `float`.

**Call shape [`sapp_dpi_scale`](../image.lm2#L58912):**

```lm2
image\gpu\sokol\sapp_dpi_scale()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14713)

Source: [sokol_app.h:2221](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2221) · [sokol_app.h:2222](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2222)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_dpi_scale](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2222)


<a id="method-capi_88a795716111079c"></a>
## `sapp_egl_get_context`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_egl_get_context ( void )
```

EGL: get EGLContext object

**Native result:** `const void *`.

**Call shape [`sapp_egl_get_context`](../image.lm2#L58786):**

```lm2
image\gpu\sokol\sapp_egl_get_context()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14728)

Source: [sokol_app.h:2283](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2283) · [sokol_app.h:2284](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2284)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_egl_get_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2284)


<a id="method-capi_2e1b6fe12d0bd646"></a>
## `sapp_egl_get_display`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_egl_get_display ( void )
```

EGL: get EGLDisplay object

**Native result:** `const void *`.

**Call shape [`sapp_egl_get_display`](../image.lm2#L58792):**

```lm2
image\gpu\sokol\sapp_egl_get_display()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14717)

Source: [sokol_app.h:2281](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2281) · [sokol_app.h:2282](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2282)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_egl_get_display](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2282)


<a id="method-capi_8f6d09523ef35872"></a>
## `sapp_frame_count`

### Arguments

No arguments.

**LMX result type:** `uint64_t`.

```c
SOKOL_APP_API_DECL uint64_t sapp_frame_count ( void )
```

get the current frame counter (for comparison with sapp_event.frame_count)

**Native result:** `uint64_t`.

**Call shape [`sapp_frame_count`](../image.lm2#L59343):**

```lm2
image\gpu\sokol\sapp_frame_count()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14591)

Source: [sokol_app.h:2259](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2259) · [sokol_app.h:2260](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2260)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_frame_count](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2260)


<a id="method-capi_a6411ebad487be8d"></a>
## `sapp_frame_duration`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
SOKOL_APP_API_DECL double sapp_frame_duration ( void )
```

get an averaged/smoothed frame duration in seconds

**Native result:** `double`.

**Call shape [`sapp_frame_duration`](../image.lm2#L58897):**

```lm2
image\gpu\sokol\sapp_frame_duration()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14595)

Source: [sokol_app.h:2261](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2261) · [sokol_app.h:2262](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2262)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_frame_duration](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2262)


<a id="method-capi_27d99a95fa7349c7"></a>
## `sapp_frame_duration_unfiltered`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
SOKOL_APP_API_DECL double sapp_frame_duration_unfiltered ( void )
```

get 'raw' unfiltered frame duration in seconds

**Native result:** `double`.

**Call shape [`sapp_frame_duration_unfiltered`](../image.lm2#L58903):**

```lm2
image\gpu\sokol\sapp_frame_duration_unfiltered()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14612)

Source: [sokol_app.h:2263](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2263) · [sokol_app.h:2264](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2264)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_frame_duration_unfiltered](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2264)


<a id="method-capi_f719405f94d55f13"></a>
## `sapp_get_clipboard_string`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
SOKOL_APP_API_DECL const char * sapp_get_clipboard_string ( void )
```

read string from clipboard (usually during SAPP_EVENTTYPE_CLIPBOARD_PASTED)

**Native result:** `const char *`.

**Call shape [`sapp_get_clipboard_string`](../image.lm2#L58759):**

```lm2
image\gpu\sokol\sapp_get_clipboard_string()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14914)

Source: [sokol_app.h:2267](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2267) · [sokol_app.h:2268](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2268)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_get_clipboard_string](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2268)


<a id="method-capi_f67e8a425105e334"></a>
## `sapp_get_dropped_file_path`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `index` | `int` | Index of a file in the most recent file-drop event. † |

**LMX result type:** `const_char_ptr`.

```c
SOKOL_APP_API_DECL const char * sapp_get_dropped_file_path ( int index )
```

gets the dropped file paths

**Native result:** `const char *`.

**Call shape [`sapp_get_dropped_file_path`](../image.lm2#L57690):**

```lm2
image\gpu\sokol\sapp_get_dropped_file_path(input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14979)

Source: [sokol_app.h:2275](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2275) · [sokol_app.h:2276](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2276) · [sokol_app.h:2276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2276)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_get_dropped_file_path](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2276)


<a id="method-capi_7fd7ba67608b0f7f"></a>
## `sapp_get_environment`

### Arguments

No arguments.

**LMX result type:** `sapp_environment`.

```c
SOKOL_APP_API_DECL sapp_environment sapp_get_environment ( void )
```

get runtime environment information

**Native result:** `sapp_environment`.

**Call shape [`sapp_get_environment`](../image.lm2#L59086):**

```lm2
image\gpu\sokol\sapp_get_environment()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15040)

Source: [sokol_app.h:2198](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2198) · [sokol_app.h:2199](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2199)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_get_environment](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2199)


<a id="method-capi_37d26a94174446af"></a>
## `sapp_get_mouse_cursor`

### Arguments

No arguments.

**LMX result type:** `sapp_mouse_cursor`.

```c
SOKOL_APP_API_DECL sapp_mouse_cursor sapp_get_mouse_cursor ( void )
```

get current mouse cursor type

**Native result:** `sapp_mouse_cursor`.

**Call shape [`sapp_get_mouse_cursor`](../image.lm2#L59095):**

```lm2
image\gpu\sokol\sapp_get_mouse_cursor()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14819)

Source: [sokol_app.h:2241](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2241) · [sokol_app.h:2242](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2242)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_get_mouse_cursor](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2242)


<a id="method-capi_4a53f0adacf3d09f"></a>
## `sapp_get_num_dropped_files`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_get_num_dropped_files ( void )
```

gets the total number of dropped files (after an SAPP_EVENTTYPE_FILES_DROPPED event)

**Native result:** `int`.

**Call shape [`sapp_get_num_dropped_files`](../image.lm2#L58933):**

```lm2
image\gpu\sokol\sapp_get_num_dropped_files()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14972)

Source: [sokol_app.h:2273](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2273) · [sokol_app.h:2274](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2274)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_get_num_dropped_files](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2274)


<a id="method-capi_c4b7cf648a223473"></a>
## `sapp_gl_get_major_version`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_gl_get_major_version ( void )
```

GL: get major version

**Native result:** `int`.

**Call shape [`sapp_gl_get_major_version`](../image.lm2#L58939):**

```lm2
image\gpu\sokol\sapp_gl_get_major_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15179)

Source: [sokol_app.h:2304](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2304) · [sokol_app.h:2305](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2305)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_gl_get_major_version](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2305)


<a id="method-capi_5f5665eced2a0e2a"></a>
## `sapp_gl_get_minor_version`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_gl_get_minor_version ( void )
```

GL: get minor version

**Native result:** `int`.

**Call shape [`sapp_gl_get_minor_version`](../image.lm2#L58945):**

```lm2
image\gpu\sokol\sapp_gl_get_minor_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15188)

Source: [sokol_app.h:2306](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2306) · [sokol_app.h:2307](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2307)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_gl_get_minor_version](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2307)


<a id="method-capi_e07b2847eda459da"></a>
## `sapp_gl_is_gles`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_gl_is_gles ( void )
```

GL: return true if the context is GLES

**Native result:** `bool`.

**Call shape [`sapp_gl_is_gles`](../image.lm2#L59001):**

```lm2
image\gpu\sokol\sapp_gl_is_gles()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15197)

Source: [sokol_app.h:2308](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2308) · [sokol_app.h:2309](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2309)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_gl_is_gles](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2309)


<a id="method-capi_49df59d9cce996ad"></a>
## `sapp_height`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_height ( void )
```

returns the current framebuffer height in pixels

**Native result:** `int`.

**Call shape [`sapp_height`](../image.lm2#L58951):**

```lm2
image\gpu\sokol\sapp_height()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14624)

Source: [sokol_app.h:2209](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2209) · [sokol_app.h:2210](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2210)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_height](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2210)


<a id="method-capi_92c9b5f64733519e"></a>
## `sapp_heightf`

### Arguments

No arguments.

**LMX result type:** `float`.

```c
SOKOL_APP_API_DECL float sapp_heightf ( void )
```

same as sapp_height(), but returns float

**Native result:** `float`.

**Call shape [`sapp_heightf`](../image.lm2#L58918):**

```lm2
image\gpu\sokol\sapp_heightf()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14628)

Source: [sokol_app.h:2211](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2211) · [sokol_app.h:2212](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2212)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_heightf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2212)


<a id="method-capi_61014fbc9ed4db07"></a>
## `sapp_high_dpi`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_high_dpi ( void )
```

returns true when high_dpi was requested and actually running in a high-dpi scenario

**Native result:** `bool`.

**Call shape [`sapp_high_dpi`](../image.lm2#L59007):**

```lm2
image\gpu\sokol\sapp_high_dpi()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14709)

Source: [sokol_app.h:2219](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2219) · [sokol_app.h:2220](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2220)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_high_dpi](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2220)


<a id="method-capi_115d6c5f6c6f923e"></a>
## `sapp_html5_ask_leave_site`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ask` | `native_bool` | Whether the browser should ask before leaving the page. † |

```c
SOKOL_APP_API_DECL void sapp_html5_ask_leave_site ( bool ask )
```

HTML5: enable or disable the hardwired "Leave Site?" dialog box

**Native result:** `void`.

**Call shape [`sapp_html5_ask_leave_site`](../image.lm2#L58725):**

```lm2
image\gpu\sokol\sapp_html5_ask_leave_site(input_ask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:15239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15239)

Source: [sokol_app.h:2286](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2286) · [sokol_app.h:2287](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2287) · [sokol_app.h:2287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2287)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_html5_ask_leave_site](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2287)


<a id="method-capi_f9c702824701754a"></a>
## `sapp_html5_fetch_dropped_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `request` | `@const_sapp_html5_fetch_request` | Dropped-file fetch request specifying the file, destination buffer and completion callback. † |

```c
SOKOL_APP_API_DECL void sapp_html5_fetch_dropped_file ( const sapp_html5_fetch_request * request )
```

HTML5: asynchronously load the content of a dropped file

**Native result:** `void`.

**Call shape [`sapp_html5_fetch_dropped_file`](../image.lm2#L59614):**

```lm2
image\gpu\sokol\sapp_html5_fetch_dropped_file(input_request)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:15004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15004)

Source: [sokol_app.h:2290](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2290) · [sokol_app.h:2291](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2291) · [sokol_app.h:2291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2291)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_html5_fetch_dropped_file](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2291)


<a id="method-capi_083771a9cc950cc0"></a>
## `sapp_html5_get_dropped_file_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `index` | `int` | Index of a file in the most recent file-drop event. † |

**LMX result type:** `uint32_t`.

```c
SOKOL_APP_API_DECL uint32_t sapp_html5_get_dropped_file_size ( int index )
```

HTML5: get byte size of a dropped file

**Native result:** `uint32_t`.

**Call shape [`sapp_html5_get_dropped_file_size`](../image.lm2#L57712):**

```lm2
image\gpu\sokol\sapp_html5_get_dropped_file_size(input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14991)

Source: [sokol_app.h:2288](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2288) · [sokol_app.h:2289](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2289) · [sokol_app.h:2289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2289)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_html5_get_dropped_file_size](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2289)


<a id="method-capi_c6812a963cca1085"></a>
## `sapp_ios_get_window`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_ios_get_window ( void )
```

iOS: get bridged pointer to iOS UIWindow

**Native result:** `const void *`.

**Call shape [`sapp_ios_get_window`](../image.lm2#L58798):**

```lm2
image\gpu\sokol\sapp_ios_get_window()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15151)

Source: [sokol_app.h:2295](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2295) · [sokol_app.h:2296](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2296)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_ios_get_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2296)


<a id="method-capi_a8952dcd462fe061"></a>
## `sapp_is_fullscreen`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_is_fullscreen ( void )
```

query fullscreen mode

**Native result:** `bool`.

**Call shape [`sapp_is_fullscreen`](../image.lm2#L59013):**

```lm2
image\gpu\sokol\sapp_is_fullscreen()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14753)

Source: [sokol_app.h:2227](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2227) · [sokol_app.h:2228](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2228)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_is_fullscreen](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2228)


<a id="method-capi_8258145ffae37235"></a>
## `sapp_isvalid`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_isvalid ( void )
```

returns true after sokol-app has been initialized

**Native result:** `bool`.

**Call shape [`sapp_isvalid`](../image.lm2#L59019):**

```lm2
image\gpu\sokol\sapp_isvalid()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14579)

Source: [sokol_app.h:2203](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2203) · [sokol_app.h:2204](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2204)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_isvalid](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2204)


<a id="method-capi_09b7d6954ccbf63e"></a>
## `sapp_keyboard_shown`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_keyboard_shown ( void )
```

return true if the mobile device onscreen keyboard is currently shown

**Native result:** `bool`.

**Call shape [`sapp_keyboard_shown`](../image.lm2#L59025):**

```lm2
image\gpu\sokol\sapp_keyboard_shown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14749)

Source: [sokol_app.h:2225](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2225) · [sokol_app.h:2226](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2226)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_keyboard_shown](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2226)


<a id="method-capi_ba882ce11468e55a"></a>
## `sapp_lock_mouse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lock` | `native_bool` | Whether to capture and lock the mouse cursor. † |

```c
SOKOL_APP_API_DECL void sapp_lock_mouse ( bool lock )
```

enable/disable mouse-pointer-lock mode

**Native result:** `void`.

**Call shape [`sapp_lock_mouse`](../image.lm2#L58734):**

```lm2
image\gpu\sokol\sapp_lock_mouse(input_lock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14794)

Source: [sokol_app.h:2235](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2235) · [sokol_app.h:2236](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2236) · [sokol_app.h:2236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2236)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_lock_mouse](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2236)


<a id="method-capi_cb8db6d5b7fc4ce9"></a>
## `sapp_macos_get_window`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_macos_get_window ( void )
```

macOS: get bridged pointer to macOS NSWindow

**Native result:** `const void *`.

**Call shape [`sapp_macos_get_window`](../image.lm2#L58804):**

```lm2
image\gpu\sokol\sapp_macos_get_window()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15141)

Source: [sokol_app.h:2293](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2293) · [sokol_app.h:2294](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2294)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_macos_get_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2294)


<a id="method-capi_855b2eeaa5fe6064"></a>
## `sapp_mouse_locked`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_mouse_locked ( void )
```

return true if in mouse-pointer-lock mode (this may toggle a few frames later)

**Native result:** `bool`.

**Call shape [`sapp_mouse_locked`](../image.lm2#L59031):**

```lm2
image\gpu\sokol\sapp_mouse_locked()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14808)

Source: [sokol_app.h:2237](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2237) · [sokol_app.h:2238](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2238)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_mouse_locked](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2238)


<a id="method-capi_6c5c5270c1bb6cbc"></a>
## `sapp_mouse_shown`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_mouse_shown ( void )
```

show or hide the mouse cursor

**Native result:** `bool`.

**Call shape [`sapp_mouse_shown`](../image.lm2#L59037):**

```lm2
image\gpu\sokol\sapp_mouse_shown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14790)

Source: [sokol_app.h:2233](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2233) · [sokol_app.h:2234](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2234)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_mouse_shown](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2234)


<a id="method-capi_8357d0cbe844e672"></a>
## `sapp_query_desc`

### Arguments

No arguments.

**LMX result type:** `sapp_desc`.

```c
SOKOL_APP_API_DECL sapp_desc sapp_query_desc ( void )
```

return a copy of the sapp_desc structure

**Native result:** `sapp_desc`.

**Call shape [`sapp_query_desc`](../image.lm2#L59077):**

```lm2
image\gpu\sokol\sapp_query_desc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14587)

Source: [sokol_app.h:2249](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2249) · [sokol_app.h:2250](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2250)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_query_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2250)


<a id="method-capi_490a09576b9fb415"></a>
## `sapp_quit`

### Arguments

No arguments.

```c
SOKOL_APP_API_DECL void sapp_quit ( void )
```

initiate a "hard quit" (quit application without sending SAPP_EVENTTYPE_QUIT_REQUESTED)

**Native result:** `void`.

**Call shape [`sapp_quit`](../image.lm2#L59368):**

```lm2
image\gpu\sokol\sapp_quit()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14886)

Source: [sokol_app.h:2255](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2255) · [sokol_app.h:2256](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2256)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_quit](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2256)


<a id="method-capi_da473aa61e98e4e4"></a>
## `sapp_request_quit`

### Arguments

No arguments.

```c
SOKOL_APP_API_DECL void sapp_request_quit ( void )
```

initiate a "soft quit" (sends SAPP_EVENTTYPE_QUIT_REQUESTED)

**Native result:** `void`.

**Call shape [`sapp_request_quit`](../image.lm2#L59374):**

```lm2
image\gpu\sokol\sapp_request_quit()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14878)

Source: [sokol_app.h:2251](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2251) · [sokol_app.h:2252](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2252)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_request_quit](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2252)


<a id="method-capi_235e5a78a9c0715a"></a>
## `sapp_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sapp_desc` | Prepared Sokol application configuration supplied to this operation. † |

```c
SOKOL_APP_API_DECL void sapp_run ( const sapp_desc * desc )
```

special run-function for SOKOL_NO_ENTRY (in standard mode this is an empty stub)

**Native result:** `void`.

**Call shape [`sapp_run`](../image.lm2#L59604):**

```lm2
image\gpu\sokol\sapp_run(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [sokol_app.h:14548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14548) · [sokol_app.h:14574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14574)

Source: [sokol_app.h:2278](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2278) · [sokol_app.h:2279](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2279)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_run](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2279)


<a id="method-capi_0d9435c8130395e8"></a>
## `sapp_sample_count`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_sample_count ( void )
```

get default framebuffer sample count

**Native result:** `int`.

**Call shape [`sapp_sample_count`](../image.lm2#L58957):**

```lm2
image\gpu\sokol\sapp_sample_count()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14705)

Source: [sokol_app.h:2217](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2217) · [sokol_app.h:2218](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2218)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_sample_count](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2218)


<a id="method-capi_8876c61ce2715fb6"></a>
## `sapp_set_clipboard_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

```c
SOKOL_APP_API_DECL void sapp_set_clipboard_string ( const char * str )
```

write string into clipboard

**Native result:** `void`.

**Call shape [`sapp_set_clipboard_string`](../image.lm2#L56681):**

```lm2
image\gpu\sokol\sapp_set_clipboard_string(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14895)

Source: [sokol_app.h:2265](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2265) · [sokol_app.h:2266](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2266)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_set_clipboard_string](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2266)


<a id="method-capi_64fc134a29f79b1f"></a>
## `sapp_set_icon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `icon_desc` | `@const_sapp_icon_desc` | Application icon images and their pixel data. † |

```c
SOKOL_APP_API_DECL void sapp_set_icon ( const sapp_icon_desc * icon_desc )
```

set the window icon (only on Windows and Linux)

**Native result:** `void`.

**Call shape [`sapp_set_icon`](../image.lm2#L59624):**

```lm2
image\gpu\sokol\sapp_set_icon(input_icon_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14944)

Source: [sokol_app.h:2271](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2271) · [sokol_app.h:2272](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2272) · [sokol_app.h:2272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2272)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_set_icon](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2272)


<a id="method-capi_4f9a788a55e2a66d"></a>
## `sapp_set_mouse_cursor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Mouse cursor slot selected by its sapp_mouse_cursor value. † |

```c
SOKOL_APP_API_DECL void sapp_set_mouse_cursor ( sapp_mouse_cursor cursor )
```

set mouse cursor type

**Native result:** `void`.

**Call shape [`sapp_set_mouse_cursor`](../image.lm2#L60079):**

```lm2
image\gpu\sokol\sapp_set_mouse_cursor(input_cursor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14812)

Source: [sokol_app.h:2239](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2239) · [sokol_app.h:2240](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2240) · [sokol_app.h:2240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2240)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_set_mouse_cursor](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2240)


<a id="method-capi_a16182cb1264fa3c"></a>
## `sapp_set_window_title`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

```c
SOKOL_APP_API_DECL void sapp_set_window_title ( const char * str )
```

set the window title (only on desktop platforms)

**Native result:** `void`.

**Call shape [`sapp_set_window_title`](../image.lm2#L56687):**

```lm2
image\gpu\sokol\sapp_set_window_title(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14932)

Source: [sokol_app.h:2269](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2269) · [sokol_app.h:2270](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2270)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_set_window_title](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2270)


<a id="method-capi_466f09151d4ab72e"></a>
## `sapp_show_keyboard`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `show` | `native_bool` | Whether the on-screen keyboard should be visible. † |

```c
SOKOL_APP_API_DECL void sapp_show_keyboard ( bool show )
```

show or hide the mobile device onscreen keyboard

**Native result:** `void`.

**Call shape [`sapp_show_keyboard`](../image.lm2#L58743):**

```lm2
image\gpu\sokol\sapp_show_keyboard(input_show)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14739)

Source: [sokol_app.h:2223](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2223) · [sokol_app.h:2224](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2224) · [sokol_app.h:2224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2224)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_show_keyboard](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2224)


<a id="method-capi_84398679bc19841f"></a>
## `sapp_show_mouse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `show` | `native_bool` | Whether the mouse cursor should be visible. † |

```c
SOKOL_APP_API_DECL void sapp_show_mouse ( bool show )
```

show or hide the mouse cursor

**Native result:** `void`.

**Call shape [`sapp_show_mouse`](../image.lm2#L58749):**

```lm2
image\gpu\sokol\sapp_show_mouse(input_show)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14784)

Source: [sokol_app.h:2231](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2231) · [sokol_app.h:2232](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2232) · [sokol_app.h:2232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2232)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_show_mouse](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2232)


<a id="method-capi_5cad4510bc023e6b"></a>
## `sapp_toggle_fullscreen`

### Arguments

No arguments.

```c
SOKOL_APP_API_DECL void sapp_toggle_fullscreen ( void )
```

toggle fullscreen mode

**Native result:** `void`.

**Call shape [`sapp_toggle_fullscreen`](../image.lm2#L59380):**

```lm2
image\gpu\sokol\sapp_toggle_fullscreen()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14757)

Source: [sokol_app.h:2229](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2229) · [sokol_app.h:2230](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2230)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_toggle_fullscreen](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2230)


<a id="method-capi_f22c39375ce23287"></a>
## `sapp_unbind_mouse_cursor_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Mouse cursor slot selected by its sapp_mouse_cursor value. † |

```c
SOKOL_APP_API_DECL void sapp_unbind_mouse_cursor_image ( sapp_mouse_cursor cursor )
```

restore the sapp_mouse_cursor enum entry to it's default system appearance

**Native result:** `void`.

**Call shape [`sapp_unbind_mouse_cursor_image`](../image.lm2#L60085):**

```lm2
image\gpu\sokol\sapp_unbind_mouse_cursor_image(input_cursor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14856)

Source: [sokol_app.h:2245](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2245) · [sokol_app.h:2246](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2246) · [sokol_app.h:2246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2246)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_unbind_mouse_cursor_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2246)


<a id="method-capi_57f4d59185203e75"></a>
## `sapp_userdata`

### Arguments

No arguments.

**LMX result type:** `@`.

```c
SOKOL_APP_API_DECL void * sapp_userdata ( void )
```

return the userdata pointer optionally provided in sapp_desc

**Native result:** `void *`.

**Call shape [`sapp_userdata`](../image.lm2#L59068):**

```lm2
image\gpu\sokol\sapp_userdata()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14583)

Source: [sokol_app.h:2247](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2247) · [sokol_app.h:2248](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2248)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_userdata](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2248)


<a id="method-capi_02bac28d5695febe"></a>
## `sapp_width`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_width ( void )
```

returns the current framebuffer width in pixels

**Native result:** `int`.

**Call shape [`sapp_width`](../image.lm2#L58963):**

```lm2
image\gpu\sokol\sapp_width()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14616)

Source: [sokol_app.h:2205](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2205) · [sokol_app.h:2206](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2206)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_width](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2206)


<a id="method-capi_f96bdd372983d3d9"></a>
## `sapp_widthf`

### Arguments

No arguments.

**LMX result type:** `float`.

```c
SOKOL_APP_API_DECL float sapp_widthf ( void )
```

same as sapp_width(), but returns float

**Native result:** `float`.

**Call shape [`sapp_widthf`](../image.lm2#L58924):**

```lm2
image\gpu\sokol\sapp_widthf()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:14620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14620)

Source: [sokol_app.h:2207](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2207) · [sokol_app.h:2208](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2208)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_widthf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2208)


<a id="method-capi_25d842952495a37f"></a>
## `sapp_win32_get_hwnd`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_win32_get_hwnd ( void )
```

Win32: get the HWND window handle

**Native result:** `const void *`.

**Call shape [`sapp_win32_get_hwnd`](../image.lm2#L58810):**

```lm2
image\gpu\sokol\sapp_win32_get_hwnd()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15170)

Source: [sokol_app.h:2301](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2301) · [sokol_app.h:2302](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2302)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_win32_get_hwnd](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2302)


<a id="method-capi_d19225752bc91e1d"></a>
## `sapp_x11_get_display`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_x11_get_display ( void )
```

X11: get Display

**Native result:** `const void *`.

**Call shape [`sapp_x11_get_display`](../image.lm2#L58816):**

```lm2
image\gpu\sokol\sapp_x11_get_display()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15213)

Source: [sokol_app.h:2313](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2313) · [sokol_app.h:2314](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2314)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_x11_get_display](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2314)


<a id="method-capi_e2b0c3a3732168e4"></a>
## `sapp_x11_get_window`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_x11_get_window ( void )
```

X11: get Window

**Native result:** `const void *`.

**Call shape [`sapp_x11_get_window`](../image.lm2#L58822):**

```lm2
image\gpu\sokol\sapp_x11_get_window()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_app.h:15205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15205)

Source: [sokol_app.h:2311](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2311) · [sokol_app.h:2312](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2312)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_x11_get_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2312)


<a id="method-capi_fe8abf2eb106b130"></a>
## `sargs_boolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_char_ptr` | Command-line option name to look up. † |

**LMX result type:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_boolean ( const char * key )
```

return true if key's value is "true", "yes", "on" or an existing key has no value

**Native result:** `bool`.

**Call shape [`sargs_boolean`](../image.lm2#L56646):**

```lm2
image\gpu\sokol\sargs_boolean(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_args.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-842)

Source: [sokol_args.h:350](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L350) · [sokol_args.h:351](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L351) · [sokol_args.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L351)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_dee5fc551c304078"></a>
## `sargs_equals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_char_ptr` | Command-line option name to look up. † |
| `val` | `const_char_ptr` | Expected value used for the command-line option comparison. † |

**LMX result type:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_equals ( const char * key , const char * val )
```

return true if val arg matches the value associated with key

**Native result:** `bool`.

**Call shape [`sargs_equals`](../image.lm2#L56664):**

```lm2
image\gpu\sokol\sargs_equals(input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_args.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-837)

Source: [sokol_args.h:348](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L348) · [sokol_args.h:349](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L349) · [sokol_args.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L349)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_994190245292b1f9"></a>
## `sargs_exists`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_char_ptr` | Command-line option name to look up. † |

**LMX result type:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_exists ( const char * key )
```

test if an argument exists by key name

**Native result:** `bool`.

**Call shape [`sargs_exists`](../image.lm2#L56652):**

```lm2
image\gpu\sokol\sargs_exists(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_args.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-811)

Source: [sokol_args.h:342](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L342) · [sokol_args.h:343](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L343) · [sokol_args.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L343)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d63dee681f910296"></a>
## `sargs_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_char_ptr` | Command-line option name to look up. † |

**LMX result type:** `int`.

```c
SOKOL_ARGS_API_DECL int sargs_find ( const char * key )
```

get index of arg by key name, return -1 if not exists

**Native result:** `int`.

**Call shape [`sargs_find`](../image.lm2#L56636):**

```lm2
image\gpu\sokol\sargs_find(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_args.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-776)

Source: [sokol_args.h:352](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L352) · [sokol_args.h:353](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L353) · [sokol_args.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L353)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_222b6bf6e6ff7fc2"></a>
## `sargs_isvalid`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_isvalid ( void )
```

true between sargs_setup() and sargs_shutdown()

**Native result:** `bool`.

**Call shape [`sargs_isvalid`](../image.lm2#L59043):**

```lm2
image\gpu\sokol\sargs_isvalid()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_args.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-772)

Source: [sokol_args.h:340](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L340) · [sokol_args.h:341](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L341)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7230a82a34f47566"></a>
## `sargs_key_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `index` | `int` | Index of an entry in the parsed command-line arguments. † |

**LMX result type:** `const_char_ptr`.

```c
SOKOL_ARGS_API_DECL const char * sargs_key_at ( int index )
```

get key name of argument at index, or empty string

**Native result:** `const char *`.

**Call shape [`sargs_key_at`](../image.lm2#L57696):**

```lm2
image\gpu\sokol\sargs_key_at(input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_args.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-791)

Source: [sokol_args.h:356](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L356) · [sokol_args.h:357](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L357) · [sokol_args.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L357)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e48bd3f1f2923583"></a>
## `sargs_num_args`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_ARGS_API_DECL int sargs_num_args ( void )
```

get number of parsed arguments

**Native result:** `int`.

**Call shape [`sargs_num_args`](../image.lm2#L58969):**

```lm2
image\gpu\sokol\sargs_num_args()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_args.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-786)

Source: [sokol_args.h:354](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L354) · [sokol_args.h:355](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L355)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2571d1b93ea694fe"></a>
## `sargs_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sargs_desc` | Command-line parsing configuration containing arguments and parser storage limits. † |

```c
SOKOL_ARGS_API_DECL void sargs_setup ( const sargs_desc * desc )
```

setup sokol-args

**Native result:** `void`.

**Call shape [`sargs_setup`](../image.lm2#L59634):**

```lm2
image\gpu\sokol\sargs_setup(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_args.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-737)

Source: [sokol_args.h:336](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L336) · [sokol_args.h:337](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L337) · [sokol_args.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L337)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bbb9f8b48e5a2bb7"></a>
## `sargs_shutdown`

### Arguments

No arguments.

```c
SOKOL_ARGS_API_DECL void sargs_shutdown ( void )
```

shutdown sokol-args

**Native result:** `void`.

**Call shape [`sargs_shutdown`](../image.lm2#L59386):**

```lm2
image\gpu\sokol\sargs_shutdown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_args.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-759)

Source: [sokol_args.h:338](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L338) · [sokol_args.h:339](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L339)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b586ff9c91aedc3c"></a>
## `sargs_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_char_ptr` | Command-line option name to look up. † |

**LMX result type:** `const_char_ptr`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value ( const char * key )
```

get value by key name, return empty string if key doesn't exist or an existing key has no value

**Native result:** `const char *`.

**Call shape [`sargs_value`](../image.lm2#L56614):**

```lm2
image\gpu\sokol\sargs_value(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_args.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-816)

Source: [sokol_args.h:344](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L344) · [sokol_args.h:345](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L345) · [sokol_args.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L345)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bd98e08bf3880ac4"></a>
## `sargs_value_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `index` | `int` | Index of an entry in the parsed command-line arguments. † |

**LMX result type:** `const_char_ptr`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value_at ( int index )
```

get value string of argument at index, or empty string

**Native result:** `const char *`.

**Call shape [`sargs_value_at`](../image.lm2#L57702):**

```lm2
image\gpu\sokol\sargs_value_at(input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_args.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-801)

Source: [sokol_args.h:358](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L358) · [sokol_args.h:359](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L359) · [sokol_args.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L359)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f89beab4a60f10ac"></a>
## `sargs_value_def`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_char_ptr` | Command-line option name to look up. † |
| `def` | `const_char_ptr` | Default value returned when the option is absent. † |

**LMX result type:** `const_char_ptr`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value_def ( const char * key , const char * def )
```

get value by key name, return provided default if key doesn't exist or has no value

**Native result:** `const char *`.

**Call shape [`sargs_value_def`](../image.lm2#L56626):**

```lm2
image\gpu\sokol\sargs_value_def(input_key input_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_args.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-821)

Source: [sokol_args.h:346](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L346) · [sokol_args.h:347](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L347) · [sokol_args.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L347)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_00feed6ad57d195a"></a>
## `scb_apply_bindings`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `bindings` | `@const_sg_bindings` | Graphics bindings selecting the vertex/index buffers, images and samplers. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_bindings ( scb_cmdbuf cb , const sg_bindings * bindings )
```

record apply bindings command

**Native result:** `void`.

**Call shape [`scb_apply_bindings`](../image.lm2#L58408):**

```lm2
image\gpu\sokol\scb_apply_bindings(input_cb input_bindings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1373)

Source: [sokol_cmdbuf.h:427](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L427) · [sokol_cmdbuf.h:428](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L428)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ea490dac4c73e808"></a>
## `scb_apply_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_pipeline ( scb_cmdbuf cb , sg_pipeline pip )
```

record apply pipeline command

**Native result:** `void`.

**Call shape [`scb_apply_pipeline`](../image.lm2#L58442):**

```lm2
image\gpu\sokol\scb_apply_pipeline(input_cb input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1363)

Source: [sokol_cmdbuf.h:425](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L425) · [sokol_cmdbuf.h:426](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L426)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e42221d3c491d903"></a>
## `scb_apply_scissor_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `x` | `int` | Position component of the viewport, scissor or text cursor. † |
| `y` | `int` | Position component of the viewport, scissor or text cursor. † |
| `width` | `int` | Width of the rectangular rendering region. † |
| `height` | `int` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_scissor_rect ( scb_cmdbuf cb , int x , int y , int width , int height , bool origin_top_left )
```

record apply-scissor-rect command (integer variant)

**Native result:** `void`.

**Call shape [`scb_apply_scissor_rect`](../image.lm2#L58371):**

```lm2
image\gpu\sokol\scb_apply_scissor_rect(input_cb input_x input_y input_width input_height input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1342)

Source: [sokol_cmdbuf.h:421](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L421) · [sokol_cmdbuf.h:422](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L422)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9bf32404a33fb0b5"></a>
## `scb_apply_scissor_rectf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `x` | `float` | Position component of the viewport, scissor or text cursor. † |
| `y` | `float` | Position component of the viewport, scissor or text cursor. † |
| `width` | `float` | Width of the rectangular rendering region. † |
| `height` | `float` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_scissor_rectf ( scb_cmdbuf cb , float x , float y , float width , float height , bool origin_top_left )
```

record apply-scissor-rect command (float variant)

**Native result:** `void`.

**Call shape [`scb_apply_scissor_rectf`](../image.lm2#L58289):**

```lm2
image\gpu\sokol\scb_apply_scissor_rectf(input_cb input_x input_y input_width input_height input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1352)

Source: [sokol_cmdbuf.h:423](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L423) · [sokol_cmdbuf.h:424](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L424)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0b23ca2b2e7d7f79"></a>
## `scb_apply_uniforms`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `ub_slot` | `int` | Shader uniform-block slot receiving the supplied data. † |
| `data` | `@const_sg_range` | Memory-range descriptor pairing an address with its size. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_uniforms ( scb_cmdbuf cb , int ub_slot , const sg_range * data )
```

record apply uniforms command

**Native result:** `void`.

**Call shape [`scb_apply_uniforms`](../image.lm2#L58396):**

```lm2
image\gpu\sokol\scb_apply_uniforms(input_cb input_ub_slot input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1384)

Source: [sokol_cmdbuf.h:429](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L429) · [sokol_cmdbuf.h:430](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L430) · [sokol_cmdbuf.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L430)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5d0e3812176532b4"></a>
## `scb_apply_viewport`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `x` | `int` | Position component of the viewport, scissor or text cursor. † |
| `y` | `int` | Position component of the viewport, scissor or text cursor. † |
| `width` | `int` | Width of the rectangular rendering region. † |
| `height` | `int` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_viewport ( scb_cmdbuf cb , int x , int y , int width , int height , bool origin_top_left )
```

record apply-viewport command (integer variant)

**Native result:** `void`.

**Call shape [`scb_apply_viewport`](../image.lm2#L58382):**

```lm2
image\gpu\sokol\scb_apply_viewport(input_cb input_x input_y input_width input_height input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1321)

Source: [sokol_cmdbuf.h:417](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L417) · [sokol_cmdbuf.h:418](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L418)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_8f6b065fa88c7568"></a>
## `scb_apply_viewportf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `x` | `float` | Position component of the viewport, scissor or text cursor. † |
| `y` | `float` | Position component of the viewport, scissor or text cursor. † |
| `width` | `float` | Width of the rectangular rendering region. † |
| `height` | `float` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_viewportf ( scb_cmdbuf cb , float x , float y , float width , float height , bool origin_top_left )
```

record apply-viewport command (float variant)

**Native result:** `void`.

**Call shape [`scb_apply_viewportf`](../image.lm2#L58300):**

```lm2
image\gpu\sokol\scb_apply_viewportf(input_cb input_x input_y input_width input_height input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1331)

Source: [sokol_cmdbuf.h:419](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L419) · [sokol_cmdbuf.h:420](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L420)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_62571f3d562178bd"></a>
## `scb_destroy_cmdbuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |

```c
SOKOL_CMDBUF_API_DECL void scb_destroy_cmdbuf ( scb_cmdbuf cb )
```

destroy cmdbuf object

**Native result:** `void`.

**Call shape [`scb_destroy_cmdbuf`](../image.lm2#L60145):**

```lm2
image\gpu\sokol\scb_destroy_cmdbuf(input_cb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1284)

Source: [sokol_cmdbuf.h:410](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L410) · [sokol_cmdbuf.h:411](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L411)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5829eee1bfbab247"></a>
## `scb_dispatch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `num_groups_x` | `int` | Number of compute workgroups along the x axis. † |
| `num_groups_y` | `int` | Number of compute workgroups along the y axis. † |
| `num_groups_z` | `int` | Number of compute workgroups along the z axis. † |

```c
SOKOL_CMDBUF_API_DECL void scb_dispatch ( scb_cmdbuf cb , int num_groups_x , int num_groups_y , int num_groups_z )
```

record dispatch command

**Native result:** `void`.

**Call shape [`scb_dispatch`](../image.lm2#L58331):**

```lm2
image\gpu\sokol\scb_dispatch(input_cb input_num_groups_x input_num_groups_y input_num_groups_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1425)

Source: [sokol_cmdbuf.h:437](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L437) · [sokol_cmdbuf.h:438](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L438) · [sokol_cmdbuf.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L438)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_861e61afa6a4304e"></a>
## `scb_dispatch_indirect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |
| `offset` | `int` | Byte offset of the command parameters in the indirect buffer. † |

```c
SOKOL_CMDBUF_API_DECL void scb_dispatch_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )
```

record dispatch-indirect command

**Native result:** `void`.

**Call shape [`scb_dispatch_indirect`](../image.lm2#L58422):**

```lm2
image\gpu\sokol\scb_dispatch_indirect(input_cb input_buf input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1435)

Source: [sokol_cmdbuf.h:439](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L439) · [sokol_cmdbuf.h:440](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L440) · [sokol_cmdbuf.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L440)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f90d8b9bff619402"></a>
## `scb_draw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `base_element` | `int` | Index of the first vertex or index-buffer element to draw. † |
| `num_elements` | `int` | Number of vertices or index-buffer elements to draw. † |
| `num_instances` | `int` | Number of instances to draw. † |

```c
SOKOL_CMDBUF_API_DECL void scb_draw ( scb_cmdbuf cb , int base_element , int num_elements , int num_instances )
```

record draw command

**Native result:** `void`.

**Call shape [`scb_draw`](../image.lm2#L58316):**

```lm2
image\gpu\sokol\scb_draw(input_cb input_base_element input_num_elements input_num_instances)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1395)

Source: [sokol_cmdbuf.h:431](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L431) · [sokol_cmdbuf.h:432](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L432)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a199630b026537eb"></a>
## `scb_draw_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `base_element` | `int` | Index of the first vertex or index-buffer element to draw. † |
| `num_elements` | `int` | Number of vertices or index-buffer elements to draw. † |
| `num_instances` | `int` | Number of instances to draw. † |
| `base_vertex` | `int` | Base-vertex offset applied to the indexed draw. † |
| `base_instance` | `int` | Starting instance index used by the draw. † |

```c
SOKOL_CMDBUF_API_DECL void scb_draw_ex ( scb_cmdbuf cb , int base_element , int num_elements , int num_instances , int base_vertex , int base_instance )
```

record draw-ex command

**Native result:** `void`.

**Call shape [`scb_draw_ex`](../image.lm2#L58351):**

```lm2
image\gpu\sokol\scb_draw_ex(input_cb input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1405)

Source: [sokol_cmdbuf.h:433](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L433) · [sokol_cmdbuf.h:434](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L434) · [sokol_cmdbuf.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L434)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f369882713cd681c"></a>
## `scb_draw_indirect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |
| `offset` | `int` | Byte offset of the command parameters in the indirect buffer. † |

```c
SOKOL_CMDBUF_API_DECL void scb_draw_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )
```

record draw-indirect command

**Native result:** `void`.

**Call shape [`scb_draw_indirect`](../image.lm2#L58430):**

```lm2
image\gpu\sokol\scb_draw_indirect(input_cb input_buf input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1415)

Source: [sokol_cmdbuf.h:435](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L435) · [sokol_cmdbuf.h:436](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L436) · [sokol_cmdbuf.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L436)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6dbac76ff62de967"></a>
## `scb_make_cmdbuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_scb_cmdbuf_desc` | Command-buffer descriptor controlling storage and recorded commands. † |

**LMX result type:** `scb_cmdbuf`.

```c
SOKOL_CMDBUF_API_DECL scb_cmdbuf scb_make_cmdbuf ( const scb_cmdbuf_desc * desc )
```

create a cmdbuf object

**Native result:** `scb_cmdbuf`.

**Call shape [`scb_make_cmdbuf`](../image.lm2#L59645):**

```lm2
image\gpu\sokol\scb_make_cmdbuf(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1270)

Source: [sokol_cmdbuf.h:408](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L408) · [sokol_cmdbuf.h:409](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L409) · [sokol_cmdbuf.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L409)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_838140879eaa6e1a"></a>
## `scb_query_cmdbuf_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |

**LMX result type:** `scb_cmdbuf_info`.

```c
SOKOL_CMDBUF_API_DECL scb_cmdbuf_info scb_query_cmdbuf_info ( scb_cmdbuf cb )
```

query current command buffer properties

**Native result:** `scb_cmdbuf_info`.

**Call shape [`scb_query_cmdbuf_info`](../image.lm2#L60126):**

```lm2
image\gpu\sokol\scb_query_cmdbuf_info(input_cb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1305)

Source: [sokol_cmdbuf.h:444](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L444) · [sokol_cmdbuf.h:445](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L445)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7ecd18d74d578286"></a>
## `scb_query_cmdbuf_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |

**LMX result type:** `scb_resource_state`.

```c
SOKOL_CMDBUF_API_DECL scb_resource_state scb_query_cmdbuf_state ( scb_cmdbuf cb )
```

query command buffer resource state (valid, failed, invalid)

**Native result:** `scb_resource_state`.

**Call shape [`scb_query_cmdbuf_state`](../image.lm2#L60136):**

```lm2
image\gpu\sokol\scb_query_cmdbuf_state(input_cb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1299)

Source: [sokol_cmdbuf.h:442](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L442) · [sokol_cmdbuf.h:443](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L443)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f70805c15cb5d53d"></a>
## `scb_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |

```c
SOKOL_CMDBUF_API_DECL void scb_reset ( scb_cmdbuf cb )
```

reset a recorded command buffer, discarding its content

**Native result:** `void`.

**Call shape [`scb_reset`](../image.lm2#L60151):**

```lm2
image\gpu\sokol\scb_reset(input_cb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1512)

Source: [sokol_cmdbuf.h:414](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L414) · [sokol_cmdbuf.h:415](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L415)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f2d045ae349cc935"></a>
## `scb_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_scb_desc` | Command-buffer subsystem setup and allocation/logging configuration. † |

```c
SOKOL_CMDBUF_API_DECL void scb_setup ( const scb_desc * desc )
```

setup sokol-cmdbuf

**Native result:** `void`.

**Call shape [`scb_setup`](../image.lm2#L59655):**

```lm2
image\gpu\sokol\scb_setup(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1254)

Source: [sokol_cmdbuf.h:403](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L403) · [sokol_cmdbuf.h:404](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L404) · [sokol_cmdbuf.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L404)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2688487161835955"></a>
## `scb_shutdown`

### Arguments

No arguments.

```c
SOKOL_CMDBUF_API_DECL void scb_shutdown ( void )
```

shutdown sokol-cmdbuf

**Native result:** `void`.

**Call shape [`scb_shutdown`](../image.lm2#L59392):**

```lm2
image\gpu\sokol\scb_shutdown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_cmdbuf.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1263)

Source: [sokol_cmdbuf.h:405](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L405) · [sokol_cmdbuf.h:406](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L406)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9473501d55c3ffb2"></a>
## `scb_submit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |

```c
SOKOL_CMDBUF_API_DECL void scb_submit ( scb_cmdbuf cb )
```

submit command buffer to sokol-gfx and rewind the command buffer (call inside a sokol-gfx pass)

**Native result:** `void`.

**Call shape [`scb_submit`](../image.lm2#L60157):**

```lm2
image\gpu\sokol\scb_submit(input_cb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_cmdbuf.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1445)

Source: [sokol_cmdbuf.h:412](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L412) · [sokol_cmdbuf.h:413](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L413)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1b243b73f44475aa"></a>
## `sdtx_canvas`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `w` | `float` | Width of the rectangular rendering region. † |
| `h` | `float` | Height of the rectangular rendering region. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_canvas ( float w , float h )
```

set a new virtual canvas size in screen pixels

**Native result:** `void`.

**Call shape [`sdtx_canvas`](../image.lm2#L57387):**

```lm2
image\gpu\sokol\sdtx_canvas(input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4522)

Source: [sokol_debugtext.h:727](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L727) · [sokol_debugtext.h:728](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L728)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5ad1044ab21486a2"></a>
## `sdtx_color1i`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba` | `uint32_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color1i ( uint32_t rgba )
```

**Native result:** `void`.

**Call shape [`sdtx_color1i`](../image.lm2#L61806):**

```lm2
image\gpu\sokol\sdtx_color1i(input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4649)

Source: [sokol_debugtext.h:748](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L748)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6bec9442227d3dbe"></a>
## `sdtx_color3b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color3b ( uint8_t r , uint8_t g , uint8_t b )
```

set the current text color

**Native result:** `void`.

**Call shape [`sdtx_color3b`](../image.lm2#L61892):**

```lm2
image\gpu\sokol\sdtx_color3b(input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4617)

Source: [sokol_debugtext.h:743](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L743) · [sokol_debugtext.h:744](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L744)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0a9c2a9e3046e7b7"></a>
## `sdtx_color3f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color3f ( float r , float g , float b )
```

**Native result:** `void`.

**Call shape [`sdtx_color3f`](../image.lm2#L57311):**

```lm2
image\gpu\sokol\sdtx_color3f(input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4625)

Source: [sokol_debugtext.h:745](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L745)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5f0110e15f8740ae"></a>
## `sdtx_color4b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |
| `a` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Call shape [`sdtx_color4b`](../image.lm2#L61951):**

```lm2
image\gpu\sokol\sdtx_color4b(input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4633)

Source: [sokol_debugtext.h:746](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L746)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1f90e5c76e116490"></a>
## `sdtx_color4f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |
| `a` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color4f ( float r , float g , float b , float a )
```

**Native result:** `void`.

**Call shape [`sdtx_color4f`](../image.lm2#L57348):**

```lm2
image\gpu\sokol\sdtx_color4f(input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4641)

Source: [sokol_debugtext.h:747](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L747)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9d159c9f4d3865db"></a>
## `sdtx_context_draw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `sdtx_context` | Debug-text rendering context. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_context_draw ( sdtx_context ctx )
```

**Native result:** `void`.

**Call shape [`sdtx_context_draw`](../image.lm2#L60196):**

```lm2
image\gpu\sokol\sdtx_context_draw(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4731)

Source: [sokol_debugtext.h:717](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L717)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_978a90d1e255b643"></a>
## `sdtx_context_draw_layer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `sdtx_context` | Debug-text rendering context. † |
| `layer_id` | `int` | Debug-text drawing layer to select or render. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_context_draw_layer ( sdtx_context ctx , int layer_id )
```

**Native result:** `void`.

**Call shape [`sdtx_context_draw_layer`](../image.lm2#L58453):**

```lm2
image\gpu\sokol\sdtx_context_draw_layer(input_ctx input_layer_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4747)

Source: [sokol_debugtext.h:719](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L719) · [sokol_debugtext.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L719)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_dc4c2b0a6d97fb84"></a>
## `sdtx_crlf`

### Arguments

No arguments.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_crlf ( void )
```

**Native result:** `void`.

**Call shape [`sdtx_crlf`](../image.lm2#L59397):**

```lm2
image\gpu\sokol\sdtx_crlf()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4608)

Source: [sokol_debugtext.h:741](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L741)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_589bfb39595d12d6"></a>
## `sdtx_default_context`

### Arguments

No arguments.

**LMX result type:** `sdtx_context`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_default_context ( void )
```

**Native result:** `sdtx_context`.

**Call shape [`sdtx_default_context`](../image.lm2#L59127):**

```lm2
image\gpu\sokol\sdtx_default_context()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4501)

Source: [sokol_debugtext.h:713](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L713)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d1b7aaddb5dce3ca"></a>
## `sdtx_destroy_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `sdtx_context` | Debug-text rendering context. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_destroy_context ( sdtx_context ctx )
```

**Native result:** `void`.

**Call shape [`sdtx_destroy_context`](../image.lm2#L60201):**

```lm2
image\gpu\sokol\sdtx_destroy_context(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4473)

Source: [sokol_debugtext.h:710](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L710)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_c338f542c7e21e39"></a>
## `sdtx_draw`

### Arguments

No arguments.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_draw ( void )
```

drawing functions (call inside sokol-gfx render pass)

**Native result:** `void`.

**Call shape [`sdtx_draw`](../image.lm2#L59403):**

```lm2
image\gpu\sokol\sdtx_draw()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4723)

Source: [sokol_debugtext.h:715](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L715) · [sokol_debugtext.h:716](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L716)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_15b06f2fd6ab3c66"></a>
## `sdtx_draw_layer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer_id` | `int` | Debug-text drawing layer to select or render. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_draw_layer ( int layer_id )
```

**Native result:** `void`.

**Call shape [`sdtx_draw_layer`](../image.lm2#L57720):**

```lm2
image\gpu\sokol\sdtx_draw_layer(input_layer_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4739)

Source: [sokol_debugtext.h:718](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L718) · [sokol_debugtext.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L718)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ef0e67f19d58f34e"></a>
## `sdtx_font`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_index` | `int` | Index of the configured debug-text font. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_font ( int font_index )
```

switch to a different font

**Native result:** `void`.

**Call shape [`sdtx_font`](../image.lm2#L57680):**

```lm2
image\gpu\sokol\sdtx_font(input_font_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4513)

Source: [sokol_debugtext.h:724](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L724) · [sokol_debugtext.h:725](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L725) · [sokol_debugtext.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L725)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9750597071322422"></a>
## `sdtx_font_c64`

### Arguments

No arguments.

**LMX result type:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_c64 ( void )
```

**Native result:** `sdtx_font_desc_t`.

**Call shape [`sdtx_font_c64`](../image.lm2#L59140):**

```lm2
image\gpu\sokol\sdtx_font_c64()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4451)

Source: [sokol_debugtext.h:705](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L705)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ad2b724a0d363f6e"></a>
## `sdtx_font_cpc`

### Arguments

No arguments.

**LMX result type:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_cpc ( void )
```

**Native result:** `sdtx_font_desc_t`.

**Call shape [`sdtx_font_cpc`](../image.lm2#L59145):**

```lm2
image\gpu\sokol\sdtx_font_cpc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4446)

Source: [sokol_debugtext.h:704](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L704)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1c124ff15efc715e"></a>
## `sdtx_font_kc853`

### Arguments

No arguments.

**LMX result type:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_kc853 ( void )
```

builtin font data (use to populate sdtx_desc.font[])

**Native result:** `sdtx_font_desc_t`.

**Call shape [`sdtx_font_kc853`](../image.lm2#L59151):**

```lm2
image\gpu\sokol\sdtx_font_kc853()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4431)

Source: [sokol_debugtext.h:700](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L700) · [sokol_debugtext.h:701](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L701)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a95e7f4998967af1"></a>
## `sdtx_font_kc854`

### Arguments

No arguments.

**LMX result type:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_kc854 ( void )
```

**Native result:** `sdtx_font_desc_t`.

**Call shape [`sdtx_font_kc854`](../image.lm2#L59156):**

```lm2
image\gpu\sokol\sdtx_font_kc854()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4436)

Source: [sokol_debugtext.h:702](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L702)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2310b78e995a933e"></a>
## `sdtx_font_oric`

### Arguments

No arguments.

**LMX result type:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_oric ( void )
```

**Native result:** `sdtx_font_desc_t`.

**Call shape [`sdtx_font_oric`](../image.lm2#L59161):**

```lm2
image\gpu\sokol\sdtx_font_oric()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4456)

Source: [sokol_debugtext.h:706](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L706)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_18148aed3c977434"></a>
## `sdtx_font_z1013`

### Arguments

No arguments.

**LMX result type:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_z1013 ( void )
```

**Native result:** `sdtx_font_desc_t`.

**Call shape [`sdtx_font_z1013`](../image.lm2#L59166):**

```lm2
image\gpu\sokol\sdtx_font_z1013()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4441)

Source: [sokol_debugtext.h:703](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L703)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f5daf4dc9ed8cedf"></a>
## `sdtx_get_cleared_fmt_buffer`

### Arguments

No arguments.

**LMX result type:** `sdtx_range`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_range sdtx_get_cleared_fmt_buffer ( void )
```

language bindings helper: get the internal printf format buffer

**Native result:** `sdtx_range`.

**Call shape [`sdtx_get_cleared_fmt_buffer`](../image.lm2#L59175):**

```lm2
image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4713)

Source: [sokol_debugtext.h:757](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L757) · [sokol_debugtext.h:758](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L758)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_eed6e1cce0f2ccae"></a>
## `sdtx_get_context`

### Arguments

No arguments.

**LMX result type:** `sdtx_context`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_get_context ( void )
```

**Native result:** `sdtx_context`.

**Call shape [`sdtx_get_context`](../image.lm2#L59132):**

```lm2
image\gpu\sokol\sdtx_get_context()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4496)

Source: [sokol_debugtext.h:712](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L712)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_093d3a6c6fa8a54a"></a>
## `sdtx_home`

### Arguments

No arguments.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_home ( void )
```

cursor movement functions (relative to origin in character grid coordinates)

**Native result:** `void`.

**Call shape [`sdtx_home`](../image.lm2#L59409):**

```lm2
image\gpu\sokol\sdtx_home()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4549)

Source: [sokol_debugtext.h:733](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L733) · [sokol_debugtext.h:734](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L734)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a201bc2aea883220"></a>
## `sdtx_layer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer_id` | `int` | Debug-text drawing layer to select or render. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_layer ( int layer_id )
```

switch render layer

**Native result:** `void`.

**Call shape [`sdtx_layer`](../image.lm2#L57726):**

```lm2
image\gpu\sokol\sdtx_layer(input_layer_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4505)

Source: [sokol_debugtext.h:721](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L721) · [sokol_debugtext.h:722](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L722) · [sokol_debugtext.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L722)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_61786012798584d1"></a>
## `sdtx_make_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sdtx_context_desc_t` | Text context configuration: text capacity, canvas dimensions and render-target formats. † |

**LMX result type:** `sdtx_context`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_make_context ( const sdtx_context_desc_t * desc )
```

context functions

**Native result:** `sdtx_context`.

**Call shape [`sdtx_make_context`](../image.lm2#L59666):**

```lm2
image\gpu\sokol\sdtx_make_context(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4461)

Source: [sokol_debugtext.h:708](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L708) · [sokol_debugtext.h:709](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L709) · [sokol_debugtext.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L709)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5772101e93494b4b"></a>
## `sdtx_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dx` | `float` | Horizontal displacement of the text cursor. † |
| `dy` | `float` | Vertical displacement of the text cursor. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_move ( float dx , float dy )
```

**Native result:** `void`.

**Call shape [`sdtx_move`](../image.lm2#L57195):**

```lm2
image\gpu\sokol\sdtx_move(input_dx input_dy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4583)

Source: [sokol_debugtext.h:738](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L738) · [sokol_debugtext.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L738)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_201be948beb789c9"></a>
## `sdtx_move_x`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dx` | `float` | Horizontal displacement of the text cursor. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_move_x ( float dx )
```

**Native result:** `void`.

**Call shape [`sdtx_move_x`](../image.lm2#L57203):**

```lm2
image\gpu\sokol\sdtx_move_x(input_dx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4592)

Source: [sokol_debugtext.h:739](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L739) · [sokol_debugtext.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L739)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_8ab59d57a4895e3a"></a>
## `sdtx_move_y`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dy` | `float` | Vertical displacement of the text cursor. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_move_y ( float dy )
```

**Native result:** `void`.

**Call shape [`sdtx_move_y`](../image.lm2#L57211):**

```lm2
image\gpu\sokol\sdtx_move_y(input_dy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4600)

Source: [sokol_debugtext.h:740](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L740) · [sokol_debugtext.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L740)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_203dc6b697e9ade7"></a>
## `sdtx_origin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Position component of the viewport, scissor or text cursor. † |
| `y` | `float` | Position component of the viewport, scissor or text cursor. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_origin ( float x , float y )
```

set a new origin in character grid coordinates

**Native result:** `void`.

**Call shape [`sdtx_origin`](../image.lm2#L57406):**

```lm2
image\gpu\sokol\sdtx_origin(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4540)

Source: [sokol_debugtext.h:730](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L730) · [sokol_debugtext.h:731](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L731)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_644b59e63d606722"></a>
## `sdtx_pos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Position component of the viewport, scissor or text cursor. † |
| `y` | `float` | Position component of the viewport, scissor or text cursor. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_pos ( float x , float y )
```

**Native result:** `void`.

**Call shape [`sdtx_pos`](../image.lm2#L57412):**

```lm2
image\gpu\sokol\sdtx_pos(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4558)

Source: [sokol_debugtext.h:735](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L735)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1908f83534139a83"></a>
## `sdtx_pos_x`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Position component of the viewport, scissor or text cursor. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_pos_x ( float x )
```

**Native result:** `void`.

**Call shape [`sdtx_pos_x`](../image.lm2#L57395):**

```lm2
image\gpu\sokol\sdtx_pos_x(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4567)

Source: [sokol_debugtext.h:736](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L736)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7eb3a91df056ef72"></a>
## `sdtx_pos_y`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `y` | `float` | Position component of the viewport, scissor or text cursor. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_pos_y ( float y )
```

**Native result:** `void`.

**Call shape [`sdtx_pos_y`](../image.lm2#L57642):**

```lm2
image\gpu\sokol\sdtx_pos_y(input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4575)

Source: [sokol_debugtext.h:737](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L737)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_3f19a11d23165678"></a>
## `sdtx_printf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
SOKOL_DEBUGTEXT_API_DECL int sdtx_printf ( const char * fmt , ... ) SOKOL_DEBUGTEXT_PRINTF_ATTR
```

**Native result:** `int`.

**Call form `sdtx_printf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [sokol_debugtext.h:4700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4700)

Source: [sokol_debugtext.h:754](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L754)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0636c408909c897a"></a>
## `sdtx_putc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character to append to the debug-text output. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_putc ( char c )
```

text rendering

**Native result:** `void`.

**Call shape [`sdtx_putc`](../image.lm2#L56603):**

```lm2
image\gpu\sokol\sdtx_putc(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4657)

Source: [sokol_debugtext.h:750](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L750) · [sokol_debugtext.h:751](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L751) · [sokol_debugtext.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L751)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_96a532c193633905"></a>
## `sdtx_putr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `len` | `int` | Number of characters appended from the text range. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_putr ( const char * str , int len )
```

**Native result:** `void`.

**Call shape [`sdtx_putr`](../image.lm2#L57759):**

```lm2
image\gpu\sokol\sdtx_putr(input_str input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4676)

Source: [sokol_debugtext.h:753](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L753) · [sokol_debugtext.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0649b9dc2dca3ce5"></a>
## `sdtx_puts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_puts ( const char * str )
```

**Native result:** `void`.

**Call shape [`sdtx_puts`](../image.lm2#L56692):**

```lm2
image\gpu\sokol\sdtx_puts(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4665)

Source: [sokol_debugtext.h:752](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L752)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bf10a822c4e5deec"></a>
## `sdtx_set_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `sdtx_context` | Debug-text rendering context. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_set_context ( sdtx_context ctx )
```

**Native result:** `void`.

**Call shape [`sdtx_set_context`](../image.lm2#L60206):**

```lm2
image\gpu\sokol\sdtx_set_context(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4485)

Source: [sokol_debugtext.h:711](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L711)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_3a78e512e288d930"></a>
## `sdtx_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sdtx_desc_t` | Debug-text setup containing fonts, default context and resource configuration. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_setup ( const sdtx_desc_t * desc )
```

initialization/shutdown

**Native result:** `void`.

**Call shape [`sdtx_setup`](../image.lm2#L59676):**

```lm2
image\gpu\sokol\sdtx_setup(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4408)

Source: [sokol_debugtext.h:696](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L696) · [sokol_debugtext.h:697](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L697) · [sokol_debugtext.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L697)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7dd2b9d55b20b83a"></a>
## `sdtx_shutdown`

### Arguments

No arguments.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`sdtx_shutdown`](../image.lm2#L59414):**

```lm2
image\gpu\sokol\sdtx_shutdown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_debugtext.h:4420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4420)

Source: [sokol_debugtext.h:698](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L698)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_fe3196d5d07f52ad"></a>
## `sdtx_vprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
SOKOL_DEBUGTEXT_API_DECL int sdtx_vprintf ( const char * fmt , va_list args )
```

**Native result:** `int`.

**Call shape [`sdtx_vprintf`](../image.lm2#L57794):**

```lm2
image\gpu\sokol\sdtx_vprintf(input_fmt input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_debugtext.h:4690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4690)

Source: [sokol_debugtext.h:755](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_14f001ecf379b527"></a>
## `sfb_destroy_framebuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_destroy_framebuffer ( sfb_framebuffer fb )
```

destroy framebuffer object

**Native result:** `void`.

**Call shape [`sfb_destroy_framebuffer`](../image.lm2#L60276):**

```lm2
image\gpu\sokol\sfb_destroy_framebuffer(input_fb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_framebuffer.h:5539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5539)

Source: [sokol_framebuffer.h:538](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L538) · [sokol_framebuffer.h:539](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L539)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4bb429fb25b09e58"></a>
## `sfb_make_framebuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sfb_framebuffer_desc` | Framebuffer dimensions, attachment formats and sampling configuration. † |

**LMX result type:** `sfb_framebuffer`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer sfb_make_framebuffer ( const sfb_framebuffer_desc * desc )
```

create a framebuffer object

**Native result:** `sfb_framebuffer`.

**Call shape [`sfb_make_framebuffer`](../image.lm2#L59697):**

```lm2
image\gpu\sokol\sfb_make_framebuffer(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_framebuffer.h:5526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5526)

Source: [sokol_framebuffer.h:536](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L536) · [sokol_framebuffer.h:537](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L537) · [sokol_framebuffer.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L537)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_46973499858fb29b"></a>
## `sfb_query_framebuffer_desc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |

**LMX result type:** `sfb_framebuffer_desc`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_desc sfb_query_framebuffer_desc ( sfb_framebuffer fb )
```

query the framebuffer desc, with default values patched in

**Native result:** `sfb_framebuffer_desc`.

**Call shape [`sfb_query_framebuffer_desc`](../image.lm2#L60247):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_desc(input_fb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_framebuffer.h:5594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5594)

Source: [sokol_framebuffer.h:553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L553) · [sokol_framebuffer.h:554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L554)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a342b8e63fa0d465"></a>
## `sfb_query_framebuffer_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |

**LMX result type:** `sfb_framebuffer_info`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_info sfb_query_framebuffer_info ( sfb_framebuffer fb )
```

query current framebuffer properties

**Native result:** `sfb_framebuffer_info`.

**Call shape [`sfb_query_framebuffer_info`](../image.lm2#L60257):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_info(input_fb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_framebuffer.h:5560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5560)

Source: [sokol_framebuffer.h:551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L551) · [sokol_framebuffer.h:552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L552)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_037e1ee040cc35cc"></a>
## `sfb_query_framebuffer_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |

**LMX result type:** `sfb_resource_state`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_resource_state sfb_query_framebuffer_state ( sfb_framebuffer fb )
```

query framebuffer resource state (valid or failed)

**Native result:** `sfb_resource_state`.

**Call shape [`sfb_query_framebuffer_state`](../image.lm2#L60267):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_state(input_fb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_framebuffer.h:5554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5554)

Source: [sokol_framebuffer.h:549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L549) · [sokol_framebuffer.h:550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L550)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_28e1fb3c968a5a5c"></a>
## `sfb_render`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_render ( sfb_framebuffer fb )
```

draw framebuffer content with default shader (must be called inside a sokol-gfx render pass)

**Native result:** `void`.

**Call shape [`sfb_render`](../image.lm2#L60282):**

```lm2
image\gpu\sokol\sfb_render(input_fb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_framebuffer.h:5708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5708)

Source: [sokol_framebuffer.h:544](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L544) · [sokol_framebuffer.h:545](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L545)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bfc15723a39ef88a"></a>
## `sfb_render_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |
| `desc` | `@const_sfb_render_desc` | Framebuffer rendering parameters, including destination rectangle and render state. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_render_ex ( sfb_framebuffer fb , const sfb_render_desc * desc )
```

draw framebuffer content with injected shader (must be called inside a sokol-gfx render pass)

**Native result:** `void`.

**Call shape [`sfb_render_ex`](../image.lm2#L58465):**

```lm2
image\gpu\sokol\sfb_render_ex(input_fb input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_framebuffer.h:5714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5714)

Source: [sokol_framebuffer.h:546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L546) · [sokol_framebuffer.h:547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L547) · [sokol_framebuffer.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L547)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_52e8da7ad0fd667e"></a>
## `sfb_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |
| `desc` | `@const_sfb_resize_desc` | Framebuffer handle and new dimensions used by the resize operation. † |

**LMX result type:** `native_bool`.

```c
SOKOL_FRAMEBUFFER_API_DECL bool sfb_resize ( sfb_framebuffer fb , const sfb_resize_desc * desc )
```

resize internal images (no-op if resize isn't needed), return true when images had to be re-created

**Native result:** `bool`.

**Call shape [`sfb_resize`](../image.lm2#L58478):**

```lm2
image\gpu\sokol\sfb_resize(input_fb input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_framebuffer.h:5612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5612)

Source: [sokol_framebuffer.h:540](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L540) · [sokol_framebuffer.h:541](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L541) · [sokol_framebuffer.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L541)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_11c4cd32053f073a"></a>
## `sfb_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sfb_desc` | Framebuffer-helper setup: resource pool, allocator and logging configuration. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_setup ( const sfb_desc * desc )
```

setup sokol-framebuffer

**Native result:** `void`.

**Call shape [`sfb_setup`](../image.lm2#L59686):**

```lm2
image\gpu\sokol\sfb_setup(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_framebuffer.h:5506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5506)

Source: [sokol_framebuffer.h:531](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L531) · [sokol_framebuffer.h:532](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L532) · [sokol_framebuffer.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L532)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_277e5712b3f60aaa"></a>
## `sfb_shutdown`

### Arguments

No arguments.

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_shutdown ( void )
```

shutdown sokol-framebuffer

**Native result:** `void`.

**Call shape [`sfb_shutdown`](../image.lm2#L59420):**

```lm2
image\gpu\sokol\sfb_shutdown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_framebuffer.h:5517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5517)

Source: [sokol_framebuffer.h:533](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L533) · [sokol_framebuffer.h:534](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L534)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_54a5499b232860c8"></a>
## `sfb_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |
| `desc` | `@const_sfb_update_desc` | Framebuffer handle and pixel data used to update its image. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_update ( sfb_framebuffer fb , const sfb_update_desc * desc )
```

update framebuffer and/or color palette content (must be called outside any sokol-gfx pass)

**Native result:** `void`.

**Call shape [`sfb_update`](../image.lm2#L58490):**

```lm2
image\gpu\sokol\sfb_update(input_fb input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_framebuffer.h:5648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5648)

Source: [sokol_framebuffer.h:542](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L542) · [sokol_framebuffer.h:543](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L543) · [sokol_framebuffer.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L543)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_29e32547e7c87923"></a>
## `sfetch_bind_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |
| `buffer` | `sfetch_range_t` | Memory range used to receive fetched file data. † |

```c
SOKOL_FETCH_API_DECL void sfetch_bind_buffer ( sfetch_handle_t h , sfetch_range_t buffer )
```

bind a data buffer to a request (request must not currently have a buffer bound, must be called from response callback

**Native result:** `void`.

**Call shape [`sfetch_bind_buffer`](../image.lm2#L58503):**

```lm2
image\gpu\sokol\sfetch_bind_buffer(input_h input_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_fetch.h:2748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2748)

Source: [sokol_fetch.h:1105](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1105) · [sokol_fetch.h:1106](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1106) · [sokol_fetch.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1106)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1d1d0999cd245bf5"></a>
## `sfetch_cancel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |

```c
SOKOL_FETCH_API_DECL void sfetch_cancel ( sfetch_handle_t h )
```

cancel a request that's in flight (will call response callback with .cancelled + .finished)

**Native result:** `void`.

**Call shape [`sfetch_cancel`](../image.lm2#L60363):**

```lm2
image\gpu\sokol\sfetch_cancel(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_fetch.h:2795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2795)

Source: [sokol_fetch.h:1109](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1109) · [sokol_fetch.h:1110](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1110)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d57e6fa33b499ea4"></a>
## `sfetch_continue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |

```c
SOKOL_FETCH_API_DECL void sfetch_continue ( sfetch_handle_t h )
```

continue a paused request

**Native result:** `void`.

**Call shape [`sfetch_continue`](../image.lm2#L60369):**

```lm2
image\gpu\sokol\sfetch_continue(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_fetch.h:2785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2785)

Source: [sokol_fetch.h:1113](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1113) · [sokol_fetch.h:1114](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1114)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e030d28b9a93e786"></a>
## `sfetch_desc`

### Arguments

No arguments.

**LMX result type:** `sfetch_desc_t`.

```c
SOKOL_FETCH_API_DECL sfetch_desc_t sfetch_desc ( void )
```

get the desc struct that was passed to sfetch_setup()

**Native result:** `sfetch_desc_t`.

**Call shape [`sfetch_desc`](../image.lm2#L59184):**

```lm2
image\gpu\sokol\sfetch_desc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_fetch.h:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2679)

Source: [sokol_fetch.h:1091](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1091) · [sokol_fetch.h:1092](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1092)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_c816a048b9fc50a1"></a>
## `sfetch_dowork`

### Arguments

No arguments.

```c
SOKOL_FETCH_API_DECL void sfetch_dowork ( void )
```

do per-frame work, moves requests into and out of IO threads, and invokes response-callbacks

**Native result:** `void`.

**Call shape [`sfetch_dowork`](../image.lm2#L59426):**

```lm2
image\gpu\sokol\sfetch_dowork()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_fetch.h:2729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2729)

Source: [sokol_fetch.h:1102](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1102) · [sokol_fetch.h:1103](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1103)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a423a31cacd78c04"></a>
## `sfetch_handle_valid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |

**LMX result type:** `native_bool`.

```c
SOKOL_FETCH_API_DECL bool sfetch_handle_valid ( sfetch_handle_t h )
```

return true if a handle is valid *and* the request is alive

**Native result:** `bool`.

**Call shape [`sfetch_handle_valid`](../image.lm2#L60343):**

```lm2
image\gpu\sokol\sfetch_handle_valid(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_fetch.h:2693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2693)

Source: [sokol_fetch.h:1100](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1100) · [sokol_fetch.h:1101](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1101)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_cd4725b56a252026"></a>
## `sfetch_max_path`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_FETCH_API_DECL int sfetch_max_path ( void )
```

return the value of the SFETCH_MAX_PATH implementation config value

**Native result:** `int`.

**Call shape [`sfetch_max_path`](../image.lm2#L58975):**

```lm2
image\gpu\sokol\sfetch_max_path()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_fetch.h:2689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2689)

Source: [sokol_fetch.h:1095](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1095) · [sokol_fetch.h:1096](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1096)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_335889a590959b85"></a>
## `sfetch_max_userdata_bytes`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_FETCH_API_DECL int sfetch_max_userdata_bytes ( void )
```

return the max userdata size in number of bytes (SFETCH_MAX_USERDATA_UINT64 * sizeof(uint64_t))

**Native result:** `int`.

**Call shape [`sfetch_max_userdata_bytes`](../image.lm2#L58981):**

```lm2
image\gpu\sokol\sfetch_max_userdata_bytes()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_fetch.h:2685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2685)

Source: [sokol_fetch.h:1093](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1093) · [sokol_fetch.h:1094](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1094)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_33535e37564a56ae"></a>
## `sfetch_pause`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |

```c
SOKOL_FETCH_API_DECL void sfetch_pause ( sfetch_handle_t h )
```

pause a request (will call response callback each frame with .paused)

**Native result:** `void`.

**Call shape [`sfetch_pause`](../image.lm2#L60375):**

```lm2
image\gpu\sokol\sfetch_pause(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_fetch.h:2775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2775)

Source: [sokol_fetch.h:1111](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1111) · [sokol_fetch.h:1112](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1112)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_284b03b8528bb0ac"></a>
## `sfetch_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `request` | `@const_sfetch_request_t` | Asynchronous file request specifying path, range, buffer and callback. † |

**LMX result type:** `sfetch_handle_t`.

```c
SOKOL_FETCH_API_DECL sfetch_handle_t sfetch_send ( const sfetch_request_t * request )
```

send a fetch-request, get handle to request back

**Native result:** `sfetch_handle_t`.

**Call shape [`sfetch_send`](../image.lm2#L59718):**

```lm2
image\gpu\sokol\sfetch_send(input_request)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_fetch.h:2703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2703)

Source: [sokol_fetch.h:1098](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1098) · [sokol_fetch.h:1099](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1099) · [sokol_fetch.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1099)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4d0aa44ade260cb3"></a>
## `sfetch_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sfetch_desc_t` | Asynchronous fetch limits, channel/lane counts and allocation/logging configuration. † |

```c
SOKOL_FETCH_API_DECL void sfetch_setup ( const sfetch_desc_t * desc )
```

setup sokol-fetch (can be called on multiple threads)

**Native result:** `void`.

**Call shape [`sfetch_setup`](../image.lm2#L59707):**

```lm2
image\gpu\sokol\sfetch_setup(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_fetch.h:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2630)

Source: [sokol_fetch.h:1085](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1085) · [sokol_fetch.h:1086](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1086) · [sokol_fetch.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1086)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6ac27dcbe143a197"></a>
## `sfetch_shutdown`

### Arguments

No arguments.

```c
SOKOL_FETCH_API_DECL void sfetch_shutdown ( void )
```

discard a sokol-fetch context

**Native result:** `void`.

**Call shape [`sfetch_shutdown`](../image.lm2#L59432):**

```lm2
image\gpu\sokol\sfetch_shutdown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_fetch.h:2658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2658)

Source: [sokol_fetch.h:1087](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1087) · [sokol_fetch.h:1088](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1088)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a7de266250cd401c"></a>
## `sfetch_unbind_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |

**LMX result type:** `@`.

```c
SOKOL_FETCH_API_DECL void * sfetch_unbind_buffer ( sfetch_handle_t h )
```

clear the 'buffer binding' of a request, returns previous buffer pointer (can be 0), must be called from response callback

**Native result:** `void *`.

**Call shape [`sfetch_unbind_buffer`](../image.lm2#L60354):**

```lm2
image\gpu\sokol\sfetch_unbind_buffer(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_fetch.h:2760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2760)

Source: [sokol_fetch.h:1107](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1107) · [sokol_fetch.h:1108](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1108)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4d8a6f54865540f1"></a>
## `sfetch_valid`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_FETCH_API_DECL bool sfetch_valid ( void )
```

return true if sokol-fetch has been setup

**Native result:** `bool`.

**Call shape [`sfetch_valid`](../image.lm2#L59049):**

```lm2
image\gpu\sokol\sfetch_valid()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_fetch.h:2674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2674)

Source: [sokol_fetch.h:1089](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1089) · [sokol_fetch.h:1090](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1090)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b1cea3acbd560b9f"></a>
## `sg_add_commit_listener`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `listener` | `sg_commit_listener` | Frame-commit listener callback and its associated user context. † |

**LMX result type:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_add_commit_listener ( sg_commit_listener listener )
```

**Native result:** `bool`.

**Call shape [`sg_add_commit_listener`](../image.lm2#L60583):**

```lm2
image\gpu\sokol\sg_add_commit_listener(input_listener)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30119)

Source: [sokol_gfx.h:6293](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6293) · [sokol_gfx.h:6293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6293)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_add_commit_listener](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6293)


<a id="method-capi_09738acafa7e4d1a"></a>
## `sg_alloc_buffer`

### Arguments

No arguments.

**LMX result type:** `sg_buffer`.

```c
SOKOL_GFX_API_DECL sg_buffer sg_alloc_buffer ( void )
```

separate resource allocation and initialization (for async setup)

**Native result:** `sg_buffer`.

**Call shape [`sg_alloc_buffer`](../image.lm2#L59208):**

```lm2
image\gpu\sokol\sg_alloc_buffer()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28915)

Source: [sokol_gfx.h:6390](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6390) · [sokol_gfx.h:6391](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6391)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_alloc_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6391)


<a id="method-capi_8c88be59670521a9"></a>
## `sg_alloc_image`

### Arguments

No arguments.

**LMX result type:** `sg_image`.

```c
SOKOL_GFX_API_DECL sg_image sg_alloc_image ( void )
```

**Native result:** `sg_image`.

**Call shape [`sg_alloc_image`](../image.lm2#L59241):**

```lm2
image\gpu\sokol\sg_alloc_image()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28922)

Source: [sokol_gfx.h:6392](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6392)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_alloc_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6392)


<a id="method-capi_1f290f1c1e6f4239"></a>
## `sg_alloc_pipeline`

### Arguments

No arguments.

**LMX result type:** `sg_pipeline`.

```c
SOKOL_GFX_API_DECL sg_pipeline sg_alloc_pipeline ( void )
```

**Native result:** `sg_pipeline`.

**Call shape [`sg_alloc_pipeline`](../image.lm2#L59265):**

```lm2
image\gpu\sokol\sg_alloc_pipeline()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28943)

Source: [sokol_gfx.h:6395](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6395)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_alloc_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6395)


<a id="method-capi_7a597791f21655cb"></a>
## `sg_alloc_sampler`

### Arguments

No arguments.

**LMX result type:** `sg_sampler`.

```c
SOKOL_GFX_API_DECL sg_sampler sg_alloc_sampler ( void )
```

**Native result:** `sg_sampler`.

**Call shape [`sg_alloc_sampler`](../image.lm2#L59273):**

```lm2
image\gpu\sokol\sg_alloc_sampler()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28929)

Source: [sokol_gfx.h:6393](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6393)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_alloc_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6393)


<a id="method-capi_7782fbd68a4798e7"></a>
## `sg_alloc_shader`

### Arguments

No arguments.

**LMX result type:** `sg_shader`.

```c
SOKOL_GFX_API_DECL sg_shader sg_alloc_shader ( void )
```

**Native result:** `sg_shader`.

**Call shape [`sg_alloc_shader`](../image.lm2#L59281):**

```lm2
image\gpu\sokol\sg_alloc_shader()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28936)

Source: [sokol_gfx.h:6394](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6394)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_alloc_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6394)


<a id="method-capi_20c05f0bb70312b2"></a>
## `sg_alloc_view`

### Arguments

No arguments.

**LMX result type:** `sg_view`.

```c
SOKOL_GFX_API_DECL sg_view sg_alloc_view ( void )
```

**Native result:** `sg_view`.

**Call shape [`sg_alloc_view`](../image.lm2#L59305):**

```lm2
image\gpu\sokol\sg_alloc_view()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28950)

Source: [sokol_gfx.h:6396](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6396)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_alloc_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6396)


<a id="method-capi_5ef6423c728e1edd"></a>
## `sg_apply_bindings`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bindings` | `@const_sg_bindings` | Graphics bindings selecting the vertex/index buffers, images and samplers. † |

```c
SOKOL_GFX_API_DECL void sg_apply_bindings ( const sg_bindings * bindings )
```

**Native result:** `void`.

**Call shape [`sg_apply_bindings`](../image.lm2#L59727):**

```lm2
image\gpu\sokol\sg_apply_bindings(input_bindings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29628)

Source: [sokol_gfx.h:6317](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6317)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_apply_bindings](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6317)


<a id="method-capi_087c95bdd70e1fc1"></a>
## `sg_apply_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_apply_pipeline ( sg_pipeline pip )
```

**Native result:** `void`.

**Call shape [`sg_apply_pipeline`](../image.lm2#L61076):**

```lm2
image\gpu\sokol\sg_apply_pipeline(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29604)

Source: [sokol_gfx.h:6316](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6316)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_apply_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6316)


<a id="method-capi_86db32f9d39f32da"></a>
## `sg_apply_scissor_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `int` | Position component of the viewport, scissor or text cursor. † |
| `y` | `int` | Position component of the viewport, scissor or text cursor. † |
| `width` | `int` | Width of the rectangular rendering region. † |
| `height` | `int` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_GFX_API_DECL void sg_apply_scissor_rect ( int x , int y , int width , int height , bool origin_top_left )
```

**Native result:** `void`.

**Call shape [`sg_apply_scissor_rect`](../image.lm2#L58132):**

```lm2
image\gpu\sokol\sg_apply_scissor_rect(input_x input_y input_width input_height input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29585)

Source: [sokol_gfx.h:6314](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6314)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_apply_scissor_rect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6314)


<a id="method-capi_a2b04e4f0e06e0de"></a>
## `sg_apply_scissor_rectf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Position component of the viewport, scissor or text cursor. † |
| `y` | `float` | Position component of the viewport, scissor or text cursor. † |
| `width` | `float` | Width of the rectangular rendering region. † |
| `height` | `float` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_GFX_API_DECL void sg_apply_scissor_rectf ( float x , float y , float width , float height , bool origin_top_left )
```

**Native result:** `void`.

**Call shape [`sg_apply_scissor_rectf`](../image.lm2#L57903):**

```lm2
image\gpu\sokol\sg_apply_scissor_rectf(input_x input_y input_width input_height input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29600)

Source: [sokol_gfx.h:6315](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6315)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_apply_scissor_rectf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6315)


<a id="method-capi_1f513f20dc749dec"></a>
## `sg_apply_uniforms`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ub_slot` | `int` | Shader uniform-block slot receiving the supplied data. † |
| `data` | `@const_sg_range` | Memory-range descriptor pairing an address with its size. † |

```c
SOKOL_GFX_API_DECL void sg_apply_uniforms ( int ub_slot , const sg_range * data )
```

**Native result:** `void`.

**Call shape [`sg_apply_uniforms`](../image.lm2#L58167):**

```lm2
image\gpu\sokol\sg_apply_uniforms(input_ub_slot input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29711)

Source: [sokol_gfx.h:6318](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6318) · [sokol_gfx.h:6318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6318)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_apply_uniforms](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6318)


<a id="method-capi_fbde6b549d6a895c"></a>
## `sg_apply_viewport`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `int` | Position component of the viewport, scissor or text cursor. † |
| `y` | `int` | Position component of the viewport, scissor or text cursor. † |
| `width` | `int` | Width of the rectangular rendering region. † |
| `height` | `int` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_GFX_API_DECL void sg_apply_viewport ( int x , int y , int width , int height , bool origin_top_left )
```

**Native result:** `void`.

**Call shape [`sg_apply_viewport`](../image.lm2#L58141):**

```lm2
image\gpu\sokol\sg_apply_viewport(input_x input_y input_width input_height input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29566)

Source: [sokol_gfx.h:6312](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6312)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_apply_viewport](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6312)


<a id="method-capi_b8ac36f1eb9b01b3"></a>
## `sg_apply_viewportf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Position component of the viewport, scissor or text cursor. † |
| `y` | `float` | Position component of the viewport, scissor or text cursor. † |
| `width` | `float` | Width of the rectangular rendering region. † |
| `height` | `float` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_GFX_API_DECL void sg_apply_viewportf ( float x , float y , float width , float height , bool origin_top_left )
```

**Native result:** `void`.

**Call shape [`sg_apply_viewportf`](../image.lm2#L57912):**

```lm2
image\gpu\sokol\sg_apply_viewportf(input_x input_y input_width input_height input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29581)

Source: [sokol_gfx.h:6313](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6313)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_apply_viewportf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6313)


<a id="method-capi_083a7f9f856384e9"></a>
## `sg_begin_pass`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pass` | `@const_sg_pass` | Render-pass attachments, clear/load actions and swapchain selection. † |

```c
SOKOL_GFX_API_DECL void sg_begin_pass ( const sg_pass * pass )
```

render and compute functions

**Native result:** `void`.

**Call shape [`sg_begin_pass`](../image.lm2#L59814):**

```lm2
image\gpu\sokol\sg_begin_pass(input_pass)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29521)

Source: [sokol_gfx.h:6310](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6310) · [sokol_gfx.h:6311](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6311) · [sokol_gfx.h:6311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6311)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_begin_pass](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6311)


<a id="method-capi_f135ca15f0fa0ae5"></a>
## `sg_color_lerp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `color_a` | `@const_sg_color` | RGBA color value. † |
| `color_b` | `@const_sg_color` | RGBA color value. † |
| `amount` | `float` | Interpolation factor between the two input colors. † |

**LMX result type:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_lerp ( const sg_color * color_a , const sg_color * color_b , float amount )
```

**Native result:** `sg_color`.

**Call shape [`sg_color_lerp`](../image.lm2#L58193):**

```lm2
image\gpu\sokol\sg_color_lerp(input_color_a input_color_b input_amount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_color.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1114)

Source: [sokol_color.h:157](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L157) · [sokol_color.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L157)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_47d704b9cc76d005"></a>
## `sg_color_lerp_precise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `color_a` | `@const_sg_color` | RGBA color value. † |
| `color_b` | `@const_sg_color` | RGBA color value. † |
| `amount` | `float` | Interpolation factor between the two input colors. † |

**LMX result type:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_lerp_precise ( const sg_color * color_a , const sg_color * color_b , float amount )
```

**Native result:** `sg_color`.

**Call shape [`sg_color_lerp_precise`](../image.lm2#L58200):**

```lm2
image\gpu\sokol\sg_color_lerp_precise(input_color_a input_color_b input_amount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_color.h:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1126)

Source: [sokol_color.h:158](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L158) · [sokol_color.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L158)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_487ac5882f456983"></a>
## `sg_color_multiply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `color` | `@const_sg_color` | RGBA color value. † |
| `scale` | `float` | Scalar multiplier applied to the input color components. † |

**LMX result type:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_multiply ( const sg_color * color , float scale )
```

**Native result:** `sg_color`.

**Call shape [`sg_color_multiply`](../image.lm2#L58179):**

```lm2
image\gpu\sokol\sg_color_multiply(input_color input_scale)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_color.h:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1138)

Source: [sokol_color.h:159](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L159) · [sokol_color.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L159)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e1680854d18b5ae7"></a>
## `sg_commit`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_commit ( void )
```

**Native result:** `void`.

**Call shape [`sg_commit`](../image.lm2#L59437):**

```lm2
image\gpu\sokol\sg_commit()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:29857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29857)

Source: [sokol_gfx.h:6325](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6325)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_commit](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6325)


<a id="method-capi_d8914ac9086374e8"></a>
## `sg_copy_buffer_to_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_copy_buffer_to_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_copy_buffer_to_buffer ( const sg_copy_buffer_to_buffer_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_copy_buffer_to_buffer`](../image.lm2#L59757):**

```lm2
image\gpu\sokol\sg_copy_buffer_to_buffer(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30002)

Source: [sokol_gfx.h:6334](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6334)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_copy_buffer_to_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6334)


<a id="method-capi_c78ffec26a83a3f8"></a>
## `sg_copy_buffer_to_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_copy_buffer_to_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_copy_buffer_to_image ( const sg_copy_buffer_to_image_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_copy_buffer_to_image`](../image.lm2#L59766):**

```lm2
image\gpu\sokol\sg_copy_buffer_to_image(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30031)

Source: [sokol_gfx.h:6335](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6335)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_copy_buffer_to_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6335)


<a id="method-capi_9ae0a1c3111dc8ee"></a>
## `sg_copy_image_to_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_copy_image_to_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_copy_image_to_image ( const sg_copy_image_to_image_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_copy_image_to_image`](../image.lm2#L59775):**

```lm2
image\gpu\sokol\sg_copy_image_to_image(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30067)

Source: [sokol_gfx.h:6336](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6336)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_copy_image_to_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6336)


<a id="method-capi_6327a15c0ca548e6"></a>
## `sg_d3d11_device`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_d3d11_device ( void )
```

D3D11: return ID3D11Device

**Native result:** `const void *`.

**Call shape [`sg_d3d11_device`](../image.lm2#L58828):**

```lm2
image\gpu\sokol\sg_d3d11_device()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30548)

Source: [sokol_gfx.h:6546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6546) · [sokol_gfx.h:6547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6547)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_d3d11_device](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6547)


<a id="method-capi_ff2fbfe62da9a483"></a>
## `sg_d3d11_device_context`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_d3d11_device_context ( void )
```

D3D11: return ID3D11DeviceContext

**Native result:** `const void *`.

**Call shape [`sg_d3d11_device_context`](../image.lm2#L58834):**

```lm2
image\gpu\sokol\sg_d3d11_device_context()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30556)

Source: [sokol_gfx.h:6548](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6548) · [sokol_gfx.h:6549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6549)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_d3d11_device_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6549)


<a id="method-capi_50a0653fa3bea8e9"></a>
## `sg_d3d11_query_buffer_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_d3d11_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_buffer_info sg_d3d11_query_buffer_info ( sg_buffer buf )
```

D3D11: get internal buffer resource objects

**Native result:** `sg_d3d11_buffer_info`.

**Call shape [`sg_d3d11_query_buffer_info`](../image.lm2#L60445):**

```lm2
image\gpu\sokol\sg_d3d11_query_buffer_info(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30564)

Source: [sokol_gfx.h:6550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6550) · [sokol_gfx.h:6551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6551)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_d3d11_query_buffer_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6551)


<a id="method-capi_ca06fc0762145145"></a>
## `sg_d3d11_query_image_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_d3d11_image_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_image_info sg_d3d11_query_image_info ( sg_image img )
```

D3D11: get internal image resource objects

**Native result:** `sg_d3d11_image_info`.

**Call shape [`sg_d3d11_query_image_info`](../image.lm2#L60778):**

```lm2
image\gpu\sokol\sg_d3d11_query_image_info(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30578)

Source: [sokol_gfx.h:6552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6552) · [sokol_gfx.h:6553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6553)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_d3d11_query_image_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6553)


<a id="method-capi_fc6dbc9febb90a87"></a>
## `sg_d3d11_query_pipeline_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

**LMX result type:** `sg_d3d11_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_pipeline_info sg_d3d11_query_pipeline_info ( sg_pipeline pip )
```

D3D11: get internal pipeline resource objects

**Native result:** `sg_d3d11_pipeline_info`.

**Call shape [`sg_d3d11_query_pipeline_info`](../image.lm2#L61021):**

```lm2
image\gpu\sokol\sg_d3d11_query_pipeline_info(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30626)

Source: [sokol_gfx.h:6558](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6558) · [sokol_gfx.h:6559](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6559)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_d3d11_query_pipeline_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6559)


<a id="method-capi_afee6860332f9683"></a>
## `sg_d3d11_query_sampler_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

**LMX result type:** `sg_d3d11_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_sampler_info sg_d3d11_query_sampler_info ( sg_sampler smp )
```

D3D11: get internal sampler resource objects

**Native result:** `sg_d3d11_sampler_info`.

**Call shape [`sg_d3d11_query_sampler_info`](../image.lm2#L61177):**

```lm2
image\gpu\sokol\sg_d3d11_query_sampler_info(input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30594)

Source: [sokol_gfx.h:6554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6554) · [sokol_gfx.h:6555](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6555)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_d3d11_query_sampler_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6555)


<a id="method-capi_fc09662a54efe2c2"></a>
## `sg_d3d11_query_shader_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

**LMX result type:** `sg_d3d11_shader_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_shader_info sg_d3d11_query_shader_info ( sg_shader shd )
```

D3D11: get internal shader resource objects

**Native result:** `sg_d3d11_shader_info`.

**Call shape [`sg_d3d11_query_shader_info`](../image.lm2#L61298):**

```lm2
image\gpu\sokol\sg_d3d11_query_shader_info(input_shd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30608)

Source: [sokol_gfx.h:6556](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6556) · [sokol_gfx.h:6557](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6557)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_d3d11_query_shader_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6557)


<a id="method-capi_917a2c5203f338a0"></a>
## `sg_d3d11_query_view_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_d3d11_view_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_view_info sg_d3d11_query_view_info ( sg_view view )
```

D3D11: get internal view resource objects

**Native result:** `sg_d3d11_view_info`.

**Call shape [`sg_d3d11_query_view_info`](../image.lm2#L61478):**

```lm2
image\gpu\sokol\sg_d3d11_query_view_info(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30643)

Source: [sokol_gfx.h:6560](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6560) · [sokol_gfx.h:6561](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6561)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_d3d11_query_view_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6561)


<a id="method-capi_6b449d0d4ab9a9de"></a>
## `sg_dealloc_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_buffer ( sg_buffer buf )
```

**Native result:** `void`.

**Call shape [`sg_dealloc_buffer`](../image.lm2#L60503):**

```lm2
image\gpu\sokol\sg_dealloc_buffer(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:28957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28957)

Source: [sokol_gfx.h:6397](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6397)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dealloc_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6397)


<a id="method-capi_e64146c6302a9b9b"></a>
## `sg_dealloc_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_image ( sg_image img )
```

**Native result:** `void`.

**Call shape [`sg_dealloc_image`](../image.lm2#L60870):**

```lm2
image\gpu\sokol\sg_dealloc_image(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:28970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28970)

Source: [sokol_gfx.h:6398](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6398)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dealloc_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6398)


<a id="method-capi_a1a2599832a1157c"></a>
## `sg_dealloc_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_pipeline ( sg_pipeline pip )
```

**Native result:** `void`.

**Call shape [`sg_dealloc_pipeline`](../image.lm2#L61081):**

```lm2
image\gpu\sokol\sg_dealloc_pipeline(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29009)

Source: [sokol_gfx.h:6401](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6401)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dealloc_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6401)


<a id="method-capi_3c36098b6bbc2f48"></a>
## `sg_dealloc_sampler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_sampler ( sg_sampler smp )
```

**Native result:** `void`.

**Call shape [`sg_dealloc_sampler`](../image.lm2#L61242):**

```lm2
image\gpu\sokol\sg_dealloc_sampler(input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:28983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28983)

Source: [sokol_gfx.h:6399](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6399)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dealloc_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6399)


<a id="method-capi_cb5d62c61610ace1"></a>
## `sg_dealloc_shader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_shader ( sg_shader shd )
```

**Native result:** `void`.

**Call shape [`sg_dealloc_shader`](../image.lm2#L61363):**

```lm2
image\gpu\sokol\sg_dealloc_shader(input_shd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:28996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28996)

Source: [sokol_gfx.h:6400](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6400)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dealloc_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6400)


<a id="method-capi_549f65daf73ae24c"></a>
## `sg_dealloc_view`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_view ( sg_view view )
```

**Native result:** `void`.

**Call shape [`sg_dealloc_view`](../image.lm2#L61551):**

```lm2
image\gpu\sokol\sg_dealloc_view(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29022)

Source: [sokol_gfx.h:6402](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6402)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dealloc_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6402)


<a id="method-capi_9bd7737b5156b35f"></a>
## `sg_destroy_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_buffer ( sg_buffer buf )
```

**Native result:** `void`.

**Call shape [`sg_destroy_buffer`](../image.lm2#L60508):**

```lm2
image\gpu\sokol\sg_destroy_buffer(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29425)

Source: [sokol_gfx.h:6303](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6303)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_destroy_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6303)


<a id="method-capi_798d598ceb158854"></a>
## `sg_destroy_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_image ( sg_image img )
```

**Native result:** `void`.

**Call shape [`sg_destroy_image`](../image.lm2#L60875):**

```lm2
image\gpu\sokol\sg_destroy_image(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29441)

Source: [sokol_gfx.h:6304](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6304)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_destroy_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6304)


<a id="method-capi_626ef9fba6e99613"></a>
## `sg_destroy_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_pipeline ( sg_pipeline pip )
```

**Native result:** `void`.

**Call shape [`sg_destroy_pipeline`](../image.lm2#L61086):**

```lm2
image\gpu\sokol\sg_destroy_pipeline(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29489)

Source: [sokol_gfx.h:6307](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6307)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_destroy_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6307)


<a id="method-capi_e462f309b0f61cec"></a>
## `sg_destroy_sampler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_sampler ( sg_sampler smp )
```

**Native result:** `void`.

**Call shape [`sg_destroy_sampler`](../image.lm2#L61247):**

```lm2
image\gpu\sokol\sg_destroy_sampler(input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29457)

Source: [sokol_gfx.h:6305](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6305)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_destroy_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6305)


<a id="method-capi_8dde7e5d47f86f55"></a>
## `sg_destroy_shader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_shader ( sg_shader shd )
```

**Native result:** `void`.

**Call shape [`sg_destroy_shader`](../image.lm2#L61368):**

```lm2
image\gpu\sokol\sg_destroy_shader(input_shd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29473)

Source: [sokol_gfx.h:6306](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6306)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_destroy_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6306)


<a id="method-capi_fef051df395644fd"></a>
## `sg_destroy_view`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_view ( sg_view view )
```

**Native result:** `void`.

**Call shape [`sg_destroy_view`](../image.lm2#L61556):**

```lm2
image\gpu\sokol\sg_destroy_view(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29505)

Source: [sokol_gfx.h:6308](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6308)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_destroy_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6308)


<a id="method-capi_4ae8db1f0b6a6dd8"></a>
## `sg_disable_stats`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_disable_stats ( void )
```

**Native result:** `void`.

**Call shape [`sg_disable_stats`](../image.lm2#L59442):**

```lm2
image\gpu\sokol\sg_disable_stats()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30134)

Source: [sokol_gfx.h:6424](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6424)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_disable_stats](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6424)


<a id="method-capi_56f13cf1957ec1e6"></a>
## `sg_dispatch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_groups_x` | `int` | Number of compute workgroups along the x axis. † |
| `num_groups_y` | `int` | Number of compute workgroups along the y axis. † |
| `num_groups_z` | `int` | Number of compute workgroups along the z axis. † |

```c
SOKOL_GFX_API_DECL void sg_dispatch ( int num_groups_x , int num_groups_y , int num_groups_z )
```

**Native result:** `void`.

**Call shape [`sg_dispatch`](../image.lm2#L57748):**

```lm2
image\gpu\sokol\sg_dispatch(input_num_groups_x input_num_groups_y input_num_groups_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29798)

Source: [sokol_gfx.h:6322](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6322) · [sokol_gfx.h:6322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6322)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dispatch](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6322)


<a id="method-capi_a79e48141c6eb60e"></a>
## `sg_dispatch_indirect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |
| `offset` | `int` | Byte offset of the command parameters in the indirect buffer. † |

```c
SOKOL_GFX_API_DECL void sg_dispatch_indirect ( sg_buffer buf , int offset )
```

**Native result:** `void`.

**Call shape [`sg_dispatch_indirect`](../image.lm2#L58514):**

```lm2
image\gpu\sokol\sg_dispatch_indirect(input_buf input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29817)

Source: [sokol_gfx.h:6323](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6323) · [sokol_gfx.h:6323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6323)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dispatch_indirect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6323)


<a id="method-capi_04b22cb3e6c17b60"></a>
## `sg_draw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base_element` | `int` | Index of the first vertex or index-buffer element to draw. † |
| `num_elements` | `int` | Number of vertices or index-buffer elements to draw. † |
| `num_instances` | `int` | Number of instances to draw. † |

```c
SOKOL_GFX_API_DECL void sg_draw ( int base_element , int num_elements , int num_instances )
```

**Native result:** `void`.

**Call shape [`sg_draw`](../image.lm2#L57671):**

```lm2
image\gpu\sokol\sg_draw(input_base_element input_num_elements input_num_instances)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29742)

Source: [sokol_gfx.h:6319](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6319)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_draw](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6319)


<a id="method-capi_51f83e33ee2361ae"></a>
## `sg_draw_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base_element` | `int` | Index of the first vertex or index-buffer element to draw. † |
| `num_elements` | `int` | Number of vertices or index-buffer elements to draw. † |
| `num_instances` | `int` | Number of instances to draw. † |
| `base_vertex` | `int` | Base-vertex offset applied to the indexed draw. † |
| `base_instance` | `int` | Starting instance index used by the draw. † |

```c
SOKOL_GFX_API_DECL void sg_draw_ex ( int base_element , int num_elements , int num_instances , int base_vertex , int base_instance )
```

**Native result:** `void`.

**Call shape [`sg_draw_ex`](../image.lm2#L57659):**

```lm2
image\gpu\sokol\sg_draw_ex(input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29757)

Source: [sokol_gfx.h:6320](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6320) · [sokol_gfx.h:6320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6320)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_draw_ex](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6320)


<a id="method-capi_9224b9376933d079"></a>
## `sg_draw_indirect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |
| `offset` | `int` | Byte offset of the command parameters in the indirect buffer. † |

```c
SOKOL_GFX_API_DECL void sg_draw_indirect ( sg_buffer buf , int offset )
```

**Native result:** `void`.

**Call shape [`sg_draw_indirect`](../image.lm2#L58520):**

```lm2
image\gpu\sokol\sg_draw_indirect(input_buf input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29772)

Source: [sokol_gfx.h:6321](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6321) · [sokol_gfx.h:6321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6321)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_draw_indirect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6321)


<a id="method-capi_0f85543de587714e"></a>
## `sg_enable_stats`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_enable_stats ( void )
```

frame and total stats

**Native result:** `void`.

**Call shape [`sg_enable_stats`](../image.lm2#L59448):**

```lm2
image\gpu\sokol\sg_enable_stats()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30129)

Source: [sokol_gfx.h:6422](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6422) · [sokol_gfx.h:6423](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6423)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_enable_stats](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6423)


<a id="method-capi_5820b1e798b883c5"></a>
## `sg_end_pass`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_end_pass ( void )
```

**Native result:** `void`.

**Call shape [`sg_end_pass`](../image.lm2#L59453):**

```lm2
image\gpu\sokol\sg_end_pass()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:29843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29843)

Source: [sokol_gfx.h:6324](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6324)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_end_pass](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6324)


<a id="method-capi_d956ef303da6b892"></a>
## `sg_fail_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_fail_buffer ( sg_buffer buf )
```

**Native result:** `void`.

**Call shape [`sg_fail_buffer`](../image.lm2#L60513):**

```lm2
image\gpu\sokol\sg_fail_buffer(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29215)

Source: [sokol_gfx.h:6415](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6415)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_fail_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6415)


<a id="method-capi_1b26ca9499806324"></a>
## `sg_fail_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_fail_image ( sg_image img )
```

**Native result:** `void`.

**Call shape [`sg_fail_image`](../image.lm2#L60880):**

```lm2
image\gpu\sokol\sg_fail_image(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29228)

Source: [sokol_gfx.h:6416](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6416)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_fail_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6416)


<a id="method-capi_2d100f4f909997ac"></a>
## `sg_fail_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_fail_pipeline ( sg_pipeline pip )
```

**Native result:** `void`.

**Call shape [`sg_fail_pipeline`](../image.lm2#L61091):**

```lm2
image\gpu\sokol\sg_fail_pipeline(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29267)

Source: [sokol_gfx.h:6419](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6419)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_fail_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6419)


<a id="method-capi_c8deac8957defbb8"></a>
## `sg_fail_sampler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_fail_sampler ( sg_sampler smp )
```

**Native result:** `void`.

**Call shape [`sg_fail_sampler`](../image.lm2#L61252):**

```lm2
image\gpu\sokol\sg_fail_sampler(input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29241)

Source: [sokol_gfx.h:6417](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6417)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_fail_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6417)


<a id="method-capi_28c9d4493e8c0fb7"></a>
## `sg_fail_shader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_fail_shader ( sg_shader shd )
```

**Native result:** `void`.

**Call shape [`sg_fail_shader`](../image.lm2#L61373):**

```lm2
image\gpu\sokol\sg_fail_shader(input_shd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29254)

Source: [sokol_gfx.h:6418](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6418)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_fail_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6418)


<a id="method-capi_c95080c32278c875"></a>
## `sg_fail_view`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

```c
SOKOL_GFX_API_DECL void sg_fail_view ( sg_view view )
```

**Native result:** `void`.

**Call shape [`sg_fail_view`](../image.lm2#L61561):**

```lm2
image\gpu\sokol\sg_fail_view(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29280)

Source: [sokol_gfx.h:6420](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6420)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_fail_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6420)


<a id="method-capi_40c4068eba976987"></a>
## `sg_gl_query_buffer_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_gl_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_gl_buffer_info sg_gl_query_buffer_info ( sg_buffer buf )
```

GL: get internal buffer resource objects

**Native result:** `sg_gl_buffer_info`.

**Call shape [`sg_gl_query_buffer_info`](../image.lm2#L60455):**

```lm2
image\gpu\sokol\sg_gl_query_buffer_info(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30937)

Source: [sokol_gfx.h:6605](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6605) · [sokol_gfx.h:6606](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6606)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_gl_query_buffer_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6606)


<a id="method-capi_7638835bd159df24"></a>
## `sg_gl_query_image_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_gl_image_info`.

```c
SOKOL_GFX_API_DECL sg_gl_image_info sg_gl_query_image_info ( sg_image img )
```

GL: get internal image resource objects

**Native result:** `sg_gl_image_info`.

**Call shape [`sg_gl_query_image_info`](../image.lm2#L60788):**

```lm2
image\gpu\sokol\sg_gl_query_image_info(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30954)

Source: [sokol_gfx.h:6607](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6607) · [sokol_gfx.h:6608](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6608)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_gl_query_image_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6608)


<a id="method-capi_7f8b0113b465c04b"></a>
## `sg_gl_query_sampler_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

**LMX result type:** `sg_gl_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_gl_sampler_info sg_gl_query_sampler_info ( sg_sampler smp )
```

GL: get internal sampler resource objects

**Native result:** `sg_gl_sampler_info`.

**Call shape [`sg_gl_query_sampler_info`](../image.lm2#L61187):**

```lm2
image\gpu\sokol\sg_gl_query_sampler_info(input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30972)

Source: [sokol_gfx.h:6609](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6609) · [sokol_gfx.h:6610](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6610)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_gl_query_sampler_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6610)


<a id="method-capi_3788fdb4396a0267"></a>
## `sg_gl_query_shader_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

**LMX result type:** `sg_gl_shader_info`.

```c
SOKOL_GFX_API_DECL sg_gl_shader_info sg_gl_query_shader_info ( sg_shader shd )
```

GL: get internal shader resource objects

**Native result:** `sg_gl_shader_info`.

**Call shape [`sg_gl_query_shader_info`](../image.lm2#L61308):**

```lm2
image\gpu\sokol\sg_gl_query_shader_info(input_shd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30986)

Source: [sokol_gfx.h:6611](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6611) · [sokol_gfx.h:6612](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6612)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_gl_query_shader_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6612)


<a id="method-capi_e8b895ded74f4817"></a>
## `sg_gl_query_view_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_gl_view_info`.

```c
SOKOL_GFX_API_DECL sg_gl_view_info sg_gl_query_view_info ( sg_view view )
```

GL: get internal view resource objects

**Native result:** `sg_gl_view_info`.

**Call shape [`sg_gl_query_view_info`](../image.lm2#L61488):**

```lm2
image\gpu\sokol\sg_gl_query_view_info(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:31000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-31000)

Source: [sokol_gfx.h:6613](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6613) · [sokol_gfx.h:6614](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6614)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_gl_query_view_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6614)


<a id="method-capi_7d6d9d0b4b33f8b5"></a>
## `sg_init_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |
| `desc` | `@const_sg_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_buffer ( sg_buffer buf , const sg_buffer_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_buffer`](../image.lm2#L58531):**

```lm2
image\gpu\sokol\sg_init_buffer(input_buf input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29035)

Source: [sokol_gfx.h:6403](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6403)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_init_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6403)


<a id="method-capi_bf8bf5c38ced686b"></a>
## `sg_init_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |
| `desc` | `@const_sg_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_image ( sg_image img , const sg_image_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_image`](../image.lm2#L58542):**

```lm2
image\gpu\sokol\sg_init_image(input_img input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29051)

Source: [sokol_gfx.h:6404](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6404)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_init_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6404)


<a id="method-capi_c0710656402da259"></a>
## `sg_init_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |
| `desc` | `@const_sg_pipeline_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_pipeline ( sg_pipeline pip , const sg_pipeline_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_pipeline`](../image.lm2#L58553):**

```lm2
image\gpu\sokol\sg_init_pipeline(input_pip input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29099)

Source: [sokol_gfx.h:6407](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6407)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_init_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6407)


<a id="method-capi_acf346912ad5c88d"></a>
## `sg_init_sampler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smg` | `sg_sampler` | Texture-sampling state resource handle. † |
| `desc` | `@const_sg_sampler_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_sampler ( sg_sampler smg , const sg_sampler_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_sampler`](../image.lm2#L58594):**

```lm2
image\gpu\sokol\sg_init_sampler(input_smg input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29067)

Source: [sokol_gfx.h:6405](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6405)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_init_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6405)


<a id="method-capi_37749d756578ae63"></a>
## `sg_init_shader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |
| `desc` | `@const_sg_shader_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_shader ( sg_shader shd , const sg_shader_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_shader`](../image.lm2#L58605):**

```lm2
image\gpu\sokol\sg_init_shader(input_shd input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29083)

Source: [sokol_gfx.h:6406](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6406)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_init_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6406)


<a id="method-capi_500ff17eb1bddbbf"></a>
## `sg_init_view`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |
| `desc` | `@const_sg_view_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_view ( sg_view view , const sg_view_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_view`](../image.lm2#L58616):**

```lm2
image\gpu\sokol\sg_init_view(input_view input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29115)

Source: [sokol_gfx.h:6408](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6408)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_init_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6408)


<a id="method-capi_fc707a7d40365aa3"></a>
## `sg_install_trace_hooks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `trace_hooks` | `@const_sg_trace_hooks` | Callbacks observing graphics API operations for tracing. † |

**LMX result type:** `sg_trace_hooks`.

```c
SOKOL_GFX_API_DECL sg_trace_hooks sg_install_trace_hooks ( const sg_trace_hooks * trace_hooks )
```

**Native result:** `sg_trace_hooks`.

**Call shape [`sg_install_trace_hooks`](../image.lm2#L59891):**

```lm2
image\gpu\sokol\sg_install_trace_hooks(input_trace_hooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:28901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28901)

Source: [sokol_gfx.h:6290](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6290) · [sokol_gfx.h:6290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6290)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_install_trace_hooks](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6290)


<a id="method-capi_5ba9f62d7d2ec7ef"></a>
## `sg_isvalid`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_isvalid ( void )
```

**Native result:** `bool`.

**Call shape [`sg_isvalid`](../image.lm2#L59054):**

```lm2
image\gpu\sokol\sg_isvalid()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28818)

Source: [sokol_gfx.h:6288](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6288)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_isvalid](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6288)


<a id="method-capi_0c6947c205901ea5"></a>
## `sg_make_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_buffer`.

```c
SOKOL_GFX_API_DECL sg_buffer sg_make_buffer ( const sg_buffer_desc * desc )
```

resource creation and destruction

**Native result:** `sg_buffer`.

**Call shape [`sg_make_buffer`](../image.lm2#L59738):**

```lm2
image\gpu\sokol\sg_make_buffer(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29335)

Source: [sokol_gfx.h:6296](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6296) · [sokol_gfx.h:6297](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6297)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_make_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6297)


<a id="method-capi_63b3246c7935454a"></a>
## `sg_make_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |
| `a` | `uint8_t` | Color component or packed color value used for drawing. † |

**LMX result type:** `sg_color`.

```c
inline sg_color sg_make_color ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `sg_color`.

**Call shape [`sg_make_color`](../image.lm2#L61914):**

```lm2
image\gpu\sokol\sg_make_color(input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_color.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1043)

Source: [sokol_color.h:1043](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L1043)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_847faeaf4c70010c"></a>
## `sg_make_color_1i`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba` | `uint32_t` | Color component or packed color value used for drawing. † |

**LMX result type:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_make_color_1i ( uint32_t rgba )
```

**Native result:** `sg_color`.

**Call shape [`sg_make_color_1i`](../image.lm2#L61798):**

```lm2
image\gpu\sokol\sg_make_color_1i(input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_color.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1105)

Source: [sokol_color.h:156](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L156)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_17b988bbf92b4c34"></a>
## `sg_make_color_4b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |
| `a` | `uint8_t` | Color component or packed color value used for drawing. † |

**LMX result type:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_make_color_4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `sg_color`.

**Call shape [`sg_make_color_4b`](../image.lm2#L61922):**

```lm2
image\gpu\sokol\sg_make_color_4b(input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_color.h:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1096)

Source: [sokol_color.h:155](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L155)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_cce7d56c35ad349b"></a>
## `sg_make_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_image`.

```c
SOKOL_GFX_API_DECL sg_image sg_make_image ( const sg_image_desc * desc )
```

**Native result:** `sg_image`.

**Call shape [`sg_make_image`](../image.lm2#L59795):**

```lm2
image\gpu\sokol\sg_make_image(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29350)

Source: [sokol_gfx.h:6298](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6298)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_make_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6298)


<a id="method-capi_b63352b3c89bbde6"></a>
## `sg_make_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_pipeline_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_pipeline`.

```c
SOKOL_GFX_API_DECL sg_pipeline sg_make_pipeline ( const sg_pipeline_desc * desc )
```

**Native result:** `sg_pipeline`.

**Call shape [`sg_make_pipeline`](../image.lm2#L59824):**

```lm2
image\gpu\sokol\sg_make_pipeline(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29395)

Source: [sokol_gfx.h:6301](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6301)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_make_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6301)


<a id="method-capi_cbc97fa46b0773bf"></a>
## `sg_make_sampler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_sampler_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_sampler`.

```c
SOKOL_GFX_API_DECL sg_sampler sg_make_sampler ( const sg_sampler_desc * desc )
```

**Native result:** `sg_sampler`.

**Call shape [`sg_make_sampler`](../image.lm2#L59853):**

```lm2
image\gpu\sokol\sg_make_sampler(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29365)

Source: [sokol_gfx.h:6299](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6299)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_make_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6299)


<a id="method-capi_85ba67e1db2b469a"></a>
## `sg_make_shader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_shader_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_shader`.

```c
SOKOL_GFX_API_DECL sg_shader sg_make_shader ( const sg_shader_desc * desc )
```

**Native result:** `sg_shader`.

**Call shape [`sg_make_shader`](../image.lm2#L59872):**

```lm2
image\gpu\sokol\sg_make_shader(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29380)

Source: [sokol_gfx.h:6300](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6300)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_make_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6300)


<a id="method-capi_c9ca93e6bdaa04fd"></a>
## `sg_make_view`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_view_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_view`.

```c
SOKOL_GFX_API_DECL sg_view sg_make_view ( const sg_view_desc * desc )
```

**Native result:** `sg_view`.

**Call shape [`sg_make_view`](../image.lm2#L59901):**

```lm2
image\gpu\sokol\sg_make_view(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29410)

Source: [sokol_gfx.h:6302](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6302)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_make_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6302)


<a id="method-capi_d13017f1192edad6"></a>
## `sg_mtl_command_queue`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_command_queue ( void )
```

Metal: return __bridge-casted MTLCommandQueue

**Native result:** `const void *`.

**Call shape [`sg_mtl_command_queue`](../image.lm2#L58840):**

```lm2
image\gpu\sokol\sg_mtl_command_queue()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30696)

Source: [sokol_gfx.h:6569](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6569) · [sokol_gfx.h:6570](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6570)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_mtl_command_queue](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6570)


<a id="method-capi_53d1e166447e156b"></a>
## `sg_mtl_compute_command_encoder`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_compute_command_encoder ( void )
```

Metal: return __bridge-casted MTLComputeCommandEncoder when inside compute pass (otherwise zero)

**Native result:** `const void *`.

**Call shape [`sg_mtl_compute_command_encoder`](../image.lm2#L58846):**

```lm2
image\gpu\sokol\sg_mtl_compute_command_encoder()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30684)

Source: [sokol_gfx.h:6567](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6567) · [sokol_gfx.h:6568](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6568)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_mtl_compute_command_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6568)


<a id="method-capi_e6ce67faa7eef5dc"></a>
## `sg_mtl_device`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_device ( void )
```

Metal: return __bridge-casted MTLDevice

**Native result:** `const void *`.

**Call shape [`sg_mtl_device`](../image.lm2#L58852):**

```lm2
image\gpu\sokol\sg_mtl_device()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30660)

Source: [sokol_gfx.h:6563](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6563) · [sokol_gfx.h:6564](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6564)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_mtl_device](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6564)


<a id="method-capi_922b23adc829ee28"></a>
## `sg_mtl_query_buffer_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_mtl_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_buffer_info sg_mtl_query_buffer_info ( sg_buffer buf )
```

Metal: get internal __bridge-casted buffer resource objects

**Native result:** `sg_mtl_buffer_info`.

**Call shape [`sg_mtl_query_buffer_info`](../image.lm2#L60465):**

```lm2
image\gpu\sokol\sg_mtl_query_buffer_info(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30708)

Source: [sokol_gfx.h:6571](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6571) · [sokol_gfx.h:6572](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6572)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_mtl_query_buffer_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6572)


<a id="method-capi_62c87473198c2377"></a>
## `sg_mtl_query_image_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_mtl_image_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_image_info sg_mtl_query_image_info ( sg_image img )
```

Metal: get internal __bridge-casted image resource objects

**Native result:** `sg_mtl_image_info`.

**Call shape [`sg_mtl_query_image_info`](../image.lm2#L60834):**

```lm2
image\gpu\sokol\sg_mtl_query_image_info(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30727)

Source: [sokol_gfx.h:6573](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6573) · [sokol_gfx.h:6574](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6574)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_mtl_query_image_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6574)


<a id="method-capi_e28a815c982cbce9"></a>
## `sg_mtl_query_pipeline_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

**LMX result type:** `sg_mtl_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_pipeline_info sg_mtl_query_pipeline_info ( sg_pipeline pip )
```

Metal: get internal __bridge-casted pipeline resource objects

**Native result:** `sg_mtl_pipeline_info`.

**Call shape [`sg_mtl_query_pipeline_info`](../image.lm2#L61031):**

```lm2
image\gpu\sokol\sg_mtl_query_pipeline_info(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30791)

Source: [sokol_gfx.h:6579](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6579) · [sokol_gfx.h:6580](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6580)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_mtl_query_pipeline_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6580)


<a id="method-capi_162617a4eb23ea01"></a>
## `sg_mtl_query_sampler_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

**LMX result type:** `sg_mtl_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_sampler_info sg_mtl_query_sampler_info ( sg_sampler smp )
```

Metal: get internal __bridge-casted sampler resource objects

**Native result:** `sg_mtl_sampler_info`.

**Call shape [`sg_mtl_query_sampler_info`](../image.lm2#L61197):**

```lm2
image\gpu\sokol\sg_mtl_query_sampler_info(input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30746)

Source: [sokol_gfx.h:6575](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6575) · [sokol_gfx.h:6576](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6576)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_mtl_query_sampler_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6576)


<a id="method-capi_e6cf78e8b5912925"></a>
## `sg_mtl_query_shader_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

**LMX result type:** `sg_mtl_shader_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_shader_info sg_mtl_query_shader_info ( sg_shader shd )
```

Metal: get internal __bridge-casted shader resource objects

**Native result:** `sg_mtl_shader_info`.

**Call shape [`sg_mtl_query_shader_info`](../image.lm2#L61318):**

```lm2
image\gpu\sokol\sg_mtl_query_shader_info(input_shd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30762)

Source: [sokol_gfx.h:6577](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6577) · [sokol_gfx.h:6578](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6578)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_mtl_query_shader_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6578)


<a id="method-capi_25f96e04dc0d3def"></a>
## `sg_mtl_render_command_encoder`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_render_command_encoder ( void )
```

Metal: return __bridge-casted MTLRenderCommandEncoder when inside render pass (otherwise zero)

**Native result:** `const void *`.

**Call shape [`sg_mtl_render_command_encoder`](../image.lm2#L58858):**

```lm2
image\gpu\sokol\sg_mtl_render_command_encoder()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30672)

Source: [sokol_gfx.h:6565](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6565) · [sokol_gfx.h:6566](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6566)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_mtl_render_command_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6566)


<a id="method-capi_37265cdaeacc12d3"></a>
## `sg_pop_debug_group`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_pop_debug_group ( void )
```

**Native result:** `void`.

**Call shape [`sg_pop_debug_group`](../image.lm2#L59458):**

```lm2
image\gpu\sokol\sg_pop_debug_group()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30113)

Source: [sokol_gfx.h:6292](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6292)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_pop_debug_group](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6292)


<a id="method-capi_553395a61496c229"></a>
## `sg_push_debug_group`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | Label of the graphics debug group. † |

```c
SOKOL_GFX_API_DECL void sg_push_debug_group ( const char * name )
```

**Native result:** `void`.

**Call shape [`sg_push_debug_group`](../image.lm2#L56672):**

```lm2
image\gpu\sokol\sg_push_debug_group(input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30106)

Source: [sokol_gfx.h:6291](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6291) · [sokol_gfx.h:6291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6291)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_push_debug_group](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6291)


<a id="method-capi_96ebffc685c00a9b"></a>
## `sg_query_backend`

### Arguments

No arguments.

**LMX result type:** `sg_backend`.

```c
SOKOL_GFX_API_DECL sg_backend sg_query_backend ( void )
```

**Native result:** `sg_backend`.

**Call shape [`sg_query_backend`](../image.lm2#L59199):**

```lm2
image\gpu\sokol\sg_query_backend()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28827)

Source: [sokol_gfx.h:6340](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6340)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_backend](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6340)


<a id="method-capi_6e6b2b4dbcd182d7"></a>
## `sg_query_buffer_defaults`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_buffer_desc`.

```c
SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_defaults ( const sg_buffer_desc * desc )
```

get resource creation desc struct with their default values replaced

**Native result:** `sg_buffer_desc`.

**Call shape [`sg_query_buffer_defaults`](../image.lm2#L59748):**

```lm2
image\gpu\sokol\sg_query_buffer_defaults(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30518)

Source: [sokol_gfx.h:6368](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6368) · [sokol_gfx.h:6369](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6369)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_buffer_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6369)


<a id="method-capi_fa304bbf38b053dd"></a>
## `sg_query_buffer_desc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_buffer_desc`.

```c
SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_desc ( sg_buffer buf )
```

get desc structs matching a specific resource (NOTE that not all creation attributes may be provided)

**Native result:** `sg_buffer_desc`.

**Call shape [`sg_query_buffer_desc`](../image.lm2#L60416):**

```lm2
image\gpu\sokol\sg_query_buffer_desc(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30229)

Source: [sokol_gfx.h:6361](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6361) · [sokol_gfx.h:6362](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6362)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_buffer_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6362)


<a id="method-capi_61da51dc43fb38d9"></a>
## `sg_query_buffer_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_buffer_info sg_query_buffer_info ( sg_buffer buf )
```

get runtime information about a resource

**Native result:** `sg_buffer_info`.

**Call shape [`sg_query_buffer_info`](../image.lm2#L60426):**

```lm2
image\gpu\sokol\sg_query_buffer_info(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30143)

Source: [sokol_gfx.h:6354](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6354) · [sokol_gfx.h:6355](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6355)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_buffer_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6355)


<a id="method-capi_5c8f02a8b41b6479"></a>
## `sg_query_buffer_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `size_t`.

```c
SOKOL_GFX_API_DECL size_t sg_query_buffer_size ( sg_buffer buf )
```

assorted query functions

**Native result:** `size_t`.

**Call shape [`sg_query_buffer_size`](../image.lm2#L60495):**

```lm2
image\gpu\sokol\sg_query_buffer_size(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30240)

Source: [sokol_gfx.h:6375](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6375) · [sokol_gfx.h:6376](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6376)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_buffer_size](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6376)


<a id="method-capi_4a9c4aa72e703ed4"></a>
## `sg_query_buffer_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_buffer_state ( sg_buffer buf )
```

get current state of a resource (INITIAL, ALLOC, VALID, FAILED, INVALID)

**Native result:** `sg_resource_state`.

**Call shape [`sg_query_buffer_state`](../image.lm2#L60475):**

```lm2
image\gpu\sokol\sg_query_buffer_state(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29293)

Source: [sokol_gfx.h:6347](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6347) · [sokol_gfx.h:6348](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6348)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_buffer_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6348)


<a id="method-capi_3fd68c8d618a2f18"></a>
## `sg_query_buffer_usage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_buffer_usage`.

```c
SOKOL_GFX_API_DECL sg_buffer_usage sg_query_buffer_usage ( sg_buffer buf )
```

**Native result:** `sg_buffer_usage`.

**Call shape [`sg_query_buffer_usage`](../image.lm2#L60435):**

```lm2
image\gpu\sokol\sg_query_buffer_usage(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30249)

Source: [sokol_gfx.h:6377](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6377)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_buffer_usage](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6377)


<a id="method-capi_9613dda770f3bdd6"></a>
## `sg_query_desc`

### Arguments

No arguments.

**LMX result type:** `sg_desc`.

```c
SOKOL_GFX_API_DECL sg_desc sg_query_desc ( void )
```

getting information

**Native result:** `sg_desc`.

**Call shape [`sg_query_desc`](../image.lm2#L59217):**

```lm2
image\gpu\sokol\sg_query_desc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28822)

Source: [sokol_gfx.h:6338](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6338) · [sokol_gfx.h:6339](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6339)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6339)


<a id="method-capi_913e3fbfef94c03a"></a>
## `sg_query_features`

### Arguments

No arguments.

**LMX result type:** `sg_features`.

```c
SOKOL_GFX_API_DECL sg_features sg_query_features ( void )
```

**Native result:** `sg_features`.

**Call shape [`sg_query_features`](../image.lm2#L59233):**

```lm2
image\gpu\sokol\sg_query_features()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28832)

Source: [sokol_gfx.h:6341](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6341)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_features](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6341)


<a id="method-capi_b951bb50119e04fe"></a>
## `sg_query_image_defaults`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_image_desc`.

```c
SOKOL_GFX_API_DECL sg_image_desc sg_query_image_defaults ( const sg_image_desc * desc )
```

**Native result:** `sg_image_desc`.

**Call shape [`sg_query_image_defaults`](../image.lm2#L59804):**

```lm2
image\gpu\sokol\sg_query_image_defaults(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30523)

Source: [sokol_gfx.h:6370](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6370)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6370)


<a id="method-capi_e4947bc504af194f"></a>
## `sg_query_image_desc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_image_desc`.

```c
SOKOL_GFX_API_DECL sg_image_desc sg_query_image_desc ( sg_image img )
```

**Native result:** `sg_image_desc`.

**Call shape [`sg_query_image_desc`](../image.lm2#L60797):**

```lm2
image\gpu\sokol\sg_query_image_desc(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30259)

Source: [sokol_gfx.h:6363](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6363)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6363)


<a id="method-capi_564f665e6e2ecc4a"></a>
## `sg_query_image_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_image_height ( sg_image img )
```

**Native result:** `int`.

**Call shape [`sg_query_image_height`](../image.lm2#L60748):**

```lm2
image\gpu\sokol\sg_query_image_height(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30294)

Source: [sokol_gfx.h:6380](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6380)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_height](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6380)


<a id="method-capi_21c6f9d19c389527"></a>
## `sg_query_image_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_image_info`.

```c
SOKOL_GFX_API_DECL sg_image_info sg_query_image_info ( sg_image img )
```

**Native result:** `sg_image_info`.

**Call shape [`sg_query_image_info`](../image.lm2#L60806):**

```lm2
image\gpu\sokol\sg_query_image_info(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30162)

Source: [sokol_gfx.h:6356](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6356)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6356)


<a id="method-capi_d1cebd2b262780ed"></a>
## `sg_query_image_num_mipmaps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_image_num_mipmaps ( sg_image img )
```

**Native result:** `int`.

**Call shape [`sg_query_image_num_mipmaps`](../image.lm2#L60753):**

```lm2
image\gpu\sokol\sg_query_image_num_mipmaps(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30312)

Source: [sokol_gfx.h:6382](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6382)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_num_mipmaps](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6382)


<a id="method-capi_933752c1400a4b03"></a>
## `sg_query_image_num_slices`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_image_num_slices ( sg_image img )
```

**Native result:** `int`.

**Call shape [`sg_query_image_num_slices`](../image.lm2#L60758):**

```lm2
image\gpu\sokol\sg_query_image_num_slices(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30303)

Source: [sokol_gfx.h:6381](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6381)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_num_slices](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6381)


<a id="method-capi_76696e2c84d4b194"></a>
## `sg_query_image_pixelformat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_pixel_format`.

```c
SOKOL_GFX_API_DECL sg_pixel_format sg_query_image_pixelformat ( sg_image img )
```

**Native result:** `sg_pixel_format`.

**Call shape [`sg_query_image_pixelformat`](../image.lm2#L60843):**

```lm2
image\gpu\sokol\sg_query_image_pixelformat(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30321)

Source: [sokol_gfx.h:6383](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6383)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_pixelformat](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6383)


<a id="method-capi_786b8c8ae07c9c6c"></a>
## `sg_query_image_sample_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_image_sample_count ( sg_image img )
```

**Native result:** `int`.

**Call shape [`sg_query_image_sample_count`](../image.lm2#L60763):**

```lm2
image\gpu\sokol\sg_query_image_sample_count(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30340)

Source: [sokol_gfx.h:6385](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6385)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_sample_count](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6385)


<a id="method-capi_065896f5dcd47084"></a>
## `sg_query_image_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_image_state ( sg_image img )
```

**Native result:** `sg_resource_state`.

**Call shape [`sg_query_image_state`](../image.lm2#L60852):**

```lm2
image\gpu\sokol\sg_query_image_state(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29300)

Source: [sokol_gfx.h:6349](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6349)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6349)


<a id="method-capi_9d6bc21efdc59f13"></a>
## `sg_query_image_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_image_type`.

```c
SOKOL_GFX_API_DECL sg_image_type sg_query_image_type ( sg_image img )
```

**Native result:** `sg_image_type`.

**Call shape [`sg_query_image_type`](../image.lm2#L60815):**

```lm2
image\gpu\sokol\sg_query_image_type(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30276)

Source: [sokol_gfx.h:6378](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6378)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_type](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6378)


<a id="method-capi_c0bed83970093b06"></a>
## `sg_query_image_usage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_image_usage`.

```c
SOKOL_GFX_API_DECL sg_image_usage sg_query_image_usage ( sg_image img )
```

**Native result:** `sg_image_usage`.

**Call shape [`sg_query_image_usage`](../image.lm2#L60824):**

```lm2
image\gpu\sokol\sg_query_image_usage(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30330)

Source: [sokol_gfx.h:6384](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6384)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_usage](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6384)


<a id="method-capi_31409ce0de6bd272"></a>
## `sg_query_image_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_image_width ( sg_image img )
```

**Native result:** `int`.

**Call shape [`sg_query_image_width`](../image.lm2#L60768):**

```lm2
image\gpu\sokol\sg_query_image_width(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30285)

Source: [sokol_gfx.h:6379](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6379)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_image_width](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6379)


<a id="method-capi_9bc61ae1ed089dff"></a>
## `sg_query_limits`

### Arguments

No arguments.

**LMX result type:** `sg_limits`.

```c
SOKOL_GFX_API_DECL sg_limits sg_query_limits ( void )
```

**Native result:** `sg_limits`.

**Call shape [`sg_query_limits`](../image.lm2#L59249):**

```lm2
image\gpu\sokol\sg_query_limits()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28837)

Source: [sokol_gfx.h:6342](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6342)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_limits](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6342)


<a id="method-capi_061c11473983e06d"></a>
## `sg_query_pass_state`

### Arguments

No arguments.

**LMX result type:** `sg_pass_state`.

```c
SOKOL_GFX_API_DECL sg_pass_state sg_query_pass_state ( void )
```

**Native result:** `sg_pass_state`.

**Call shape [`sg_query_pass_state`](../image.lm2#L59257):**

```lm2
image\gpu\sokol\sg_query_pass_state()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28879)

Source: [sokol_gfx.h:6346](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6346)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_pass_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6346)


<a id="method-capi_f2371f69f8d7835c"></a>
## `sg_query_pipeline_defaults`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_pipeline_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_pipeline_desc`.

```c
SOKOL_GFX_API_DECL sg_pipeline_desc sg_query_pipeline_defaults ( const sg_pipeline_desc * desc )
```

**Native result:** `sg_pipeline_desc`.

**Call shape [`sg_query_pipeline_defaults`](../image.lm2#L59833):**

```lm2
image\gpu\sokol\sg_query_pipeline_defaults(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30538)

Source: [sokol_gfx.h:6373](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6373)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_pipeline_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6373)


<a id="method-capi_d8f6a556e966b528"></a>
## `sg_query_pipeline_desc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

**LMX result type:** `sg_pipeline_desc`.

```c
SOKOL_GFX_API_DECL sg_pipeline_desc sg_query_pipeline_desc ( sg_pipeline pip )
```

**Native result:** `sg_pipeline_desc`.

**Call shape [`sg_query_pipeline_desc`](../image.lm2#L61040):**

```lm2
image\gpu\sokol\sg_query_pipeline_desc(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30449)

Source: [sokol_gfx.h:6366](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6366)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_pipeline_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6366)


<a id="method-capi_900be839f7954ef4"></a>
## `sg_query_pipeline_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

**LMX result type:** `sg_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_pipeline_info sg_query_pipeline_info ( sg_pipeline pip )
```

**Native result:** `sg_pipeline_info`.

**Call shape [`sg_query_pipeline_info`](../image.lm2#L61049):**

```lm2
image\gpu\sokol\sg_query_pipeline_info(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30205)

Source: [sokol_gfx.h:6359](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6359)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_pipeline_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6359)


<a id="method-capi_eeb94ad81af68dff"></a>
## `sg_query_pipeline_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

**LMX result type:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_pipeline_state ( sg_pipeline pip )
```

**Native result:** `sg_resource_state`.

**Call shape [`sg_query_pipeline_state`](../image.lm2#L61058):**

```lm2
image\gpu\sokol\sg_query_pipeline_state(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29321)

Source: [sokol_gfx.h:6352](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6352)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_pipeline_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6352)


<a id="method-capi_fcd263ed2a9fb8d1"></a>
## `sg_query_pixelformat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `sg_pixel_format` | Pixel format whose storage requirements or capabilities are queried. † |

**LMX result type:** `sg_pixelformat_info`.

```c
SOKOL_GFX_API_DECL sg_pixelformat_info sg_query_pixelformat ( sg_pixel_format fmt )
```

**Native result:** `sg_pixelformat_info`.

**Call shape [`sg_query_pixelformat`](../image.lm2#L61136):**

```lm2
image\gpu\sokol\sg_query_pixelformat(input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:28842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28842)

Source: [sokol_gfx.h:6343](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6343) · [sokol_gfx.h:6343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6343)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_pixelformat](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6343)


<a id="method-capi_7c32289d09b49221"></a>
## `sg_query_row_pitch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `sg_pixel_format` | Pixel format whose storage requirements or capabilities are queried. † |
| `width` | `int` | Image width used to calculate storage requirements. † |
| `row_align_bytes` | `int` | Required alignment of each pixel row in bytes. † |

**LMX result type:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_row_pitch ( sg_pixel_format fmt , int width , int row_align_bytes )
```

**Native result:** `int`.

**Call shape [`sg_query_row_pitch`](../image.lm2#L58567):**

```lm2
image\gpu\sokol\sg_query_row_pitch(input_fmt input_width input_row_align_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:28863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28863)

Source: [sokol_gfx.h:6344](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6344) · [sokol_gfx.h:6344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6344)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_row_pitch](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6344)


<a id="method-capi_c997d99414742128"></a>
## `sg_query_sampler_defaults`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_sampler_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_sampler_desc`.

```c
SOKOL_GFX_API_DECL sg_sampler_desc sg_query_sampler_defaults ( const sg_sampler_desc * desc )
```

**Native result:** `sg_sampler_desc`.

**Call shape [`sg_query_sampler_defaults`](../image.lm2#L59862):**

```lm2
image\gpu\sokol\sg_query_sampler_defaults(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30528)

Source: [sokol_gfx.h:6371](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6371)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_sampler_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6371)


<a id="method-capi_2abd81d11c132762"></a>
## `sg_query_sampler_desc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

**LMX result type:** `sg_sampler_desc`.

```c
SOKOL_GFX_API_DECL sg_sampler_desc sg_query_sampler_desc ( sg_sampler smp )
```

**Native result:** `sg_sampler_desc`.

**Call shape [`sg_query_sampler_desc`](../image.lm2#L61215):**

```lm2
image\gpu\sokol\sg_query_sampler_desc(input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30381)

Source: [sokol_gfx.h:6364](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6364)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_sampler_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6364)


<a id="method-capi_f2ef24c365f1d6a2"></a>
## `sg_query_sampler_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

**LMX result type:** `sg_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_sampler_info sg_query_sampler_info ( sg_sampler smp )
```

**Native result:** `sg_sampler_info`.

**Call shape [`sg_query_sampler_info`](../image.lm2#L61224):**

```lm2
image\gpu\sokol\sg_query_sampler_info(input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30181)

Source: [sokol_gfx.h:6357](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6357)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_sampler_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6357)


<a id="method-capi_80338e7d46326010"></a>
## `sg_query_sampler_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

**LMX result type:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_sampler_state ( sg_sampler smp )
```

**Native result:** `sg_resource_state`.

**Call shape [`sg_query_sampler_state`](../image.lm2#L61206):**

```lm2
image\gpu\sokol\sg_query_sampler_state(input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29307)

Source: [sokol_gfx.h:6350](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6350)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_sampler_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6350)


<a id="method-capi_76f367949bbaf742"></a>
## `sg_query_shader_defaults`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_shader_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_shader_desc`.

```c
SOKOL_GFX_API_DECL sg_shader_desc sg_query_shader_defaults ( const sg_shader_desc * desc )
```

**Native result:** `sg_shader_desc`.

**Call shape [`sg_query_shader_defaults`](../image.lm2#L59881):**

```lm2
image\gpu\sokol\sg_query_shader_defaults(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30533)

Source: [sokol_gfx.h:6372](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6372)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_shader_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6372)


<a id="method-capi_d0fff3c59ed04ae2"></a>
## `sg_query_shader_desc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

**LMX result type:** `sg_shader_desc`.

```c
SOKOL_GFX_API_DECL sg_shader_desc sg_query_shader_desc ( sg_shader shd )
```

**Native result:** `sg_shader_desc`.

**Call shape [`sg_query_shader_desc`](../image.lm2#L61336):**

```lm2
image\gpu\sokol\sg_query_shader_desc(input_shd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30401)

Source: [sokol_gfx.h:6365](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6365)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_shader_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6365)


<a id="method-capi_3a41ca370044b6e0"></a>
## `sg_query_shader_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

**LMX result type:** `sg_shader_info`.

```c
SOKOL_GFX_API_DECL sg_shader_info sg_query_shader_info ( sg_shader shd )
```

**Native result:** `sg_shader_info`.

**Call shape [`sg_query_shader_info`](../image.lm2#L61345):**

```lm2
image\gpu\sokol\sg_query_shader_info(input_shd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30193)

Source: [sokol_gfx.h:6358](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6358)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_shader_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6358)


<a id="method-capi_d7f5a8a008c9a185"></a>
## `sg_query_shader_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

**LMX result type:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_shader_state ( sg_shader shd )
```

**Native result:** `sg_resource_state`.

**Call shape [`sg_query_shader_state`](../image.lm2#L61327):**

```lm2
image\gpu\sokol\sg_query_shader_state(input_shd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29314)

Source: [sokol_gfx.h:6351](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6351)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_shader_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6351)


<a id="method-capi_eb5a4dfea3f81055"></a>
## `sg_query_stats`

### Arguments

No arguments.

**LMX result type:** `sg_stats`.

```c
SOKOL_GFX_API_DECL sg_stats sg_query_stats ( void )
```

**Native result:** `sg_stats`.

**Call shape [`sg_query_stats`](../image.lm2#L59289):**

```lm2
image\gpu\sokol\sg_query_stats()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28890)

Source: [sokol_gfx.h:6426](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6426)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_stats](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6426)


<a id="method-capi_bcce3b9a755db941"></a>
## `sg_query_surface_pitch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `sg_pixel_format` | Pixel format whose storage requirements or capabilities are queried. † |
| `width` | `int` | Image width used to calculate storage requirements. † |
| `height` | `int` | Image height used to calculate storage requirements. † |
| `row_align_bytes` | `int` | Required alignment of each pixel row in bytes. † |

**LMX result type:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_surface_pitch ( sg_pixel_format fmt , int width , int height , int row_align_bytes )
```

**Native result:** `int`.

**Call shape [`sg_query_surface_pitch`](../image.lm2#L58583):**

```lm2
image\gpu\sokol\sg_query_surface_pitch(input_fmt input_width input_height input_row_align_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:28871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28871)

Source: [sokol_gfx.h:6345](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6345) · [sokol_gfx.h:6345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6345)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_surface_pitch](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6345)


<a id="method-capi_2821b2e6acdc58e6"></a>
## `sg_query_view_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_buffer`.

```c
SOKOL_GFX_API_DECL sg_buffer sg_query_view_buffer ( sg_view view )
```

**Native result:** `sg_buffer`.

**Call shape [`sg_query_view_buffer`](../image.lm2#L61468):**

```lm2
image\gpu\sokol\sg_query_view_buffer(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30371)

Source: [sokol_gfx.h:6388](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6388)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_view_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6388)


<a id="method-capi_8104266ae14e5ce7"></a>
## `sg_query_view_defaults`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_view_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_view_desc`.

```c
SOKOL_GFX_API_DECL sg_view_desc sg_query_view_defaults ( const sg_view_desc * desc )
```

**Native result:** `sg_view_desc`.

**Call shape [`sg_query_view_defaults`](../image.lm2#L59910):**

```lm2
image\gpu\sokol\sg_query_view_defaults(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30543)

Source: [sokol_gfx.h:6374](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6374)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_view_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6374)


<a id="method-capi_354565194343c7fb"></a>
## `sg_query_view_desc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_view_desc`.

```c
SOKOL_GFX_API_DECL sg_view_desc sg_query_view_desc ( sg_view view )
```

**Native result:** `sg_view_desc`.

**Call shape [`sg_query_view_desc`](../image.lm2#L61515):**

```lm2
image\gpu\sokol\sg_query_view_desc(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30474)

Source: [sokol_gfx.h:6367](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6367)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_view_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6367)


<a id="method-capi_f4f3db78824f8e54"></a>
## `sg_query_view_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_image`.

```c
SOKOL_GFX_API_DECL sg_image sg_query_view_image ( sg_view view )
```

**Native result:** `sg_image`.

**Call shape [`sg_query_view_image`](../image.lm2#L61497):**

```lm2
image\gpu\sokol\sg_query_view_image(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30360)

Source: [sokol_gfx.h:6387](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6387)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_view_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6387)


<a id="method-capi_b2bb3e0e7a6c446c"></a>
## `sg_query_view_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_view_info`.

```c
SOKOL_GFX_API_DECL sg_view_info sg_query_view_info ( sg_view view )
```

**Native result:** `sg_view_info`.

**Call shape [`sg_query_view_info`](../image.lm2#L61524):**

```lm2
image\gpu\sokol\sg_query_view_info(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30217)

Source: [sokol_gfx.h:6360](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6360)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_view_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6360)


<a id="method-capi_8b18b6daf69b9996"></a>
## `sg_query_view_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_view_state ( sg_view view )
```

**Native result:** `sg_resource_state`.

**Call shape [`sg_query_view_state`](../image.lm2#L61506):**

```lm2
image\gpu\sokol\sg_query_view_state(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29328)

Source: [sokol_gfx.h:6353](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6353)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_view_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6353)


<a id="method-capi_6a915d035def106d"></a>
## `sg_query_view_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_view_type`.

```c
SOKOL_GFX_API_DECL sg_view_type sg_query_view_type ( sg_view view )
```

**Native result:** `sg_view_type`.

**Call shape [`sg_query_view_type`](../image.lm2#L61533):**

```lm2
image\gpu\sokol\sg_query_view_type(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30349)

Source: [sokol_gfx.h:6386](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6386)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_query_view_type](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6386)


<a id="method-capi_31aaf36b0a60203d"></a>
## `sg_remove_commit_listener`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `listener` | `sg_commit_listener` | Frame-commit listener callback and its associated user context. † |

**LMX result type:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_remove_commit_listener ( sg_commit_listener listener )
```

**Native result:** `bool`.

**Call shape [`sg_remove_commit_listener`](../image.lm2#L60588):**

```lm2
image\gpu\sokol\sg_remove_commit_listener(input_listener)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30124)

Source: [sokol_gfx.h:6294](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6294) · [sokol_gfx.h:6294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6294)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_remove_commit_listener](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6294)


<a id="method-capi_b34ef914245948fc"></a>
## `sg_reset_state_cache`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_reset_state_cache ( void )
```

**Native result:** `void`.

**Call shape [`sg_reset_state_cache`](../image.lm2#L59463):**

```lm2
image\gpu\sokol\sg_reset_state_cache()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:29868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29868)

Source: [sokol_gfx.h:6289](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6289)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_reset_state_cache](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6289)


<a id="method-capi_3e52d683cafc4b20"></a>
## `sg_seal_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_seal_buffer ( sg_buffer buf )
```

**Native result:** `void`.

**Call shape [`sg_seal_buffer`](../image.lm2#L60518):**

```lm2
image\gpu\sokol\sg_seal_buffer(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29972)

Source: [sokol_gfx.h:6332](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6332)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_seal_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6332)


<a id="method-capi_1f2fd7aa907fe1c5"></a>
## `sg_seal_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_seal_image ( sg_image img )
```

**Native result:** `void`.

**Call shape [`sg_seal_image`](../image.lm2#L60885):**

```lm2
image\gpu\sokol\sg_seal_image(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29987)

Source: [sokol_gfx.h:6333](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6333)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_seal_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6333)


<a id="method-capi_5ba4459c1b7e019e"></a>
## `sg_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_desc` | Graphics subsystem configuration, including resource limits, allocator, logger and backend environment. † |

```c
SOKOL_GFX_API_DECL void sg_setup ( const sg_desc * desc )
```

setup and misc functions

**Native result:** `void`.

**Call shape [`sg_setup`](../image.lm2#L59785):**

```lm2
image\gpu\sokol\sg_setup(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:28793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28793)

Source: [sokol_gfx.h:6285](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6285) · [sokol_gfx.h:6286](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6286) · [sokol_gfx.h:6286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6286)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_setup](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6286)


<a id="method-capi_09a464e7d00e3bb1"></a>
## `sg_shutdown`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`sg_shutdown`](../image.lm2#L59468):**

```lm2
image\gpu\sokol\sg_shutdown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:28809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28809)

Source: [sokol_gfx.h:6287](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6287)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_shutdown](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6287)


<a id="method-capi_51fd64087da44d49"></a>
## `sg_stats_enabled`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_stats_enabled ( void )
```

**Native result:** `bool`.

**Call shape [`sg_stats_enabled`](../image.lm2#L59059):**

```lm2
image\gpu\sokol\sg_stats_enabled()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30139)

Source: [sokol_gfx.h:6425](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6425)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_stats_enabled](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6425)


<a id="method-capi_3242ef4eec8c6ece"></a>
## `sg_uninit_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_buffer ( sg_buffer buf )
```

**Native result:** `void`.

**Call shape [`sg_uninit_buffer`](../image.lm2#L60523):**

```lm2
image\gpu\sokol\sg_uninit_buffer(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29131)

Source: [sokol_gfx.h:6409](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6409)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_uninit_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6409)


<a id="method-capi_55480fb33cc4b4a7"></a>
## `sg_uninit_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_image ( sg_image img )
```

**Native result:** `void`.

**Call shape [`sg_uninit_image`](../image.lm2#L60890):**

```lm2
image\gpu\sokol\sg_uninit_image(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29145)

Source: [sokol_gfx.h:6410](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6410)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_uninit_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6410)


<a id="method-capi_9dec7817e6c0bcc3"></a>
## `sg_uninit_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_pipeline ( sg_pipeline pip )
```

**Native result:** `void`.

**Call shape [`sg_uninit_pipeline`](../image.lm2#L61096):**

```lm2
image\gpu\sokol\sg_uninit_pipeline(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29187)

Source: [sokol_gfx.h:6413](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6413)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_uninit_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6413)


<a id="method-capi_bf5c4c73be54a675"></a>
## `sg_uninit_sampler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_sampler ( sg_sampler smp )
```

**Native result:** `void`.

**Call shape [`sg_uninit_sampler`](../image.lm2#L61257):**

```lm2
image\gpu\sokol\sg_uninit_sampler(input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29159)

Source: [sokol_gfx.h:6411](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6411)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_uninit_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6411)


<a id="method-capi_e33ca8d1e706e454"></a>
## `sg_uninit_shader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_shader ( sg_shader shd )
```

**Native result:** `void`.

**Call shape [`sg_uninit_shader`](../image.lm2#L61378):**

```lm2
image\gpu\sokol\sg_uninit_shader(input_shd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29173)

Source: [sokol_gfx.h:6412](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6412)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_uninit_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6412)


<a id="method-capi_b2fa4220d459b45c"></a>
## `sg_uninit_view`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_view ( sg_view view )
```

**Native result:** `void`.

**Call shape [`sg_uninit_view`](../image.lm2#L61566):**

```lm2
image\gpu\sokol\sg_uninit_view(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29201)

Source: [sokol_gfx.h:6414](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6414)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_uninit_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6414)


<a id="method-capi_522afd885b313bbe"></a>
## `sg_wgpu_command_encoder`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_command_encoder ( void )
```

WebGPU: return this frame's WGPUCommandEncoder

**Native result:** `const void *`.

**Call shape [`sg_wgpu_command_encoder`](../image.lm2#L58864):**

```lm2
image\gpu\sokol\sg_wgpu_command_encoder()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30826)

Source: [sokol_gfx.h:6586](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6586) · [sokol_gfx.h:6587](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6587)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_command_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6587)


<a id="method-capi_b441dc324649bf94"></a>
## `sg_wgpu_compute_pass_encoder`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_compute_pass_encoder ( void )
```

WebGPU: return WGPUComputePassEncoder of current pass (returns 0 when outside pass or in a render pass)

**Native result:** `const void *`.

**Call shape [`sg_wgpu_compute_pass_encoder`](../image.lm2#L58870):**

```lm2
image\gpu\sokol\sg_wgpu_compute_pass_encoder()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30842)

Source: [sokol_gfx.h:6590](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6590) · [sokol_gfx.h:6591](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6591)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_compute_pass_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6591)


<a id="method-capi_02db78be69e2179a"></a>
## `sg_wgpu_device`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_device ( void )
```

WebGPU: return WGPUDevice object

**Native result:** `const void *`.

**Call shape [`sg_wgpu_device`](../image.lm2#L58876):**

```lm2
image\gpu\sokol\sg_wgpu_device()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30810)

Source: [sokol_gfx.h:6582](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6582) · [sokol_gfx.h:6583](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6583)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_device](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6583)


<a id="method-capi_18305fb882b7ad49"></a>
## `sg_wgpu_query_buffer_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_wgpu_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_buffer_info sg_wgpu_query_buffer_info ( sg_buffer buf )
```

WebGPU: get internal buffer resource objects

**Native result:** `sg_wgpu_buffer_info`.

**Call shape [`sg_wgpu_query_buffer_info`](../image.lm2#L60485):**

```lm2
image\gpu\sokol\sg_wgpu_query_buffer_info(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30850)

Source: [sokol_gfx.h:6592](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6592) · [sokol_gfx.h:6593](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6593)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_query_buffer_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6593)


<a id="method-capi_4b55d9ca865250f0"></a>
## `sg_wgpu_query_image_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_wgpu_image_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_image_info sg_wgpu_query_image_info ( sg_image img )
```

WebGPU: get internal image resource objects

**Native result:** `sg_wgpu_image_info`.

**Call shape [`sg_wgpu_query_image_info`](../image.lm2#L60862):**

```lm2
image\gpu\sokol\sg_wgpu_query_image_info(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30864)

Source: [sokol_gfx.h:6594](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6594) · [sokol_gfx.h:6595](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6595)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_query_image_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6595)


<a id="method-capi_c0878d80c07b28f0"></a>
## `sg_wgpu_query_pipeline_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

**LMX result type:** `sg_wgpu_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_pipeline_info sg_wgpu_query_pipeline_info ( sg_pipeline pip )
```

WebGPU: get internal pipeline resource objects

**Native result:** `sg_wgpu_pipeline_info`.

**Call shape [`sg_wgpu_query_pipeline_info`](../image.lm2#L61068):**

```lm2
image\gpu\sokol\sg_wgpu_query_pipeline_info(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30908)

Source: [sokol_gfx.h:6600](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6600) · [sokol_gfx.h:6601](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6601)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_query_pipeline_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6601)


<a id="method-capi_3943318bf9880b17"></a>
## `sg_wgpu_query_sampler_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

**LMX result type:** `sg_wgpu_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_sampler_info sg_wgpu_query_sampler_info ( sg_sampler smp )
```

WebGPU: get internal sampler resource objects

**Native result:** `sg_wgpu_sampler_info`.

**Call shape [`sg_wgpu_query_sampler_info`](../image.lm2#L61234):**

```lm2
image\gpu\sokol\sg_wgpu_query_sampler_info(input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30878)

Source: [sokol_gfx.h:6596](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6596) · [sokol_gfx.h:6597](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6597)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_query_sampler_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6597)


<a id="method-capi_40f5fd03c87f1157"></a>
## `sg_wgpu_query_shader_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

**LMX result type:** `sg_wgpu_shader_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_shader_info sg_wgpu_query_shader_info ( sg_shader shd )
```

WebGPU: get internal shader resource objects

**Native result:** `sg_wgpu_shader_info`.

**Call shape [`sg_wgpu_query_shader_info`](../image.lm2#L61355):**

```lm2
image\gpu\sokol\sg_wgpu_query_shader_info(input_shd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30892)

Source: [sokol_gfx.h:6598](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6598) · [sokol_gfx.h:6599](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6599)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_query_shader_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6599)


<a id="method-capi_f0a3959dd25d13c2"></a>
## `sg_wgpu_query_view_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_wgpu_view_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_view_info sg_wgpu_query_view_info ( sg_view view )
```

WebGPU: get internal view resource objects

**Native result:** `sg_wgpu_view_info`.

**Call shape [`sg_wgpu_query_view_info`](../image.lm2#L61543):**

```lm2
image\gpu\sokol\sg_wgpu_query_view_info(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:30923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30923)

Source: [sokol_gfx.h:6602](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6602) · [sokol_gfx.h:6603](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6603)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_query_view_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6603)


<a id="method-capi_c0bac260a452ffbb"></a>
## `sg_wgpu_queue`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_queue ( void )
```

WebGPU: return WGPUQueue object

**Native result:** `const void *`.

**Call shape [`sg_wgpu_queue`](../image.lm2#L58882):**

```lm2
image\gpu\sokol\sg_wgpu_queue()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30818)

Source: [sokol_gfx.h:6584](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6584) · [sokol_gfx.h:6585](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6585)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_queue](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6585)


<a id="method-capi_a400a586145299da"></a>
## `sg_wgpu_render_pass_encoder`

### Arguments

No arguments.

**LMX result type:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_render_pass_encoder ( void )
```

WebGPU: return WGPURenderPassEncoder of current pass (returns 0 when outside pass or in a compute pass)

**Native result:** `const void *`.

**Call shape [`sg_wgpu_render_pass_encoder`](../image.lm2#L58888):**

```lm2
image\gpu\sokol\sg_wgpu_render_pass_encoder()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gfx.h:30834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30834)

Source: [sokol_gfx.h:6588](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6588) · [sokol_gfx.h:6589](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6589)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_render_pass_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6589)


<a id="method-capi_e4308525245de0b6"></a>
## `sg_write_buffer_transient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_write_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_write_buffer_transient ( const sg_write_buffer_desc * desc )
```

resource update functions (wip new resource update api)

**Native result:** `void`.

**Call shape [`sg_write_buffer_transient`](../image.lm2#L59920):**

```lm2
image\gpu\sokol\sg_write_buffer_transient(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29874)

Source: [sokol_gfx.h:6327](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6327) · [sokol_gfx.h:6328](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6328)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_write_buffer_transient](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6328)


<a id="method-capi_912dd8f212ea1ae3"></a>
## `sg_write_buffer_unsealed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_write_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_write_buffer_unsealed ( const sg_write_buffer_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_write_buffer_unsealed`](../image.lm2#L59925):**

```lm2
image\gpu\sokol\sg_write_buffer_unsealed(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29932)

Source: [sokol_gfx.h:6330](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6330)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_write_buffer_unsealed](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6330)


<a id="method-capi_3697aeb466c2e525"></a>
## `sg_write_image_transient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_write_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_write_image_transient ( const sg_write_image_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_write_image_transient`](../image.lm2#L59934):**

```lm2
image\gpu\sokol\sg_write_image_transient(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29903)

Source: [sokol_gfx.h:6329](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6329)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_write_image_transient](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6329)


<a id="method-capi_5682a9234617a733"></a>
## `sg_write_image_unsealed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_write_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_write_image_unsealed ( const sg_write_image_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_write_image_unsealed`](../image.lm2#L59939):**

```lm2
image\gpu\sokol\sg_write_image_unsealed(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gfx.h:29952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29952)

Source: [sokol_gfx.h:6331](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6331)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_write_image_unsealed](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6331)


<a id="method-capi_fb695e57fb81b6d4"></a>
## `sgl_begin_line_strip`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_line_strip ( void )
```

**Native result:** `void`.

**Call shape [`sgl_begin_line_strip`](../image.lm2#L59473):**

```lm2
image\gpu\sokol\sgl_begin_line_strip()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4006)

Source: [sokol_gl.h:909](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L909)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_line_strip](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L909)


<a id="method-capi_98db00389677cf27"></a>
## `sgl_begin_lines`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_lines ( void )
```

**Native result:** `void`.

**Call shape [`sgl_begin_lines`](../image.lm2#L59478):**

```lm2
image\gpu\sokol\sgl_begin_lines()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3996)

Source: [sokol_gl.h:908](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L908)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_lines](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L908)


<a id="method-capi_204c33df1aeea532"></a>
## `sgl_begin_points`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_points ( void )
```

define primitives, each begin/end is one draw command

**Native result:** `void`.

**Call shape [`sgl_begin_points`](../image.lm2#L59484):**

```lm2
image\gpu\sokol\sgl_begin_points()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3986)

Source: [sokol_gl.h:906](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L906) · [sokol_gl.h:907](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L907)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_points](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L907)


<a id="method-capi_14de6b79ade390bd"></a>
## `sgl_begin_quads`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_quads ( void )
```

**Native result:** `void`.

**Call shape [`sgl_begin_quads`](../image.lm2#L59489):**

```lm2
image\gpu\sokol\sgl_begin_quads()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4036)

Source: [sokol_gl.h:912](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L912)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_quads](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L912)


<a id="method-capi_6a7e834834804c21"></a>
## `sgl_begin_triangle_strip`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_triangle_strip ( void )
```

**Native result:** `void`.

**Call shape [`sgl_begin_triangle_strip`](../image.lm2#L59494):**

```lm2
image\gpu\sokol\sgl_begin_triangle_strip()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4026)

Source: [sokol_gl.h:911](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L911)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_triangle_strip](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L911)


<a id="method-capi_4677b5059928f731"></a>
## `sgl_begin_triangles`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_triangles ( void )
```

**Native result:** `void`.

**Call shape [`sgl_begin_triangles`](../image.lm2#L59499):**

```lm2
image\gpu\sokol\sgl_begin_triangles()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4016)

Source: [sokol_gl.h:910](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L910)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_begin_triangles](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L910)


<a id="method-capi_f47f52aeae8533b4"></a>
## `sgl_c1i`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba` | `uint32_t` | Packed RGBA color applied to the current or emitted vertex. † |

```c
SOKOL_GL_API_DECL void sgl_c1i ( uint32_t rgba )
```

**Native result:** `void`.

**Call shape [`sgl_c1i`](../image.lm2#L61811):**

```lm2
image\gpu\sokol\sgl_c1i(input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4153)

Source: [sokol_gl.h:903](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L903) · [sokol_gl.h:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L903)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_c1i](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L903)


<a id="method-capi_62abe40058fd790c"></a>
## `sgl_c3b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_c3b ( uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `void`.

**Call shape [`sgl_c3b`](../image.lm2#L61899):**

```lm2
image\gpu\sokol\sgl_c3b(input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4139)

Source: [sokol_gl.h:901](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L901)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_c3b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L901)


<a id="method-capi_7f47b2c9c7242c45"></a>
## `sgl_c3f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_c3f ( float r , float g , float b )
```

**Native result:** `void`.

**Call shape [`sgl_c3f`](../image.lm2#L57318):**

```lm2
image\gpu\sokol\sgl_c3f(input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4125)

Source: [sokol_gl.h:899](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L899)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_c3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L899)


<a id="method-capi_be05953a21f7e275"></a>
## `sgl_c4b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |
| `a` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_c4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Call shape [`sgl_c4b`](../image.lm2#L61959):**

```lm2
image\gpu\sokol\sgl_c4b(input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4146)

Source: [sokol_gl.h:902](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L902)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_c4b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L902)


<a id="method-capi_8118c21883364acc"></a>
## `sgl_c4f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |
| `a` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_c4f ( float r , float g , float b , float a )
```

**Native result:** `void`.

**Call shape [`sgl_c4f`](../image.lm2#L57356):**

```lm2
image\gpu\sokol\sgl_c4f(input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4132)

Source: [sokol_gl.h:900](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L900)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_c4f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L900)


<a id="method-capi_049504034cdcbdf7"></a>
## `sgl_context_draw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `sgl_context` | Immediate-mode graphics context and its queued drawing state. † |

```c
SOKOL_GL_API_DECL void sgl_context_draw ( sgl_context ctx )
```

**Native result:** `void`.

**Call shape [`sgl_context_draw`](../image.lm2#L61684):**

```lm2
image\gpu\sokol\sgl_context_draw(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4526)

Source: [sokol_gl.h:852](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L852)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_context_draw](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L852)


<a id="method-capi_6c02092d90a094f4"></a>
## `sgl_context_draw_layer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `sgl_context` | Immediate-mode graphics context and its queued drawing state. † |
| `layer_id` | `int` | Identifier of the drawing layer to select or render. † |

```c
SOKOL_GL_API_DECL void sgl_context_draw_layer ( sgl_context ctx , int layer_id )
```

**Native result:** `void`.

**Call shape [`sgl_context_draw_layer`](../image.lm2#L58638):**

```lm2
image\gpu\sokol\sgl_context_draw_layer(input_ctx input_layer_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4534)

Source: [sokol_gl.h:854](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L854) · [sokol_gl.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L854)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_context_draw_layer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L854)


<a id="method-capi_e63e39ccee0d5ee3"></a>
## `sgl_context_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `sgl_context` | Immediate-mode graphics context and its queued drawing state. † |

**LMX result type:** `sgl_error_t`.

```c
SOKOL_GL_API_DECL sgl_error_t sgl_context_error ( sgl_context ctx )
```

**Native result:** `sgl_error_t`.

**Call shape [`sgl_context_error`](../image.lm2#L61676):**

```lm2
image\gpu\sokol\sgl_context_error(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3719)

Source: [sokol_gl.h:837](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L837)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_context_error](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L837)


<a id="method-capi_25fb5c8f94cf28c3"></a>
## `sgl_context_make_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `sgl_context` | Immediate-mode graphics context and its queued drawing state. † |
| `desc` | `@const_sg_pipeline_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sgl_pipeline`.

```c
SOKOL_GL_API_DECL sgl_pipeline sgl_context_make_pipeline ( sgl_context ctx , const sg_pipeline_desc * desc )
```

**Native result:** `sgl_pipeline`.

**Call shape [`sgl_context_make_pipeline`](../image.lm2#L58650):**

```lm2
image\gpu\sokol\sgl_context_make_pipeline(input_ctx input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3806)

Source: [sokol_gl.h:858](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L858)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_context_make_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L858)


<a id="method-capi_1df259ab971c3aaa"></a>
## `sgl_default_context`

### Arguments

No arguments.

**LMX result type:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_default_context ( void )
```

**Native result:** `sgl_context`.

**Call shape [`sgl_default_context`](../image.lm2#L59313):**

```lm2
image\gpu\sokol\sgl_default_context()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3772)

Source: [sokol_gl.h:844](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L844)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_default_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L844)


<a id="method-capi_ff35791416f95e1d"></a>
## `sgl_defaults`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_defaults ( void )
```

render state functions

**Native result:** `void`.

**Call shape [`sgl_defaults`](../image.lm2#L59505):**

```lm2
image\gpu\sokol\sgl_defaults()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3870)

Source: [sokol_gl.h:861](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L861) · [sokol_gl.h:862](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L862)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L862)


<a id="method-capi_1b1e43f67d853d6d"></a>
## `sgl_deg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rad` | `float` | Angle in radians to convert to degrees. † |

**LMX result type:** `float`.

```c
SOKOL_GL_API_DECL float sgl_deg ( float rad )
```

**Native result:** `float`.

**Call shape [`sgl_deg`](../image.lm2#L57286):**

```lm2
image\gpu\sokol\sgl_deg(input_rad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3735)

Source: [sokol_gl.h:835](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L835) · [sokol_gl.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L835)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_deg](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L835)


<a id="method-capi_1b036cec16ffaf27"></a>
## `sgl_destroy_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `sgl_context` | Immediate-mode graphics context and its queued drawing state. † |

```c
SOKOL_GL_API_DECL void sgl_destroy_context ( sgl_context ctx )
```

**Native result:** `void`.

**Call shape [`sgl_destroy_context`](../image.lm2#L61689):**

```lm2
image\gpu\sokol\sgl_destroy_context(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3744)

Source: [sokol_gl.h:841](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L841)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_destroy_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L841)


<a id="method-capi_38ca8a850fa82d96"></a>
## `sgl_destroy_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sgl_pipeline` | Immediate-mode rendering pipeline handle. † |

```c
SOKOL_GL_API_DECL void sgl_destroy_pipeline ( sgl_pipeline pip )
```

**Native result:** `void`.

**Call shape [`sgl_destroy_pipeline`](../image.lm2#L61723):**

```lm2
image\gpu\sokol\sgl_destroy_pipeline(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3816)

Source: [sokol_gl.h:859](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L859) · [sokol_gl.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L859)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_destroy_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L859)


<a id="method-capi_79db40655edb8ff9"></a>
## `sgl_disable_texture`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_disable_texture ( void )
```

**Native result:** `void`.

**Call shape [`sgl_disable_texture`](../image.lm2#L59510):**

```lm2
image\gpu\sokol\sgl_disable_texture()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3957)

Source: [sokol_gl.h:868](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L868)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_disable_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L868)


<a id="method-capi_5048fe8a00160d67"></a>
## `sgl_draw`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_draw ( void )
```

draw recorded commands (call inside a sokol-gfx render pass)

**Native result:** `void`.

**Call shape [`sgl_draw`](../image.lm2#L59516):**

```lm2
image\gpu\sokol\sgl_draw()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4510)

Source: [sokol_gl.h:850](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L850) · [sokol_gl.h:851](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L851)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_draw](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L851)


<a id="method-capi_1a739532b9e0943e"></a>
## `sgl_draw_layer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer_id` | `int` | Identifier of the drawing layer to select or render. † |

```c
SOKOL_GL_API_DECL void sgl_draw_layer ( int layer_id )
```

**Native result:** `void`.

**Call shape [`sgl_draw_layer`](../image.lm2#L57731):**

```lm2
image\gpu\sokol\sgl_draw_layer(input_layer_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4518)

Source: [sokol_gl.h:853](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L853) · [sokol_gl.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L853)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_draw_layer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L853)


<a id="method-capi_4c60d2dc2d5237eb"></a>
## `sgl_enable_texture`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_enable_texture ( void )
```

**Native result:** `void`.

**Call shape [`sgl_enable_texture`](../image.lm2#L59521):**

```lm2
image\gpu\sokol\sgl_enable_texture()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3947)

Source: [sokol_gl.h:867](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L867)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_enable_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L867)


<a id="method-capi_ede828c53c755b2d"></a>
## `sgl_end`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_end ( void )
```

**Native result:** `void`.

**Call shape [`sgl_end`](../image.lm2#L59526):**

```lm2
image\gpu\sokol\sgl_end()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4046)

Source: [sokol_gl.h:937](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L937)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_end](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L937)


<a id="method-capi_3153398117d01318"></a>
## `sgl_error`

### Arguments

No arguments.

**LMX result type:** `sgl_error_t`.

```c
SOKOL_GL_API_DECL sgl_error_t sgl_error ( void )
```

**Native result:** `sgl_error_t`.

**Call shape [`sgl_error`](../image.lm2#L59326):**

```lm2
image\gpu\sokol\sgl_error()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3707)

Source: [sokol_gl.h:836](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L836)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_error](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L836)


<a id="method-capi_6e054836e5104b3c"></a>
## `sgl_frustum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `float` | Left clipping boundary of the projection volume. † |
| `r` | `float` | Right clipping boundary of the projection volume. † |
| `b` | `float` | Bottom clipping boundary of the projection volume. † |
| `t` | `float` | Top clipping boundary of the projection volume. † |
| `n` | `float` | Near clipping boundary of the projection volume. † |
| `f` | `float` | Far clipping boundary of the projection volume. † |

```c
SOKOL_GL_API_DECL void sgl_frustum ( float l , float r , float b , float t , float n , float f )
```

**Native result:** `void`.

**Call shape [`sgl_frustum`](../image.lm2#L57267):**

```lm2
image\gpu\sokol\sgl_frustum(input_l input_r input_b input_t input_n input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4435)

Source: [sokol_gl.h:890](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L890)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_frustum](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L890)


<a id="method-capi_959fe8d6c4661cbd"></a>
## `sgl_get_context`

### Arguments

No arguments.

**LMX result type:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_get_context ( void )
```

**Native result:** `sgl_context`.

**Call shape [`sgl_get_context`](../image.lm2#L59318):**

```lm2
image\gpu\sokol\sgl_get_context()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3767)

Source: [sokol_gl.h:843](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L843)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_get_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L843)


<a id="method-capi_e7867dcf1ed726f9"></a>
## `sgl_layer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer_id` | `int` | Identifier of the drawing layer to select or render. † |

```c
SOKOL_GL_API_DECL void sgl_layer ( int layer_id )
```

**Native result:** `void`.

**Call shape [`sgl_layer`](../image.lm2#L57736):**

```lm2
image\gpu\sokol\sgl_layer(input_layer_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3891)

Source: [sokol_gl.h:870](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L870) · [sokol_gl.h:870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L870)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_layer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L870)


<a id="method-capi_42c7fa91916ee927"></a>
## `sgl_load_default_pipeline`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_load_default_pipeline ( void )
```

pipeline stack functions

**Native result:** `void`.

**Call shape [`sgl_load_default_pipeline`](../image.lm2#L59532):**

```lm2
image\gpu\sokol\sgl_load_default_pipeline()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3831)

Source: [sokol_gl.h:872](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L872) · [sokol_gl.h:873](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L873)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_load_default_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L873)


<a id="method-capi_e6ea5810975c532d"></a>
## `sgl_load_identity`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_load_identity ( void )
```

**Native result:** `void`.

**Call shape [`sgl_load_identity`](../image.lm2#L59537):**

```lm2
image\gpu\sokol\sgl_load_identity()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4352)

Source: [sokol_gl.h:882](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L882)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_load_identity](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L882)


<a id="method-capi_114204db07b44085"></a>
## `sgl_load_matrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Transformation matrix applied to the graphics coordinates. † |

```c
SOKOL_GL_API_DECL void sgl_load_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Call shape [`sgl_load_matrix`](../image.lm2#L56716):**

```lm2
image\gpu\sokol\sgl_load_matrix(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4362)

Source: [sokol_gl.h:883](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L883)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_load_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L883)


<a id="method-capi_bfa25dc48b097ed2"></a>
## `sgl_load_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sgl_pipeline` | Immediate-mode rendering pipeline handle. † |

```c
SOKOL_GL_API_DECL void sgl_load_pipeline ( sgl_pipeline pip )
```

**Native result:** `void`.

**Call shape [`sgl_load_pipeline`](../image.lm2#L61728):**

```lm2
image\gpu\sokol\sgl_load_pipeline(input_pip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3821)

Source: [sokol_gl.h:874](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L874) · [sokol_gl.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L874)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_load_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L874)


<a id="method-capi_52ab74fe47b08481"></a>
## `sgl_load_transpose_matrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Transformation matrix applied to the graphics coordinates. † |

```c
SOKOL_GL_API_DECL void sgl_load_transpose_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Call shape [`sgl_load_transpose_matrix`](../image.lm2#L56721):**

```lm2
image\gpu\sokol\sgl_load_transpose_matrix(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4372)

Source: [sokol_gl.h:884](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L884)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_load_transpose_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L884)


<a id="method-capi_60f40314cb1fe33a"></a>
## `sgl_lookat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `eye_x` | `float` | Component x of the camera position. † |
| `eye_y` | `float` | Component y of the camera position. † |
| `eye_z` | `float` | Component z of the camera position. † |
| `center_x` | `float` | Component x of the look-at target. † |
| `center_y` | `float` | Component y of the look-at target. † |
| `center_z` | `float` | Component z of the look-at target. † |
| `up_x` | `float` | Component x of the camera up vector. † |
| `up_y` | `float` | Component y of the camera up vector. † |
| `up_z` | `float` | Component z of the camera up vector. † |

```c
SOKOL_GL_API_DECL void sgl_lookat ( float eye_x , float eye_y , float eye_z , float center_x , float center_y , float center_z , float up_x , float up_y , float up_z )
```

**Native result:** `void`.

**Call shape [`sgl_lookat`](../image.lm2#L57235):**

```lm2
image\gpu\sokol\sgl_lookat(input_eye_x input_eye_y input_eye_z input_center_x input_center_y input_center_z input_up_x input_up_y input_up_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4465)

Source: [sokol_gl.h:893](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L893) · [sokol_gl.h:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L893)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_lookat](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L893)


<a id="method-capi_2424232952d893dd"></a>
## `sgl_make_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sgl_context_desc_t` | Immediate-mode context configuration: command/vertex capacity and framebuffer formats. † |

**LMX result type:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_make_context ( const sgl_context_desc_t * desc )
```

context functions

**Native result:** `sgl_context`.

**Call shape [`sgl_make_context`](../image.lm2#L59950):**

```lm2
image\gpu\sokol\sgl_make_context(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3739)

Source: [sokol_gl.h:839](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L839) · [sokol_gl.h:840](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L840) · [sokol_gl.h:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L840)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_make_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L840)


<a id="method-capi_4e0c25d81ab4eef2"></a>
## `sgl_make_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sg_pipeline_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sgl_pipeline`.

```c
SOKOL_GL_API_DECL sgl_pipeline sgl_make_pipeline ( const sg_pipeline_desc * desc )
```

create and destroy pipeline objects

**Native result:** `sgl_pipeline`.

**Call shape [`sgl_make_pipeline`](../image.lm2#L59843):**

```lm2
image\gpu\sokol\sgl_make_pipeline(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3796)

Source: [sokol_gl.h:856](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L856) · [sokol_gl.h:857](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L857)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_make_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L857)


<a id="method-capi_f2c03cdfe2596e14"></a>
## `sgl_matrix_mode_modelview`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_modelview ( void )
```

matrix stack functions

**Native result:** `void`.

**Call shape [`sgl_matrix_mode_modelview`](../image.lm2#L59543):**

```lm2
image\gpu\sokol\sgl_matrix_mode_modelview()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4328)

Source: [sokol_gl.h:878](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L878) · [sokol_gl.h:879](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L879)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_matrix_mode_modelview](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L879)


<a id="method-capi_80f250092446b22c"></a>
## `sgl_matrix_mode_projection`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_projection ( void )
```

**Native result:** `void`.

**Call shape [`sgl_matrix_mode_projection`](../image.lm2#L59548):**

```lm2
image\gpu\sokol\sgl_matrix_mode_projection()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4336)

Source: [sokol_gl.h:880](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L880)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_matrix_mode_projection](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L880)


<a id="method-capi_fe1209c2f68adfdf"></a>
## `sgl_matrix_mode_texture`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_texture ( void )
```

**Native result:** `void`.

**Call shape [`sgl_matrix_mode_texture`](../image.lm2#L59553):**

```lm2
image\gpu\sokol\sgl_matrix_mode_texture()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4344)

Source: [sokol_gl.h:881](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L881)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_matrix_mode_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L881)


<a id="method-capi_1390ad21c9340cb8"></a>
## `sgl_mult_matrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Transformation matrix applied to the graphics coordinates. † |

```c
SOKOL_GL_API_DECL void sgl_mult_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Call shape [`sgl_mult_matrix`](../image.lm2#L56726):**

```lm2
image\gpu\sokol\sgl_mult_matrix(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4382)

Source: [sokol_gl.h:885](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L885)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_mult_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L885)


<a id="method-capi_e4783de7923e0a49"></a>
## `sgl_mult_transpose_matrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Transformation matrix applied to the graphics coordinates. † |

```c
SOKOL_GL_API_DECL void sgl_mult_transpose_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Call shape [`sgl_mult_transpose_matrix`](../image.lm2#L56731):**

```lm2
image\gpu\sokol\sgl_mult_transpose_matrix(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4393)

Source: [sokol_gl.h:886](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L886)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_mult_transpose_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L886)


<a id="method-capi_a6dc6bb289b51c75"></a>
## `sgl_num_commands`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_GL_API_DECL int sgl_num_commands ( void )
```

**Native result:** `int`.

**Call shape [`sgl_num_commands`](../image.lm2#L58986):**

```lm2
image\gpu\sokol\sgl_num_commands()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3786)

Source: [sokol_gl.h:848](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L848)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_num_commands](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L848)


<a id="method-capi_1f329286b6de9c34"></a>
## `sgl_num_vertices`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_GL_API_DECL int sgl_num_vertices ( void )
```

get information about recorded vertices and commands in current context

**Native result:** `int`.

**Call shape [`sgl_num_vertices`](../image.lm2#L58992):**

```lm2
image\gpu\sokol\sgl_num_vertices()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3776)

Source: [sokol_gl.h:846](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L846) · [sokol_gl.h:847](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L847)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_num_vertices](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L847)


<a id="method-capi_051856950e7a1a62"></a>
## `sgl_ortho`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `float` | Left clipping boundary of the projection volume. † |
| `r` | `float` | Right clipping boundary of the projection volume. † |
| `b` | `float` | Bottom clipping boundary of the projection volume. † |
| `t` | `float` | Top clipping boundary of the projection volume. † |
| `n` | `float` | Near clipping boundary of the projection volume. † |
| `f` | `float` | Far clipping boundary of the projection volume. † |

```c
SOKOL_GL_API_DECL void sgl_ortho ( float l , float r , float b , float t , float n , float f )
```

**Native result:** `void`.

**Call shape [`sgl_ortho`](../image.lm2#L57277):**

```lm2
image\gpu\sokol\sgl_ortho(input_l input_r input_b input_t input_n input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4445)

Source: [sokol_gl.h:891](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L891)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_ortho](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L891)


<a id="method-capi_c46cb4ddf352ce7a"></a>
## `sgl_perspective`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fov_y` | `float` | Vertical field-of-view angle of the perspective projection. † |
| `aspect` | `float` | Width-to-height aspect ratio of the projection. † |
| `z_near` | `float` | Distance to the near clipping plane. † |
| `z_far` | `float` | Distance to the far clipping plane. † |

```c
SOKOL_GL_API_DECL void sgl_perspective ( float fov_y , float aspect , float z_near , float z_far )
```

**Native result:** `void`.

**Call shape [`sgl_perspective`](../image.lm2#L57249):**

```lm2
image\gpu\sokol\sgl_perspective(input_fov_y input_aspect input_z_near input_z_far)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4455)

Source: [sokol_gl.h:892](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L892) · [sokol_gl.h:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L892)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_perspective](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L892)


<a id="method-capi_ef167be65ddc6c34"></a>
## `sgl_point_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `float` | Point size used when rasterizing point primitives. † |

```c
SOKOL_GL_API_DECL void sgl_point_size ( float s )
```

**Native result:** `void`.

**Call shape [`sgl_point_size`](../image.lm2#L57364):**

```lm2
image\gpu\sokol\sgl_point_size(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4110)

Source: [sokol_gl.h:904](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L904) · [sokol_gl.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L904)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_point_size](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L904)


<a id="method-capi_ab7cd9c4a2056b1a"></a>
## `sgl_pop_matrix`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_pop_matrix ( void )
```

**Native result:** `void`.

**Call shape [`sgl_pop_matrix`](../image.lm2#L59558):**

```lm2
image\gpu\sokol\sgl_pop_matrix()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4494)

Source: [sokol_gl.h:895](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L895)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_pop_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L895)


<a id="method-capi_8529810bf5c52993"></a>
## `sgl_pop_pipeline`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_pop_pipeline ( void )
```

**Native result:** `void`.

**Call shape [`sgl_pop_pipeline`](../image.lm2#L59563):**

```lm2
image\gpu\sokol\sgl_pop_pipeline()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3856)

Source: [sokol_gl.h:876](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L876)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_pop_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L876)


<a id="method-capi_5107f3af15bbc6e2"></a>
## `sgl_push_matrix`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_push_matrix ( void )
```

**Native result:** `void`.

**Call shape [`sgl_push_matrix`](../image.lm2#L59568):**

```lm2
image\gpu\sokol\sgl_push_matrix()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:4475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4475)

Source: [sokol_gl.h:894](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L894)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_push_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L894)


<a id="method-capi_008136473ccbe664"></a>
## `sgl_push_pipeline`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_push_pipeline ( void )
```

**Native result:** `void`.

**Call shape [`sgl_push_pipeline`](../image.lm2#L59573):**

```lm2
image\gpu\sokol\sgl_push_pipeline()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3841)

Source: [sokol_gl.h:875](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L875)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_push_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L875)


<a id="method-capi_4faca2e3f5517be9"></a>
## `sgl_rad`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `deg` | `float` | Angle in degrees to convert to radians. † |

**LMX result type:** `float`.

```c
SOKOL_GL_API_DECL float sgl_rad ( float deg )
```

**Native result:** `float`.

**Call shape [`sgl_rad`](../image.lm2#L57185):**

```lm2
image\gpu\sokol\sgl_rad(input_deg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3731)

Source: [sokol_gl.h:834](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L834) · [sokol_gl.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L834)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_rad](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L834)


<a id="method-capi_b373d66068341da0"></a>
## `sgl_rotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `angle_rad` | `float` | Rotation angle in radians. † |
| `x` | `float` | Component x of the rotation axis. † |
| `y` | `float` | Component y of the rotation axis. † |
| `z` | `float` | Component z of the rotation axis. † |

```c
SOKOL_GL_API_DECL void sgl_rotate ( float angle_rad , float x , float y , float z )
```

**Native result:** `void`.

**Call shape [`sgl_rotate`](../image.lm2#L57176):**

```lm2
image\gpu\sokol\sgl_rotate(input_angle_rad input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4405)

Source: [sokol_gl.h:887](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L887) · [sokol_gl.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L887)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_rotate](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L887)


<a id="method-capi_f57fcb274e8f8044"></a>
## `sgl_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Scale factor on the x axis. † |
| `y` | `float` | Scale factor on the y axis. † |
| `z` | `float` | Scale factor on the z axis. † |

```c
SOKOL_GL_API_DECL void sgl_scale ( float x , float y , float z )
```

**Native result:** `void`.

**Call shape [`sgl_scale`](../image.lm2#L57520):**

```lm2
image\gpu\sokol\sgl_scale(input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4415)

Source: [sokol_gl.h:888](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L888) · [sokol_gl.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L888)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_scale](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L888)


<a id="method-capi_b35f951c7a46b327"></a>
## `sgl_scissor_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `int` | Position component of the viewport, scissor or text cursor. † |
| `y` | `int` | Position component of the viewport, scissor or text cursor. † |
| `w` | `int` | Width of the rectangular rendering region. † |
| `h` | `int` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_GL_API_DECL void sgl_scissor_rect ( int x , int y , int w , int h , bool origin_top_left )
```

**Native result:** `void`.

**Call shape [`sgl_scissor_rect`](../image.lm2#L58107):**

```lm2
image\gpu\sokol\sgl_scissor_rect(input_x input_y input_w input_h input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3924)

Source: [sokol_gl.h:865](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L865)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_scissor_rect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L865)


<a id="method-capi_46622a81d022613b"></a>
## `sgl_scissor_rectf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Position component of the viewport, scissor or text cursor. † |
| `y` | `float` | Position component of the viewport, scissor or text cursor. † |
| `w` | `float` | Width of the rectangular rendering region. † |
| `h` | `float` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_GL_API_DECL void sgl_scissor_rectf ( float x , float y , float w , float h , bool origin_top_left )
```

**Native result:** `void`.

**Call shape [`sgl_scissor_rectf`](../image.lm2#L57878):**

```lm2
image\gpu\sokol\sgl_scissor_rectf(input_x input_y input_w input_h input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3943)

Source: [sokol_gl.h:866](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L866)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_scissor_rectf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L866)


<a id="method-capi_44240057f52ebd0d"></a>
## `sgl_set_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `sgl_context` | Immediate-mode graphics context and its queued drawing state. † |

```c
SOKOL_GL_API_DECL void sgl_set_context ( sgl_context ctx )
```

**Native result:** `void`.

**Call shape [`sgl_set_context`](../image.lm2#L61694):**

```lm2
image\gpu\sokol\sgl_set_context(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3756)

Source: [sokol_gl.h:842](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L842)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_set_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L842)


<a id="method-capi_a220f83c6ade6f9e"></a>
## `sgl_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `@const_sgl_desc_t` | Immediate-mode renderer configuration and default-context limits. † |

```c
SOKOL_GL_API_DECL void sgl_setup ( const sgl_desc_t * desc )
```

setup/shutdown/misc

**Native result:** `void`.

**Call shape [`sgl_setup`](../image.lm2#L59960):**

```lm2
image\gpu\sokol\sgl_setup(input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3676)

Source: [sokol_gl.h:831](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L831) · [sokol_gl.h:832](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L832) · [sokol_gl.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L832)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_setup](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L832)


<a id="method-capi_92e388445e1634fc"></a>
## `sgl_shutdown`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`sgl_shutdown`](../image.lm2#L59578):**

```lm2
image\gpu\sokol\sgl_shutdown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_gl.h:3690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3690)

Source: [sokol_gl.h:833](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L833)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_shutdown](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L833)


<a id="method-capi_73998d482e47d47d"></a>
## `sgl_t2f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Texture-coordinate component or vector. † |

```c
SOKOL_GL_API_DECL void sgl_t2f ( float u , float v )
```

these functions only set the internal 'current texcoord / color / point size' (valid inside or outside begin/end)

**Native result:** `void`.

**Call shape [`sgl_t2f`](../image.lm2#L57376):**

```lm2
image\gpu\sokol\sgl_t2f(input_u input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4117)

Source: [sokol_gl.h:897](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L897) · [sokol_gl.h:898](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L898)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_t2f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L898)


<a id="method-capi_63736a25f4896659"></a>
## `sgl_texture`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tex_view` | `sg_view` | View selecting the graphics resource used by the operation. † |
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

```c
SOKOL_GL_API_DECL void sgl_texture ( sg_view tex_view , sg_sampler smp )
```

**Native result:** `void`.

**Call shape [`sgl_texture`](../image.lm2#L58627):**

```lm2
image\gpu\sokol\sgl_texture(input_tex_view input_smp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3967)

Source: [sokol_gl.h:869](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L869)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L869)


<a id="method-capi_76b55558e06d95e2"></a>
## `sgl_translate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Translation along the x axis. † |
| `y` | `float` | Translation along the y axis. † |
| `z` | `float` | Translation along the z axis. † |

```c
SOKOL_GL_API_DECL void sgl_translate ( float x , float y , float z )
```

**Native result:** `void`.

**Call shape [`sgl_translate`](../image.lm2#L57527):**

```lm2
image\gpu\sokol\sgl_translate(input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4425)

Source: [sokol_gl.h:889](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L889) · [sokol_gl.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L889)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_translate](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L889)


<a id="method-capi_ee0973f9dfade5ca"></a>
## `sgl_v2f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |

```c
SOKOL_GL_API_DECL void sgl_v2f ( float x , float y )
```

**Native result:** `void`.

**Call shape [`sgl_v2f`](../image.lm2#L57418):**

```lm2
image\gpu\sokol\sgl_v2f(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4160)

Source: [sokol_gl.h:913](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L913) · [sokol_gl.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L913)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L913)


<a id="method-capi_ee9cf01bcb40fc07"></a>
## `sgl_v2f_c1i`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `rgba` | `uint32_t` | Packed RGBA color applied to the current or emitted vertex. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_c1i ( float x , float y , uint32_t rgba )
```

**Native result:** `void`.

**Call shape [`sgl_v2f_c1i`](../image.lm2#L58041):**

```lm2
image\gpu\sokol\sgl_v2f_c1i(input_x input_y input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4216)

Source: [sokol_gl.h:921](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L921) · [sokol_gl.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L921)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f_c1i](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L921)


<a id="method-capi_7b3d96c9ab68e995"></a>
## `sgl_v2f_c3b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_c3b ( float x , float y , uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `void`.

**Call shape [`sgl_v2f_c3b`](../image.lm2#L58058):**

```lm2
image\gpu\sokol\sgl_v2f_c3b(input_x input_y input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4195)

Source: [sokol_gl.h:918](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L918) · [sokol_gl.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L918)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f_c3b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L918)


<a id="method-capi_8d045a13c4692322"></a>
## `sgl_v2f_c3f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_c3f ( float x , float y , float r , float g , float b )
```

**Native result:** `void`.

**Call shape [`sgl_v2f_c3f`](../image.lm2#L57434):**

```lm2
image\gpu\sokol\sgl_v2f_c3f(input_x input_y input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4188)

Source: [sokol_gl.h:917](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L917) · [sokol_gl.h:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L917)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f_c3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L917)


<a id="method-capi_ab8d458d16e9d1bc"></a>
## `sgl_v2f_c4b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |
| `a` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_c4b ( float x , float y , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Call shape [`sgl_v2f_c4b`](../image.lm2#L58077):**

```lm2
image\gpu\sokol\sgl_v2f_c4b(input_x input_y input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4209)

Source: [sokol_gl.h:920](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L920) · [sokol_gl.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L920)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f_c4b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L920)


<a id="method-capi_abea34de80cda221"></a>
## `sgl_v2f_c4f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |
| `a` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_c4f ( float x , float y , float r , float g , float b , float a )
```

**Native result:** `void`.

**Call shape [`sgl_v2f_c4f`](../image.lm2#L57452):**

```lm2
image\gpu\sokol\sgl_v2f_c4f(input_x input_y input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4202)

Source: [sokol_gl.h:919](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L919) · [sokol_gl.h:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L919)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f_c4f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L919)


<a id="method-capi_b479e1e61293f51f"></a>
## `sgl_v2f_t2f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Texture-coordinate component or vector. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f ( float x , float y , float u , float v )
```

**Native result:** `void`.

**Call shape [`sgl_v2f_t2f`](../image.lm2#L57466):**

```lm2
image\gpu\sokol\sgl_v2f_t2f(input_x input_y input_u input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4174)

Source: [sokol_gl.h:915](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L915) · [sokol_gl.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L915)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f_t2f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L915)


<a id="method-capi_11d2ce12ede08557"></a>
## `sgl_v2f_t2f_c1i`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Texture-coordinate component or vector. † |
| `rgba` | `uint32_t` | Packed RGBA color applied to the current or emitted vertex. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c1i ( float x , float y , float u , float v , uint32_t rgba )
```

**Native result:** `void`.

**Call shape [`sgl_v2f_t2f_c1i`](../image.lm2#L57929):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c1i(input_x input_y input_u input_v input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4286)

Source: [sokol_gl.h:931](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L931) · [sokol_gl.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L931)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f_t2f_c1i](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L931)


<a id="method-capi_2fbd110cbb945a0b"></a>
## `sgl_v2f_t2f_c3b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Color component or packed color value used for drawing. † |
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c3b ( float x , float y , float u , float v , uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `void`.

**Call shape [`sgl_v2f_t2f_c3b`](../image.lm2#L57950):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c3b(input_x input_y input_u input_v input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4265)

Source: [sokol_gl.h:928](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L928) · [sokol_gl.h:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L928)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f_t2f_c3b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L928)


<a id="method-capi_583e272cf9f70dba"></a>
## `sgl_v2f_t2f_c3f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Color component or packed color value used for drawing. † |
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c3f ( float x , float y , float u , float v , float r , float g , float b )
```

**Native result:** `void`.

**Call shape [`sgl_v2f_t2f_c3f`](../image.lm2#L57486):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c3f(input_x input_y input_u input_v input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4258)

Source: [sokol_gl.h:927](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L927) · [sokol_gl.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L927)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f_t2f_c3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L927)


<a id="method-capi_78cb902f46d32a3c"></a>
## `sgl_v2f_t2f_c4b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Color component or packed color value used for drawing. † |
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |
| `a` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c4b ( float x , float y , float u , float v , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Call shape [`sgl_v2f_t2f_c4b`](../image.lm2#L57973):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c4b(input_x input_y input_u input_v input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4279)

Source: [sokol_gl.h:930](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L930) · [sokol_gl.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L930)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f_t2f_c4b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L930)


<a id="method-capi_d331c9a0e1f74b92"></a>
## `sgl_v2f_t2f_c4f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Color component or packed color value used for drawing. † |
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |
| `a` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c4f ( float x , float y , float u , float v , float r , float g , float b , float a )
```

**Native result:** `void`.

**Call shape [`sgl_v2f_t2f_c4f`](../image.lm2#L57508):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c4f(input_x input_y input_u input_v input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4272)

Source: [sokol_gl.h:929](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L929) · [sokol_gl.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L929)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v2f_t2f_c4f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L929)


<a id="method-capi_df8294107bc0a349"></a>
## `sgl_v3f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |

```c
SOKOL_GL_API_DECL void sgl_v3f ( float x , float y , float z )
```

**Native result:** `void`.

**Call shape [`sgl_v3f`](../image.lm2#L57534):**

```lm2
image\gpu\sokol\sgl_v3f(input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4167)

Source: [sokol_gl.h:914](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L914) · [sokol_gl.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L914)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L914)


<a id="method-capi_7c328b4e009137b6"></a>
## `sgl_v3f_c1i`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |
| `rgba` | `uint32_t` | Packed RGBA color applied to the current or emitted vertex. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_c1i ( float x , float y , float z , uint32_t rgba )
```

**Native result:** `void`.

**Call shape [`sgl_v3f_c1i`](../image.lm2#L57988):**

```lm2
image\gpu\sokol\sgl_v3f_c1i(input_x input_y input_z input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4251)

Source: [sokol_gl.h:926](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L926) · [sokol_gl.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L926)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f_c1i](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L926)


<a id="method-capi_9151ab5016ca9ec6"></a>
## `sgl_v3f_c3b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_c3b ( float x , float y , float z , uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `void`.

**Call shape [`sgl_v3f_c3b`](../image.lm2#L58007):**

```lm2
image\gpu\sokol\sgl_v3f_c3b(input_x input_y input_z input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4230)

Source: [sokol_gl.h:923](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L923) · [sokol_gl.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L923)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f_c3b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L923)


<a id="method-capi_e23b7a6f6bb414dc"></a>
## `sgl_v3f_c3f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_c3f ( float x , float y , float z , float r , float g , float b )
```

**Native result:** `void`.

**Call shape [`sgl_v3f_c3f`](../image.lm2#L57552):**

```lm2
image\gpu\sokol\sgl_v3f_c3f(input_x input_y input_z input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4223)

Source: [sokol_gl.h:922](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L922) · [sokol_gl.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L922)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f_c3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L922)


<a id="method-capi_4502c67976148b31"></a>
## `sgl_v3f_c4b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |
| `a` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_c4b ( float x , float y , float z , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Call shape [`sgl_v3f_c4b`](../image.lm2#L58028):**

```lm2
image\gpu\sokol\sgl_v3f_c4b(input_x input_y input_z input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4244)

Source: [sokol_gl.h:925](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L925) · [sokol_gl.h:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L925)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f_c4b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L925)


<a id="method-capi_83a049ad7a835517"></a>
## `sgl_v3f_c4f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |
| `a` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_c4f ( float x , float y , float z , float r , float g , float b , float a )
```

**Native result:** `void`.

**Call shape [`sgl_v3f_c4f`](../image.lm2#L57572):**

```lm2
image\gpu\sokol\sgl_v3f_c4f(input_x input_y input_z input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4237)

Source: [sokol_gl.h:924](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L924) · [sokol_gl.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L924)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f_c4f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L924)


<a id="method-capi_afb5342e99a5276d"></a>
## `sgl_v3f_t2f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Texture-coordinate component or vector. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f ( float x , float y , float z , float u , float v )
```

**Native result:** `void`.

**Call shape [`sgl_v3f_t2f`](../image.lm2#L57588):**

```lm2
image\gpu\sokol\sgl_v3f_t2f(input_x input_y input_z input_u input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4181)

Source: [sokol_gl.h:916](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L916) · [sokol_gl.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L916)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f_t2f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L916)


<a id="method-capi_a56160733d4fb787"></a>
## `sgl_v3f_t2f_c1i`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Texture-coordinate component or vector. † |
| `rgba` | `uint32_t` | Packed RGBA color applied to the current or emitted vertex. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c1i ( float x , float y , float z , float u , float v , uint32_t rgba )
```

**Native result:** `void`.

**Call shape [`sgl_v3f_t2f_c1i`](../image.lm2#L57813):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c1i(input_x input_y input_z input_u input_v input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4321)

Source: [sokol_gl.h:936](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L936) · [sokol_gl.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L936)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f_t2f_c1i](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L936)


<a id="method-capi_a103bb96d11440e5"></a>
## `sgl_v3f_t2f_c3b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Color component or packed color value used for drawing. † |
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c3b ( float x , float y , float z , float u , float v , uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `void`.

**Call shape [`sgl_v3f_t2f_c3b`](../image.lm2#L57836):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c3b(input_x input_y input_z input_u input_v input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4300)

Source: [sokol_gl.h:933](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L933) · [sokol_gl.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L933)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f_t2f_c3b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L933)


<a id="method-capi_91a8ec0d9f572b51"></a>
## `sgl_v3f_t2f_c3f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Color component or packed color value used for drawing. † |
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c3f ( float x , float y , float z , float u , float v , float r , float g , float b )
```

**Native result:** `void`.

**Call shape [`sgl_v3f_t2f_c3f`](../image.lm2#L57610):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c3f(input_x input_y input_z input_u input_v input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4293)

Source: [sokol_gl.h:932](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L932) · [sokol_gl.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L932)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f_t2f_c3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L932)


<a id="method-capi_d101696a3288d0a9"></a>
## `sgl_v3f_t2f_c4b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Color component or packed color value used for drawing. † |
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |
| `a` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c4b ( float x , float y , float z , float u , float v , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Call shape [`sgl_v3f_t2f_c4b`](../image.lm2#L57861):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c4b(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4314)

Source: [sokol_gl.h:935](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L935) · [sokol_gl.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L935)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f_t2f_c4b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L935)


<a id="method-capi_d6c4bdebb1fcffcc"></a>
## `sgl_v3f_t2f_c4f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Vertex position on the x axis. † |
| `y` | `float` | Vertex position on the y axis. † |
| `z` | `float` | Vertex position on the z axis. † |
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Color component or packed color value used for drawing. † |
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |
| `a` | `float` | Color component or packed color value used for drawing. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c4f ( float x , float y , float z , float u , float v , float r , float g , float b , float a )
```

**Native result:** `void`.

**Call shape [`sgl_v3f_t2f_c4f`](../image.lm2#L57634):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c4f(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:4307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4307)

Source: [sokol_gl.h:934](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L934) · [sokol_gl.h:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L934)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_v3f_t2f_c4f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L934)


<a id="method-capi_6d7c8c06e2cf9134"></a>
## `sgl_viewport`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `int` | Position component of the viewport, scissor or text cursor. † |
| `y` | `int` | Position component of the viewport, scissor or text cursor. † |
| `w` | `int` | Width of the rectangular rendering region. † |
| `h` | `int` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_GL_API_DECL void sgl_viewport ( int x , int y , int w , int h , bool origin_top_left )
```

**Native result:** `void`.

**Call shape [`sgl_viewport`](../image.lm2#L58116):**

```lm2
image\gpu\sokol\sgl_viewport(input_x input_y input_w input_h input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3901)

Source: [sokol_gl.h:863](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L863)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_viewport](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L863)


<a id="method-capi_ca2b1b2fbbae3085"></a>
## `sgl_viewportf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Position component of the viewport, scissor or text cursor. † |
| `y` | `float` | Position component of the viewport, scissor or text cursor. † |
| `w` | `float` | Width of the rectangular rendering region. † |
| `h` | `float` | Height of the rectangular rendering region. † |
| `origin_top_left` | `native_bool` | Selects whether the viewport/scissor origin is at the top-left corner. † |

```c
SOKOL_GL_API_DECL void sgl_viewportf ( float x , float y , float w , float h , bool origin_top_left )
```

**Native result:** `void`.

**Call shape [`sgl_viewportf`](../image.lm2#L57887):**

```lm2
image\gpu\sokol\sgl_viewportf(input_x input_y input_w input_h input_origin_top_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_gl.h:3920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3920)

Source: [sokol_gl.h:864](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L864)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_viewportf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L864)


<a id="method-capi_9220661c6864dfa0"></a>
## `sglue_environment`

### Arguments

No arguments.

**LMX result type:** `sg_environment`.

```c
SOKOL_GLUE_API_DECL sg_environment sglue_environment ( void )
```

**Native result:** `sg_environment`.

**Call shape [`sglue_environment`](../image.lm2#L59225):**

```lm2
image\gpu\sokol\sglue_environment()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_glue.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-159)

Source: [sokol_glue.h:106](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_glue.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_fb0c132190f9fbc9"></a>
## `sglue_swapchain`

### Arguments

No arguments.

**LMX result type:** `sg_swapchain`.

```c
SOKOL_GLUE_API_DECL sg_swapchain sglue_swapchain ( void )
```

**Native result:** `sg_swapchain`.

**Call shape [`sglue_swapchain`](../image.lm2#L59297):**

```lm2
image\gpu\sokol\sglue_swapchain()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_glue.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-178)

Source: [sokol_glue.h:107](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_glue.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ae8f8b92a0a336f2"></a>
## `slbx_letterbox`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `width` | `int` | Available destination width for letterboxed content. † |
| `height` | `int` | Available destination height for letterboxed content. † |
| `desc` | `@const_slbx_letterbox_desc` | Letterboxing policy: content aspect, anchors, safe borders and scaling options. † |

**LMX result type:** `slbx_viewport`.

```c
SOKOL_LETTERBOX_API_DECL slbx_viewport slbx_letterbox ( int width , int height , const slbx_letterbox_desc * desc )
```

compute viewport for 'letterboxing' fixed-aspect content in a variable-aspect framebuffer

**Native result:** `slbx_viewport`.

**Call shape [`slbx_letterbox`](../image.lm2#L58156):**

```lm2
image\gpu\sokol\slbx_letterbox(input_width input_height input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_letterbox.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=en#line-198)

Source: [sokol_letterbox.h:173](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_letterbox.h#L173) · [sokol_letterbox.h:174](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_letterbox.h#L174) · [sokol_letterbox.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_letterbox.h#L174)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ccf8395681f46c77"></a>
## `slog_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `const_char_ptr` | Subsystem tag attached to the log message. † |
| `log_level` | `uint32_t` | Severity level of the log message. † |
| `log_item` | `uint32_t` | Subsystem-specific log item identifier. † |
| `message` | `const_char_ptr` | Text of the log message. † |
| `line_nr` | `uint32_t` | Source-code line number associated with the log event. † |
| `filename` | `const_char_ptr` | Source-file name attached to the diagnostic log message. † |
| `user_data` | `@` | User-context slot retained by the callback signature and unused by this logger. † |

```c
SOKOL_LOG_API_DECL void slog_func ( const char * tag , uint32_t log_level , uint32_t log_item , const char * message , uint32_t line_nr , const char * filename , void * user_data )
```

Plug this function into the 'logger.func' struct item when initializing any of the sokol headers. For instance for sokol_audio.h it would look like this:

saudio_setup(&(saudio_desc){
.logger = {
.func = slog_func
}
});

**Native result:** `void`.

**Call shape [`slog_func`](../image.lm2#L57782):**

```lm2
image\gpu\sokol\slog_func(input_tag input_log_level input_log_item input_message input_line_nr input_filename input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_log.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=en#line-252)

Source: [sokol_log.h:124](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_log.h#L124) · [sokol_log.h:134](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_log.h#L134) · [sokol_log.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_log.h#L134) · [sokol_log.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_log.h#L252)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f062eb4c8d5d54b8"></a>
## `smemtrack_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Number of bytes requested from the tracked allocator. † |
| `user_data` | `@` | User-context slot retained by the callback signature and unused by this implementation. † |

**LMX result type:** `@`.

```c
SOKOL_MEMTRACK_API_DECL void * smemtrack_alloc ( size_t size , void * user_data )
```

**Native result:** `void *`.

**Call shape [`smemtrack_alloc`](../image.lm2#L58662):**

```lm2
image\gpu\sokol\smemtrack_alloc(input_size input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_memtrack.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-136)

Source: [sokol_memtrack.h:99](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_memtrack.h#L99) · [sokol_memtrack.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_memtrack.h#L99) · [sokol_memtrack.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_memtrack.h#L136)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bd3f3e121ed5bef6"></a>
## `smemtrack_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Allocation returned by the tracked allocator to release. † |
| `user_data` | `@` | User-context slot retained by the callback signature and unused by this implementation. † |

```c
SOKOL_MEMTRACK_API_DECL void smemtrack_free ( void * ptr , void * user_data )
```

**Native result:** `void`.

**Call shape [`smemtrack_free`](../image.lm2#L59594):**

```lm2
image\gpu\sokol\smemtrack_free(input_ptr input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_memtrack.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-152)

Source: [sokol_memtrack.h:100](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_memtrack.h#L100) · [sokol_memtrack.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_memtrack.h#L100) · [sokol_memtrack.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_memtrack.h#L136)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_10e912279224607b"></a>
## `smemtrack_info`

### Arguments

No arguments.

**LMX result type:** `smemtrack_info_t`.

```c
SOKOL_MEMTRACK_API_DECL smemtrack_info_t smemtrack_info ( void )
```

**Native result:** `smemtrack_info_t`.

**Call shape [`smemtrack_info`](../image.lm2#L59334):**

```lm2
image\gpu\sokol\smemtrack_info()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_memtrack.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-163)

Source: [sokol_memtrack.h:98](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_memtrack.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_88f4db49a709e7eb"></a>
## `sokol_main`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argc` | `int` | Number of command-line arguments supplied to the application. † |
| `argv` | `char_ptr_array_parameter` | Array of command-line argument strings supplied to the application. † |

**LMX result type:** `sapp_desc`.

```c
extern sapp_desc sokol_main ( int argc , char * argv [ ] )
```

this is just a stub so the linker doesn't complain

**Native result:** `sapp_desc`.

**Call shape [`sokol_main`](../image.lm2#L58090):**

```lm2
image\gpu\sokol\sokol_main(input_argc input_argv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_app.h:14566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14566)

Source: [sokol_app.h:14565](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L14565) · [sokol_app.h:2196](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2196) · [sokol_app.h:2196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2196)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sokol_main](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2196)


<a id="method-capi_b90bcb20ce8f55e8"></a>
## `sshape_box_sizes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tiles` | `uint32_t` | Subdivision count along a plane or box face. † |
| `vertex_size` | `size_t` | Size of one output vertex record in bytes. † |

**LMX result type:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_box_sizes ( uint32_t tiles , size_t vertex_size )
```

**Native result:** `sshape_sizes_t`.

**Call shape [`sshape_box_sizes`](../image.lm2#L58674):**

```lm2
image\gpu\sokol\sshape_box_sizes(input_tiles input_vertex_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-961)

Source: [sokol_shape.h:541](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L541) · [sokol_shape.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L541)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bb138bfb06eac307"></a>
## `sshape_build_box`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@sshape_state_t` | Shape-generation state describing generated vertices and indices. † |
| `params` | `@const_sshape_box_t` | Shape configuration specifying box dimensions and tiling, colors and transformation. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_box ( sshape_state_t * state , const sshape_box_t * params )
```

**Native result:** `void`.

**Call shape [`sshape_build_box`](../image.lm2#L58211):**

```lm2
image\gpu\sokol\sshape_build_box(input_state input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1068)

Source: [sokol_shape.h:531](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L531) · [sokol_shape.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L531)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2f3dfa252e28cfa1"></a>
## `sshape_build_cylinder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@sshape_state_t` | Shape-generation state describing generated vertices and indices. † |
| `params` | `@const_sshape_cylinder_t` | Shape configuration specifying cylinder radius, height and tessellation, colors and transformation. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_cylinder ( sshape_state_t * state , const sshape_cylinder_t * params )
```

**Native result:** `void`.

**Call shape [`sshape_build_cylinder`](../image.lm2#L58222):**

```lm2
image\gpu\sokol\sshape_build_cylinder(input_state input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1297)

Source: [sokol_shape.h:533](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L533) · [sokol_shape.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L533)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_88f769846cb783ff"></a>
## `sshape_build_plane`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@sshape_state_t` | Shape-generation state describing generated vertices and indices. † |
| `params` | `@const_sshape_plane_t` | Shape configuration specifying plane dimensions and tiling, colors and transformation. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_plane ( sshape_state_t * state , const sshape_plane_t * params )
```

shape builder functions

**Native result:** `void`.

**Call shape [`sshape_build_plane`](../image.lm2#L58234):**

```lm2
image\gpu\sokol\sshape_build_plane(input_state input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1021)

Source: [sokol_shape.h:529](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L529) · [sokol_shape.h:530](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L530) · [sokol_shape.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L530)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d7ef51bc1e0c4333"></a>
## `sshape_build_sphere`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@sshape_state_t` | Shape-generation state describing generated vertices and indices. † |
| `params` | `@const_sshape_sphere_t` | Shape configuration specifying sphere radius and tessellation, colors and transformation. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_sphere ( sshape_state_t * state , const sshape_sphere_t * params )
```

**Native result:** `void`.

**Call shape [`sshape_build_sphere`](../image.lm2#L58245):**

```lm2
image\gpu\sokol\sshape_build_sphere(input_state input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1182)

Source: [sokol_shape.h:532](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L532) · [sokol_shape.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L532)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b5ece30fe812487b"></a>
## `sshape_build_torus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@sshape_state_t` | Shape-generation state describing generated vertices and indices. † |
| `params` | `@const_sshape_torus_t` | Shape configuration specifying torus radii and tessellation, colors and transformation. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_torus ( sshape_state_t * state , const sshape_torus_t * params )
```

**Native result:** `void`.

**Call shape [`sshape_build_torus`](../image.lm2#L58256):**

```lm2
image\gpu\sokol\sshape_build_torus(input_state input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1388)

Source: [sokol_shape.h:534](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L534) · [sokol_shape.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L534)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b86514e8d10be983"></a>
## `sshape_color_3b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |

**LMX result type:** `uint32_t`.

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_3b ( uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `uint32_t`.

**Call shape [`sshape_color_3b`](../image.lm2#L61879):**

```lm2
image\gpu\sokol\sshape_color_3b(input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-925)

Source: [sokol_shape.h:560](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L560)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2ae104dc3333aff7"></a>
## `sshape_color_3f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |

**LMX result type:** `uint32_t`.

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_3f ( float r , float g , float b )
```

**Native result:** `uint32_t`.

**Call shape [`sshape_color_3f`](../image.lm2#L57299):**

```lm2
image\gpu\sokol\sshape_color_3f(input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-917)

Source: [sokol_shape.h:558](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L558)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_cc5b69f5e5efd334"></a>
## `sshape_color_4b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |
| `a` | `uint8_t` | Color component or packed color value used for drawing. † |

**LMX result type:** `uint32_t`.

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `uint32_t`.

**Call shape [`sshape_color_4b`](../image.lm2#L61937):**

```lm2
image\gpu\sokol\sshape_color_4b(input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-921)

Source: [sokol_shape.h:559](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L559)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e44a5a10b236f44b"></a>
## `sshape_color_4f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `float` | Color component or packed color value used for drawing. † |
| `g` | `float` | Color component or packed color value used for drawing. † |
| `b` | `float` | Color component or packed color value used for drawing. † |
| `a` | `float` | Color component or packed color value used for drawing. † |

**LMX result type:** `uint32_t`.

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_4f ( float r , float g , float b , float a )
```

helper functions to build packed color value from floats or bytes

**Native result:** `uint32_t`.

**Call shape [`sshape_color_4f`](../image.lm2#L57334):**

```lm2
image\gpu\sokol\sshape_color_4f(input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-913)

Source: [sokol_shape.h:556](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L556) · [sokol_shape.h:557](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L557)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_20d4510bb5648212"></a>
## `sshape_color_vertex_attr_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_color_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Call shape [`sshape_color_vertex_attr_state`](../image.lm2#L59995):**

```lm2
image\gpu\sokol\sshape_color_vertex_attr_state(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1520)

Source: [sokol_shape.h:554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L554)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_57840825797312bf"></a>
## `sshape_cylinder_sizes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `slices` | `uint32_t` | Number of angular subdivisions around the shape. † |
| `stacks` | `uint32_t` | Number of subdivisions along the shape height or latitude. † |
| `vertex_size` | `size_t` | Size of one output vertex record in bytes. † |

**LMX result type:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_cylinder_sizes ( uint32_t slices , uint32_t stacks , size_t vertex_size )
```

**Native result:** `sshape_sizes_t`.

**Call shape [`sshape_cylinder_sizes`](../image.lm2#L58708):**

```lm2
image\gpu\sokol\sshape_cylinder_sizes(input_slices input_stacks input_vertex_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-983)

Source: [sokol_shape.h:543](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L543) · [sokol_shape.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L543)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e8fe70b4048cad60"></a>
## `sshape_element_range`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sshape_element_range_t`.

```c
SOKOL_SHAPE_API_DECL sshape_element_range_t sshape_element_range ( const sshape_state_t * state )
```

extract sokol-gfx desc structs and primitive ranges from build state

**Native result:** `sshape_element_range_t`.

**Call shape [`sshape_element_range`](../image.lm2#L60029):**

```lm2
image\gpu\sokol\sshape_element_range(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1472)

Source: [sokol_shape.h:546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L546) · [sokol_shape.h:547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L547)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_10ddf5641d41d16f"></a>
## `sshape_index_buffer_desc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_buffer_desc`.

```c
SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_index_buffer_desc ( const sshape_state_t * state )
```

**Native result:** `sg_buffer_desc`.

**Call shape [`sshape_index_buffer_desc`](../image.lm2#L59981):**

```lm2
image\gpu\sokol\sshape_index_buffer_desc(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1461)

Source: [sokol_shape.h:549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L549)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_33b57831e88b8c83"></a>
## `sshape_mat4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Sixteen matrix elements converted to the shape-library matrix representation. † |

**LMX result type:** `sshape_mat4_t`.

```c
SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4 ( const float m [ 16 ] )
```

adapter function for filling matrix struct from generic float[16] array

**Native result:** `sshape_mat4_t`.

**Call shape [`sshape_mat4`](../image.lm2#L56703):**

```lm2
image\gpu\sokol\sshape_mat4(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-929)

Source: [sokol_shape.h:562](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L562) · [sokol_shape.h:563](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L563) · [sokol_shape.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L563)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_06a982e736453aa7"></a>
## `sshape_mat4_transpose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Sixteen matrix elements converted to the shape-library matrix representation. † |

**LMX result type:** `sshape_mat4_t`.

```c
SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4_transpose ( const float m [ 16 ] )
```

**Native result:** `sshape_mat4_t`.

**Call shape [`sshape_mat4_transpose`](../image.lm2#L56708):**

```lm2
image\gpu\sokol\sshape_mat4_transpose(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-935)

Source: [sokol_shape.h:564](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L564) · [sokol_shape.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L564)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_407b8db760dc964e"></a>
## `sshape_normal_vertex_attr_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_normal_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Call shape [`sshape_normal_vertex_attr_state`](../image.lm2#L60000):**

```lm2
image\gpu\sokol\sshape_normal_vertex_attr_state(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1500)

Source: [sokol_shape.h:552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L552)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_54817bff2d3a6f29"></a>
## `sshape_plane_sizes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tiles` | `uint32_t` | Subdivision count along a plane or box face. † |
| `vertex_size` | `size_t` | Size of one output vertex record in bytes. † |

**LMX result type:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_plane_sizes ( uint32_t tiles , size_t vertex_size )
```

query required vertex- and index-buffer sizes in bytes

**Native result:** `sshape_sizes_t`.

**Call shape [`sshape_plane_sizes`](../image.lm2#L58681):**

```lm2
image\gpu\sokol\sshape_plane_sizes(input_tiles input_vertex_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-950)

Source: [sokol_shape.h:539](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L539) · [sokol_shape.h:540](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L540) · [sokol_shape.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L540)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_861820bd17512a5b"></a>
## `sshape_position_vertex_attr_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_position_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Call shape [`sshape_position_vertex_attr_state`](../image.lm2#L60005):**

```lm2
image\gpu\sokol\sshape_position_vertex_attr_state(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1492)

Source: [sokol_shape.h:551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L551)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e2a9c9a18b8afa52"></a>
## `sshape_sphere_sizes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `slices` | `uint32_t` | Number of angular subdivisions around the shape. † |
| `stacks` | `uint32_t` | Number of subdivisions along the shape height or latitude. † |
| `vertex_size` | `size_t` | Size of one output vertex record in bytes. † |

**LMX result type:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_sphere_sizes ( uint32_t slices , uint32_t stacks , size_t vertex_size )
```

**Native result:** `sshape_sizes_t`.

**Call shape [`sshape_sphere_sizes`](../image.lm2#L58715):**

```lm2
image\gpu\sokol\sshape_sphere_sizes(input_slices input_stacks input_vertex_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-972)

Source: [sokol_shape.h:542](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L542) · [sokol_shape.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L542)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_02bef11f0222fa28"></a>
## `sshape_texcoord_vertex_attr_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_texcoord_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Call shape [`sshape_texcoord_vertex_attr_state`](../image.lm2#L60010):**

```lm2
image\gpu\sokol\sshape_texcoord_vertex_attr_state(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1510)

Source: [sokol_shape.h:553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L553)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5499efa6c64e373b"></a>
## `sshape_torus_sizes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sides` | `uint32_t` | Subdivision count around the torus tube. † |
| `rings` | `uint32_t` | Subdivision count around the torus central ring. † |
| `vertex_size` | `size_t` | Size of one output vertex record in bytes. † |

**LMX result type:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_torus_sizes ( uint32_t sides , uint32_t rings , size_t vertex_size )
```

**Native result:** `sshape_sizes_t`.

**Call shape [`sshape_torus_sizes`](../image.lm2#L58695):**

```lm2
image\gpu\sokol\sshape_torus_sizes(input_sides input_rings input_vertex_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-994)

Source: [sokol_shape.h:544](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L544) · [sokol_shape.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L544)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a106733f86649417"></a>
## `sshape_vertex_buffer_desc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_buffer_desc`.

```c
SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_vertex_buffer_desc ( const sshape_state_t * state )
```

**Native result:** `sg_buffer_desc`.

**Call shape [`sshape_vertex_buffer_desc`](../image.lm2#L59986):**

```lm2
image\gpu\sokol\sshape_vertex_buffer_desc(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1450)

Source: [sokol_shape.h:548](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L548)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_021e4618d078fe8c"></a>
## `sshape_vertex_buffer_layout_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_vertex_buffer_layout_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_buffer_layout_state sshape_vertex_buffer_layout_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_buffer_layout_state`.

**Call shape [`sshape_vertex_buffer_layout_state`](../image.lm2#L60019):**

```lm2
image\gpu\sokol\sshape_vertex_buffer_layout_state(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1485)

Source: [sokol_shape.h:550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L550)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a85b158b48f1748e"></a>
## `sshape_vertex_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `components` | `@const_sshape_optional_components_t` | Optional vertex components to include in each generated vertex record. † |

**LMX result type:** `size_t`.

```c
SOKOL_SHAPE_API_DECL size_t sshape_vertex_size ( const sshape_optional_components_t * components )
```

compute size of vertex given optional components

**Native result:** `size_t`.

**Call shape [`sshape_vertex_size`](../image.lm2#L59971):**

```lm2
image\gpu\sokol\sshape_vertex_size(input_components)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_shape.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-945)

Source: [sokol_shape.h:536](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L536) · [sokol_shape.h:537](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L537) · [sokol_shape.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L537)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_92a4a1aa930f5163"></a>
## `stm_diff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_ticks` | `uint64_t` | Later clock-tick timestamp. † |
| `old_ticks` | `uint64_t` | Earlier clock-tick timestamp. † |

**LMX result type:** `uint64_t`.

```c
SOKOL_TIME_API_DECL uint64_t stm_diff ( uint64_t new_ticks , uint64_t old_ticks )
```

**Native result:** `uint64_t`.

**Call shape [`stm_diff`](../image.lm2#L61832):**

```lm2
image\gpu\sokol\stm_diff(input_new_ticks input_old_ticks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_time.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-250)

Source: [sokol_time.h:130](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L130) · [sokol_time.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L130)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_766ba63b960c2ded"></a>
## `stm_laptime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `last_time` | `@uint64_t` | Previous timestamp, updated to the current timestamp after measuring the lap. † |

**LMX result type:** `uint64_t`.

```c
SOKOL_TIME_API_DECL uint64_t stm_laptime ( uint64_t * last_time )
```

**Native result:** `uint64_t`.

**Call shape [`stm_laptime`](../image.lm2#L60039):**

```lm2
image\gpu\sokol\stm_laptime(input_last_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_time.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-263)

Source: [sokol_time.h:132](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L132) · [sokol_time.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L132)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_eccd8e7cba61f777"></a>
## `stm_ms`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ticks` | `uint64_t` | Elapsed clock ticks to convert to the requested time unit. † |

**LMX result type:** `double`.

```c
SOKOL_TIME_API_DECL double stm_ms ( uint64_t ticks )
```

**Native result:** `double`.

**Call shape [`stm_ms`](../image.lm2#L61850):**

```lm2
image\gpu\sokol\stm_ms(input_ticks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_time.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-307)

Source: [sokol_time.h:135](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L135) · [sokol_time.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L135)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_c8173e9ca0ee1262"></a>
## `stm_now`

### Arguments

No arguments.

**LMX result type:** `uint64_t`.

```c
SOKOL_TIME_API_DECL uint64_t stm_now ( void )
```

**Native result:** `uint64_t`.

**Call shape [`stm_now`](../image.lm2#L59348):**

```lm2
image\gpu\sokol\stm_now()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_time.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-229)

Source: [sokol_time.h:129](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9a4884222a1a3e19"></a>
## `stm_ns`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ticks` | `uint64_t` | Elapsed clock ticks to convert to the requested time unit. † |

**LMX result type:** `double`.

```c
SOKOL_TIME_API_DECL double stm_ns ( uint64_t ticks )
```

**Native result:** `double`.

**Call shape [`stm_ns`](../image.lm2#L61855):**

```lm2
image\gpu\sokol\stm_ns(input_ticks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_time.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-315)

Source: [sokol_time.h:137](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L137) · [sokol_time.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L137)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9f09852af8c33a50"></a>
## `stm_round_to_common_refresh_rate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame_ticks` | `uint64_t` | Frame duration in ticks to round to a common display refresh interval. † |

**LMX result type:** `uint64_t`.

```c
SOKOL_TIME_API_DECL uint64_t stm_round_to_common_refresh_rate ( uint64_t frame_ticks )
```

**Native result:** `uint64_t`.

**Call shape [`stm_round_to_common_refresh_rate`](../image.lm2#L61821):**

```lm2
image\gpu\sokol\stm_round_to_common_refresh_rate(input_frame_ticks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_time.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-289)

Source: [sokol_time.h:133](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L133) · [sokol_time.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L133)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_73339a629a394836"></a>
## `stm_sec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ticks` | `uint64_t` | Elapsed clock ticks to convert to the requested time unit. † |

**LMX result type:** `double`.

```c
SOKOL_TIME_API_DECL double stm_sec ( uint64_t ticks )
```

**Native result:** `double`.

**Call shape [`stm_sec`](../image.lm2#L61860):**

```lm2
image\gpu\sokol\stm_sec(input_ticks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_time.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-303)

Source: [sokol_time.h:134](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L134) · [sokol_time.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L134)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b78c514d2e08d6aa"></a>
## `stm_setup`

### Arguments

No arguments.

```c
SOKOL_TIME_API_DECL void stm_setup ( void )
```

**Native result:** `void`.

**Call shape [`stm_setup`](../image.lm2#L59583):**

```lm2
image\gpu\sokol\stm_setup()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [sokol_time.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-211)

Source: [sokol_time.h:128](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L128)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_aa3bf4e26801c1a4"></a>
## `stm_since`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start_ticks` | `uint64_t` | Starting clock-tick timestamp from which elapsed time is measured. † |

**LMX result type:** `uint64_t`.

```c
SOKOL_TIME_API_DECL uint64_t stm_since ( uint64_t start_ticks )
```

**Native result:** `uint64_t`.

**Call shape [`stm_since`](../image.lm2#L61841):**

```lm2
image\gpu\sokol\stm_since(input_start_ticks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_time.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-259)

Source: [sokol_time.h:131](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L131) · [sokol_time.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L131)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e89aa00c0473c88d"></a>
## `stm_us`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ticks` | `uint64_t` | Elapsed clock ticks to convert to the requested time unit. † |

**LMX result type:** `double`.

```c
SOKOL_TIME_API_DECL double stm_us ( uint64_t ticks )
```

**Native result:** `double`.

**Call shape [`stm_us`](../image.lm2#L61865):**

```lm2
image\gpu\sokol\stm_us(input_ticks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sokol_time.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-311)

Source: [sokol_time.h:136](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L136) · [sokol_time.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L136)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)
