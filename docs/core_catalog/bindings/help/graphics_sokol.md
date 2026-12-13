# graphics:sokol — method reference

Pinned source version: `09558a100857`. License: zlib.

<a id="example"></a>
## LMX example · `sargs_num_args`

Initialize the Sokol argument parser with two options, `alpha=1` and `beta=2`, after the program name.

```lm2
OptionCount:
    return: int
    run:
        return: image\gpu\sokol\sargs_num_args()
```

The count is 2. The program name is excluded.

[`sargs_num_args`](#method-capi_e48bd3f1f2923583)

## Practical examples

- [Parse launch settings without a graphics window](#scenario-more_systems_sokol_arguments)

## Function examples

[`sapp_frame_duration`](#worked-capi_a6411ebad487be8d) · [`sapp_gl_is_gles`](#worked-capi_e07b2847eda459da) · [`sapp_heightf`](#worked-capi_92c9b5f64733519e) · [`sapp_html5_get_dropped_file_size`](#worked-capi_083771a9cc950cc0)

[`sapp_show_mouse`](#worked-capi_84398679bc19841f) · [`sapp_widthf`](#worked-capi_f96bdd372983d3d9) · [`sapp_win32_get_hwnd`](#worked-capi_25d842952495a37f) · [`sapp_x11_get_window`](#worked-capi_e2b0c3a3732168e4)

[`sargs_isvalid`](#worked-capi_222b6bf6e6ff7fc2) · [`scb_reset`](#worked-capi_f70805c15cb5d53d) · [`scb_submit`](#worked-capi_9473501d55c3ffb2) · [`sdtx_get_cleared_fmt_buffer`](#worked-capi_f5daf4dc9ed8cedf)

[`sfb_make_framebuffer`](#worked-capi_4bb429fb25b09e58) · [`sfb_resize`](#worked-capi_52e8da7ad0fd667e) · [`sfetch_handle_valid`](#worked-capi_a423a31cacd78c04) · [`sg_add_commit_listener`](#worked-capi_b1cea3acbd560b9f)

[`sg_dispatch_indirect`](#worked-capi_a79e48141c6eb60e) · [`sg_draw_indirect`](#worked-capi_9224b9376933d079) · [`sg_install_trace_hooks`](#worked-capi_fc707a7d40365aa3) · [`sg_isvalid`](#worked-capi_5ba9f62d7d2ec7ef)

[`sg_make_color_1i`](#worked-capi_847faeaf4c70010c) · [`sg_make_image`](#worked-capi_cce7d56c35ad349b) · [`sg_make_shader`](#worked-capi_85ba67e1db2b469a) · [`sg_query_buffer_size`](#worked-capi_5c8f02a8b41b6479)

[`sg_remove_commit_listener`](#worked-capi_31aaf36b0a60203d) · [`sg_seal_image`](#worked-capi_1f2fd7aa907fe1c5) · [`sg_stats_enabled`](#worked-capi_51fd64087da44d49) · [`sg_wgpu_queue`](#worked-capi_c0bac260a452ffbb)

[`sg_write_buffer_transient`](#worked-capi_e4308525245de0b6) · [`sgl_c1i`](#worked-capi_f47f52aeae8533b4) · [`sgl_deg`](#worked-capi_1b1e43f67d853d6d) · [`sgl_make_context`](#worked-capi_2424232952d893dd)

[`sgl_make_pipeline`](#worked-capi_4e0c25d81ab4eef2) · [`sgl_matrix_mode_texture`](#worked-capi_fe1209c2f68adfdf) · [`sgl_num_vertices`](#worked-capi_1f329286b6de9c34) · [`sgl_point_size`](#worked-capi_ef167be65ddc6c34)

[`sgl_t2f`](#worked-capi_73998d482e47d47d) · [`sgl_texture`](#worked-capi_63736a25f4896659) · [`sgl_v2f`](#worked-capi_ee0973f9dfade5ca) · [`smemtrack_info`](#worked-capi_10e912279224607b)

[`sokol_main`](#worked-capi_88f4db49a709e7eb) · [`sshape_vertex_size`](#worked-capi_a85b158b48f1748e) · [`stm_round_to_common_refresh_rate`](#worked-capi_9f09852af8c33a50)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_d8a3397a06caea26"></a>
## `lmx_sokol_compiled_backend`

The compiled API, queryable before the host creates a context/device. Upstream sg_query_backend() instead describes initialized sg_setup state.

### Arguments

No arguments.

**LMX result type:** `sg_backend`.

```c
sg_backend lmx_sokol_compiled_backend ( void )
```

**Native result:** `sg_backend`.

**Call shape [`lmx_sokol_compiled_backend`](../image.lm2#L56954):**

```lm2
image\gpu\sokol\lmx_sokol_compiled_backend()
```

**C implementation:** [sokol_renderer.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Fsrc%2Fsokol_renderer.c&lang=en#line-9)

Source: [lmx_sokol_backend.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=en#line-7) · [LMX adapter: image.lm2:56947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56947) · [lmx_sokol_backend.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=en#line-9) · [LMX adapter: image.lm2:56947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56947)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ea5fcb05c0ab645d"></a>
## `sapp_acquire_swapchain`

acquire swapchain info for the next swapchain render pass, call exactly once per frame

### Arguments

No arguments.

**LMX result type:** `sapp_swapchain`.

```c
SOKOL_APP_API_DECL sapp_swapchain sapp_acquire_swapchain ( void )
```

**Native result:** `sapp_swapchain`.

**Call shape [`sapp_acquire_swapchain`](../image.lm2#L56879):**

```lm2
image\gpu\sokol\sapp_acquire_swapchain()
```

**Implementation in header:** [sokol_app.h:15066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15066) · [LMX adapter: image.lm2:56873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56873)

Source: [sokol_app.h:2200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2200) · [LMX adapter: image.lm2:56873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56873) · [sokol_app.h:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2201) · [LMX adapter: image.lm2:56873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56873)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2201 (sokol: sapp_acquire_swapchain)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2201) · [LMX adapter: image.lm2:56873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56873)


<a id="method-capi_0dc38fbfb164aaeb"></a>
## `sapp_android_get_native_activity`

Android: get native activity handle

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_android_get_native_activity ( void )
```

**Native result:** `const void *`.

**Call shape [`sapp_android_get_native_activity`](../image.lm2#L56528):**

```lm2
image\gpu\sokol\sapp_android_get_native_activity()
```

**Implementation in header:** [sokol_app.h:15221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15221) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_app.h:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2316) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2317) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2317 (sokol: sapp_android_get_native_activity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2317) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_1caa34253c77e7de"></a>
## `sapp_android_get_native_window`

Android: get native window handle

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_android_get_native_window ( void )
```

**Native result:** `const void *`.

**Call shape [`sapp_android_get_native_window`](../image.lm2#L56534):**

```lm2
image\gpu\sokol\sapp_android_get_native_window()
```

**Implementation in header:** [sokol_app.h:15231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15231) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_app.h:2318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2318) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2319) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2319 (sokol: sapp_android_get_native_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2319) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_4280226fe6e1f2d1"></a>
## `sapp_bind_mouse_cursor_image`

associate a custom mouse cursor image to a sapp_mouse_cursor enum entry

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Mouse cursor slot selected by its sapp_mouse_cursor value. † |
| `desc` | `const: @sapp_image_desc` | Image dimensions, pixel data and hotspot information for the custom cursor. † |

**LMX result type:** `sapp_mouse_cursor`.

```c
SOKOL_APP_API_DECL sapp_mouse_cursor sapp_bind_mouse_cursor_image ( sapp_mouse_cursor cursor , const sapp_image_desc * desc )
```

**Native result:** `sapp_mouse_cursor`.

**Call shape [`sapp_bind_mouse_cursor_image`](../image.lm2#L56047):**

```lm2
image\gpu\sokol\sapp_bind_mouse_cursor_image(input_cursor input_desc)
```

**Implementation in header:** [sokol_app.h:14823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14823) · [LMX adapter: image.lm2:56039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56039)

Source: [sokol_app.h:2243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2243) · [LMX adapter: image.lm2:56039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56039) · [sokol_app.h:2244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2244) · [LMX adapter: image.lm2:56039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56039) · [sokol_app.h:2244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2244) · [LMX adapter: image.lm2:56039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56039)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2244 (sokol: sapp_bind_mouse_cursor_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2244) · [LMX adapter: image.lm2:56039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56039)


<a id="method-capi_20d3718a1efdda46"></a>
## `sapp_cancel_quit`

cancel a pending quit (when SAPP_EVENTTYPE_QUIT_REQUESTED has been received)

### Arguments

No arguments.

```c
SOKOL_APP_API_DECL void sapp_cancel_quit ( void )
```

**Native result:** `void`.

**Call shape [`sapp_cancel_quit`](../image.lm2#L57116):**

```lm2
image\gpu\sokol\sapp_cancel_quit()
```

**Implementation in header:** [sokol_app.h:14882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14882) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_app.h:2253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2253) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_app.h:2254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2254) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2254 (sokol: sapp_cancel_quit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2254) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_c82c74ae38032841"></a>
## `sapp_color_format`

get default framebuffer color pixel format

### Arguments

No arguments.

**LMX result type:** `sapp_pixel_format`.

```c
SOKOL_APP_API_DECL sapp_pixel_format sapp_color_format ( void )
```

**Native result:** `sapp_pixel_format`.

**Call shape [`sapp_color_format`](../image.lm2#L56864):**

```lm2
image\gpu\sokol\sapp_color_format()
```

**Implementation in header:** [sokol_app.h:14632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14632) · [LMX adapter: image.lm2:56858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56858)

Source: [sokol_app.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2213) · [LMX adapter: image.lm2:56858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56858) · [sokol_app.h:2214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2214) · [LMX adapter: image.lm2:56858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56858)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2214 (sokol: sapp_color_format)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2214) · [LMX adapter: image.lm2:56858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56858)


<a id="method-capi_80674dcc4a1400e8"></a>
## `sapp_consume_event`

call from inside event callback to consume the current event (don't forward to platform)

### Arguments

No arguments.

```c
SOKOL_APP_API_DECL void sapp_consume_event ( void )
```

**Native result:** `void`.

**Call shape [`sapp_consume_event`](../image.lm2#L57122):**

```lm2
image\gpu\sokol\sapp_consume_event()
```

**Implementation in header:** [sokol_app.h:14890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14890) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_app.h:2257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2257) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_app.h:2258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2258) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2258 (sokol: sapp_consume_event)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2258) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_56db0f47188acfa0"></a>
## `sapp_d3d11_get_swap_chain`

D3D11: get pointer to IDXGISwapChain object

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_d3d11_get_swap_chain ( void )
```

**Native result:** `const void *`.

**Call shape [`sapp_d3d11_get_swap_chain`](../image.lm2#L56540):**

```lm2
image\gpu\sokol\sapp_d3d11_get_swap_chain()
```

**Implementation in header:** [sokol_app.h:15161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15161) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_app.h:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2298) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2299) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2299 (sokol: sapp_d3d11_get_swap_chain)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2299) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_fa045acd9bd93e4f"></a>
## `sapp_depth_format`

get default framebuffer depth pixel format

### Arguments

No arguments.

**LMX result type:** `sapp_pixel_format`.

```c
SOKOL_APP_API_DECL sapp_pixel_format sapp_depth_format ( void )
```

**Native result:** `sapp_pixel_format`.

**Call shape [`sapp_depth_format`](../image.lm2#L56870):**

```lm2
image\gpu\sokol\sapp_depth_format()
```

**Implementation in header:** [sokol_app.h:14701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14701) · [LMX adapter: image.lm2:56858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56858)

Source: [sokol_app.h:2215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2215) · [LMX adapter: image.lm2:56858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56858) · [sokol_app.h:2216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2216) · [LMX adapter: image.lm2:56858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56858)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2216 (sokol: sapp_depth_format)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2216) · [LMX adapter: image.lm2:56858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56858)


<a id="method-capi_9080c6cabed50b03"></a>
## `sapp_dpi_scale`

returns the dpi scaling factor (window pixels to framebuffer pixels)

### Arguments

No arguments.

**LMX result type:** `float`.

```c
SOKOL_APP_API_DECL float sapp_dpi_scale ( void )
```

**Native result:** `float`.

**Call shape [`sapp_dpi_scale`](../image.lm2#L56672):**

```lm2
image\gpu\sokol\sapp_dpi_scale()
```

**Implementation in header:** [sokol_app.h:14713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14713) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)

Source: [sokol_app.h:2221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2221) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666) · [sokol_app.h:2222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2222) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2222 (sokol: sapp_dpi_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2222) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)


<a id="method-capi_88a795716111079c"></a>
## `sapp_egl_get_context`

EGL: get EGLContext object

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_egl_get_context ( void )
```

**Native result:** `const void *`.

**Call shape [`sapp_egl_get_context`](../image.lm2#L56546):**

```lm2
image\gpu\sokol\sapp_egl_get_context()
```

**Implementation in header:** [sokol_app.h:14728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14728) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_app.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2283) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2284) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2284 (sokol: sapp_egl_get_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2284) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_2e1b6fe12d0bd646"></a>
## `sapp_egl_get_display`

EGL: get EGLDisplay object

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_egl_get_display ( void )
```

**Native result:** `const void *`.

**Call shape [`sapp_egl_get_display`](../image.lm2#L56552):**

```lm2
image\gpu\sokol\sapp_egl_get_display()
```

**Implementation in header:** [sokol_app.h:14717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14717) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_app.h:2281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2281) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2282) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2282 (sokol: sapp_egl_get_display)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2282) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_8f6d09523ef35872"></a>
## `sapp_frame_count`

get the current frame counter (for comparison with sapp_event.frame_count)

### Arguments

No arguments.

**LMX result type:** `uint64_t`.

```c
SOKOL_APP_API_DECL uint64_t sapp_frame_count ( void )
```

**Native result:** `uint64_t`.

**Call shape [`sapp_frame_count`](../image.lm2#L57103):**

```lm2
image\gpu\sokol\sapp_frame_count()
```

**Implementation in header:** [sokol_app.h:14591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14591) · [LMX adapter: image.lm2:57097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57097)

Source: [sokol_app.h:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2259) · [LMX adapter: image.lm2:57097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57097) · [sokol_app.h:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2260) · [LMX adapter: image.lm2:57097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57097)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2260 (sokol: sapp_frame_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2260) · [LMX adapter: image.lm2:57097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57097)


<a id="method-capi_a6411ebad487be8d"></a>
## `sapp_frame_duration`

get an averaged/smoothed frame duration in seconds

### Arguments

No arguments.

**LMX result type:** `double`.

```c
SOKOL_APP_API_DECL double sapp_frame_duration ( void )
```

**Native result:** `double`.

**Call shape [`sapp_frame_duration`](../image.lm2#L56657):**

```lm2
image\gpu\sokol\sapp_frame_duration()
```

<a id="worked-capi_a6411ebad487be8d"></a>
**LMX example · `sapp_frame_duration`**

Convert average frame duration from seconds to milliseconds.

```lm2
double: seconds := image\gpu\sokol\sapp_frame_duration(), milliseconds := seconds * 1000.0
```

At 60 frames per second each frame takes about 16.67 ms.

**Implementation in header:** [sokol_app.h:14595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14595) · [LMX adapter: image.lm2:56651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56651)

Source: [sokol_app.h:2261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2261) · [LMX adapter: image.lm2:56651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56651) · [sokol_app.h:2262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2262) · [LMX adapter: image.lm2:56651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56651)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2262 (sokol: sapp_frame_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2262) · [LMX adapter: image.lm2:56651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56651)


<a id="method-capi_27d99a95fa7349c7"></a>
## `sapp_frame_duration_unfiltered`

get 'raw' unfiltered frame duration in seconds

### Arguments

No arguments.

**LMX result type:** `double`.

```c
SOKOL_APP_API_DECL double sapp_frame_duration_unfiltered ( void )
```

**Native result:** `double`.

**Call shape [`sapp_frame_duration_unfiltered`](../image.lm2#L56663):**

```lm2
image\gpu\sokol\sapp_frame_duration_unfiltered()
```

**Implementation in header:** [sokol_app.h:14612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14612) · [LMX adapter: image.lm2:56651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56651)

Source: [sokol_app.h:2263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2263) · [LMX adapter: image.lm2:56651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56651) · [sokol_app.h:2264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2264) · [LMX adapter: image.lm2:56651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56651)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2264 (sokol: sapp_frame_duration_unfiltered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2264) · [LMX adapter: image.lm2:56651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56651)


<a id="method-capi_f719405f94d55f13"></a>
## `sapp_get_clipboard_string`

read string from clipboard (usually during SAPP_EVENTTYPE_CLIPBOARD_PASTED)

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
SOKOL_APP_API_DECL const char * sapp_get_clipboard_string ( void )
```

**Native result:** `const char *`.

**Call shape [`sapp_get_clipboard_string`](../image.lm2#L56519):**

```lm2
image\gpu\sokol\sapp_get_clipboard_string()
```

**Implementation in header:** [sokol_app.h:14914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14914) · [LMX adapter: image.lm2:56513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56513)

Source: [sokol_app.h:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2267) · [LMX adapter: image.lm2:56513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56513) · [sokol_app.h:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2268) · [LMX adapter: image.lm2:56513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56513)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2268 (sokol: sapp_get_clipboard_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2268) · [LMX adapter: image.lm2:56513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56513)


<a id="method-capi_f67e8a425105e334"></a>
## `sapp_get_dropped_file_path`

gets the dropped file paths

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `index` | `int` | Index of a file in the most recent file-drop event. † |

**LMX result type:** `const: @char`.

```c
SOKOL_APP_API_DECL const char * sapp_get_dropped_file_path ( int index )
```

**Native result:** `const char *`.

**Call shape [`sapp_get_dropped_file_path`](../image.lm2#L55529):**

```lm2
image\gpu\sokol\sapp_get_dropped_file_path(input_index)
```

**Implementation in header:** [sokol_app.h:14979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14979) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523)

Source: [sokol_app.h:2275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2275) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523) · [sokol_app.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2276) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523) · [sokol_app.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2276) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2276 (sokol: sapp_get_dropped_file_path)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2276) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523)


<a id="method-capi_7fd7ba67608b0f7f"></a>
## `sapp_get_environment`

get runtime environment information

### Arguments

No arguments.

**LMX result type:** `sapp_environment`.

```c
SOKOL_APP_API_DECL sapp_environment sapp_get_environment ( void )
```

**Native result:** `sapp_environment`.

**Call shape [`sapp_get_environment`](../image.lm2#L56846):**

```lm2
image\gpu\sokol\sapp_get_environment()
```

**Implementation in header:** [sokol_app.h:15040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15040) · [LMX adapter: image.lm2:56840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56840)

Source: [sokol_app.h:2198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2198) · [LMX adapter: image.lm2:56840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56840) · [sokol_app.h:2199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2199) · [LMX adapter: image.lm2:56840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56840)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2199 (sokol: sapp_get_environment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2199) · [LMX adapter: image.lm2:56840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56840)


<a id="method-capi_37d26a94174446af"></a>
## `sapp_get_mouse_cursor`

get current mouse cursor type

### Arguments

No arguments.

**LMX result type:** `sapp_mouse_cursor`.

```c
SOKOL_APP_API_DECL sapp_mouse_cursor sapp_get_mouse_cursor ( void )
```

**Native result:** `sapp_mouse_cursor`.

**Call shape [`sapp_get_mouse_cursor`](../image.lm2#L56855):**

```lm2
image\gpu\sokol\sapp_get_mouse_cursor()
```

**Implementation in header:** [sokol_app.h:14819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14819) · [LMX adapter: image.lm2:56849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56849)

Source: [sokol_app.h:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2241) · [LMX adapter: image.lm2:56849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56849) · [sokol_app.h:2242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2242) · [LMX adapter: image.lm2:56849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56849)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2242 (sokol: sapp_get_mouse_cursor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2242) · [LMX adapter: image.lm2:56849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56849)


<a id="method-capi_4a53f0adacf3d09f"></a>
## `sapp_get_num_dropped_files`

gets the total number of dropped files (after an SAPP_EVENTTYPE_FILES_DROPPED event)

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_get_num_dropped_files ( void )
```

**Native result:** `int`.

**Call shape [`sapp_get_num_dropped_files`](../image.lm2#L56693):**

```lm2
image\gpu\sokol\sapp_get_num_dropped_files()
```

**Implementation in header:** [sokol_app.h:14972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14972) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

Source: [sokol_app.h:2273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2273) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687) · [sokol_app.h:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2274) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2274 (sokol: sapp_get_num_dropped_files)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2274) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)


<a id="method-capi_c4b7cf648a223473"></a>
## `sapp_gl_get_major_version`

GL: get major version

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_gl_get_major_version ( void )
```

**Native result:** `int`.

**Call shape [`sapp_gl_get_major_version`](../image.lm2#L56699):**

```lm2
image\gpu\sokol\sapp_gl_get_major_version()
```

**Implementation in header:** [sokol_app.h:15179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15179) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

Source: [sokol_app.h:2304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2304) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687) · [sokol_app.h:2305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2305) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2305 (sokol: sapp_gl_get_major_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2305) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)


<a id="method-capi_5f5665eced2a0e2a"></a>
## `sapp_gl_get_minor_version`

GL: get minor version

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_gl_get_minor_version ( void )
```

**Native result:** `int`.

**Call shape [`sapp_gl_get_minor_version`](../image.lm2#L56705):**

```lm2
image\gpu\sokol\sapp_gl_get_minor_version()
```

**Implementation in header:** [sokol_app.h:15188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15188) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

Source: [sokol_app.h:2306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2306) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687) · [sokol_app.h:2307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2307) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2307 (sokol: sapp_gl_get_minor_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2307) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)


<a id="method-capi_e07b2847eda459da"></a>
## `sapp_gl_is_gles`

GL: return true if the context is GLES

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_gl_is_gles ( void )
```

**Native result:** `bool`.

**Call shape [`sapp_gl_is_gles`](../image.lm2#L56761):**

```lm2
image\gpu\sokol\sapp_gl_is_gles()
```

<a id="worked-capi_e07b2847eda459da"></a>
**LMX example · `sapp_gl_is_gles`**

Record the answer from `sapp_gl_is_gles` and count true results.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sapp_gl_is_gles()
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [sokol_app.h:15197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15197) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

Source: [sokol_app.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2308) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755) · [sokol_app.h:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2309) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2309 (sokol: sapp_gl_is_gles)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2309) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)


<a id="method-capi_49df59d9cce996ad"></a>
## `sapp_height`

returns the current framebuffer height in pixels

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_height ( void )
```

**Native result:** `int`.

**Call shape [`sapp_height`](../image.lm2#L56711):**

```lm2
image\gpu\sokol\sapp_height()
```

**Implementation in header:** [sokol_app.h:14624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14624) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

Source: [sokol_app.h:2209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2209) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687) · [sokol_app.h:2210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2210) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2210 (sokol: sapp_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2210) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)


<a id="method-capi_92c9b5f64733519e"></a>
## `sapp_heightf`

same as sapp_height(), but returns float

### Arguments

No arguments.

**LMX result type:** `float`.

```c
SOKOL_APP_API_DECL float sapp_heightf ( void )
```

**Native result:** `float`.

**Call shape [`sapp_heightf`](../image.lm2#L56678):**

```lm2
image\gpu\sokol\sapp_heightf()
```

<a id="worked-capi_92c9b5f64733519e"></a>
**LMX example · `sapp_heightf`**

Divide the screen horizontally between two players.

```lm2
float: height := image\gpu\sokol\sapp_heightf(), halfHeight := height / 2.0
```

At 1080 pixels high, each view gets 540 pixels.

**Implementation in header:** [sokol_app.h:14628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14628) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)

Source: [sokol_app.h:2211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2211) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666) · [sokol_app.h:2212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2212) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2212 (sokol: sapp_heightf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2212) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)


<a id="method-capi_61014fbc9ed4db07"></a>
## `sapp_high_dpi`

returns true when high_dpi was requested and actually running in a high-dpi scenario

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_high_dpi ( void )
```

**Native result:** `bool`.

**Call shape [`sapp_high_dpi`](../image.lm2#L56767):**

```lm2
image\gpu\sokol\sapp_high_dpi()
```

**Implementation in header:** [sokol_app.h:14709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14709) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

Source: [sokol_app.h:2219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2219) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755) · [sokol_app.h:2220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2220) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2220 (sokol: sapp_high_dpi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2220) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)


<a id="method-capi_115d6c5f6c6f923e"></a>
## `sapp_html5_ask_leave_site`

HTML5: enable or disable the hardwired "Leave Site?" dialog box

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ask` | `native_bool` | Whether the browser should ask before leaving the page. † |

```c
SOKOL_APP_API_DECL void sapp_html5_ask_leave_site ( bool ask )
```

**Native result:** `void`.

**Call shape [`sapp_html5_ask_leave_site`](../image.lm2#L56485):**

```lm2
image\gpu\sokol\sapp_html5_ask_leave_site(input_ask)
```

**Implementation in header:** [sokol_app.h:15239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15239) · [LMX adapter: image.lm2:56480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56480)

Source: [sokol_app.h:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2286) · [LMX adapter: image.lm2:56480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56480) · [sokol_app.h:2287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2287) · [LMX adapter: image.lm2:56480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56480) · [sokol_app.h:2287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2287) · [LMX adapter: image.lm2:56480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56480)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2287 (sokol: sapp_html5_ask_leave_site)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2287) · [LMX adapter: image.lm2:56480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56480)


<a id="method-capi_f9c702824701754a"></a>
## `sapp_html5_fetch_dropped_file`

HTML5: asynchronously load the content of a dropped file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `request` | `const: @sapp_html5_fetch_request` | Dropped-file fetch request specifying the file, destination buffer and completion callback. † |

```c
SOKOL_APP_API_DECL void sapp_html5_fetch_dropped_file ( const sapp_html5_fetch_request * request )
```

**Native result:** `void`.

**Call shape [`sapp_html5_fetch_dropped_file`](../image.lm2#L57374):**

```lm2
image\gpu\sokol\sapp_html5_fetch_dropped_file(input_request)
```

**Implementation in header:** [sokol_app.h:15004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15004) · [LMX adapter: image.lm2:57368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57368)

Source: [sokol_app.h:2290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2290) · [LMX adapter: image.lm2:57368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57368) · [sokol_app.h:2291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2291) · [LMX adapter: image.lm2:57368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57368) · [sokol_app.h:2291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2291) · [LMX adapter: image.lm2:57368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57368)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2291 (sokol: sapp_html5_fetch_dropped_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2291) · [LMX adapter: image.lm2:57368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57368)


<a id="method-capi_083771a9cc950cc0"></a>
## `sapp_html5_get_dropped_file_size`

HTML5: get byte size of a dropped file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `index` | `int` | Index of a file in the most recent file-drop event. † |

**LMX result type:** `uint32_t`.

```c
SOKOL_APP_API_DECL uint32_t sapp_html5_get_dropped_file_size ( int index )
```

**Native result:** `uint32_t`.

**Call shape [`sapp_html5_get_dropped_file_size`](../image.lm2#L55551):**

```lm2
image\gpu\sokol\sapp_html5_get_dropped_file_size(input_index)
```

<a id="worked-capi_083771a9cc950cc0"></a>
**LMX example · `sapp_html5_get_dropped_file_size`**

Compare the result of `sapp_html5_get_dropped_file_size` with a threshold of 16, including the boundary.

```lm2
uint32_t: measured := image\gpu\sokol\sapp_html5_get_dropped_file_size(index)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [sokol_app.h:14991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14991) · [LMX adapter: image.lm2:55545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55545)

Source: [sokol_app.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2288) · [LMX adapter: image.lm2:55545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55545) · [sokol_app.h:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2289) · [LMX adapter: image.lm2:55545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55545) · [sokol_app.h:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2289) · [LMX adapter: image.lm2:55545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55545)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2289 (sokol: sapp_html5_get_dropped_file_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2289) · [LMX adapter: image.lm2:55545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55545)


<a id="method-capi_c6812a963cca1085"></a>
## `sapp_ios_get_window`

iOS: get bridged pointer to iOS UIWindow

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_ios_get_window ( void )
```

**Native result:** `const void *`.

**Call shape [`sapp_ios_get_window`](../image.lm2#L56558):**

```lm2
image\gpu\sokol\sapp_ios_get_window()
```

**Implementation in header:** [sokol_app.h:15151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15151) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_app.h:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2295) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2296) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2296 (sokol: sapp_ios_get_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2296) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_a8952dcd462fe061"></a>
## `sapp_is_fullscreen`

query fullscreen mode

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_is_fullscreen ( void )
```

**Native result:** `bool`.

**Call shape [`sapp_is_fullscreen`](../image.lm2#L56773):**

```lm2
image\gpu\sokol\sapp_is_fullscreen()
```

**Implementation in header:** [sokol_app.h:14753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14753) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

Source: [sokol_app.h:2227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2227) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755) · [sokol_app.h:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2228) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2228 (sokol: sapp_is_fullscreen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2228) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)


<a id="method-capi_8258145ffae37235"></a>
## `sapp_isvalid`

returns true after sokol-app has been initialized

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_isvalid ( void )
```

**Native result:** `bool`.

**Call shape [`sapp_isvalid`](../image.lm2#L56779):**

```lm2
image\gpu\sokol\sapp_isvalid()
```

**Implementation in header:** [sokol_app.h:14579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14579) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

Source: [sokol_app.h:2203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2203) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755) · [sokol_app.h:2204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2204) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2204 (sokol: sapp_isvalid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2204) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)


<a id="method-capi_09b7d6954ccbf63e"></a>
## `sapp_keyboard_shown`

return true if the mobile device onscreen keyboard is currently shown

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_keyboard_shown ( void )
```

**Native result:** `bool`.

**Call shape [`sapp_keyboard_shown`](../image.lm2#L56785):**

```lm2
image\gpu\sokol\sapp_keyboard_shown()
```

**Implementation in header:** [sokol_app.h:14749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14749) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

Source: [sokol_app.h:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2225) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755) · [sokol_app.h:2226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2226) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2226 (sokol: sapp_keyboard_shown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2226) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)


<a id="method-capi_ba882ce11468e55a"></a>
## `sapp_lock_mouse`

enable/disable mouse-pointer-lock mode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lock` | `native_bool` | Whether to capture and lock the mouse cursor. † |

```c
SOKOL_APP_API_DECL void sapp_lock_mouse ( bool lock )
```

**Native result:** `void`.

**Call shape [`sapp_lock_mouse`](../image.lm2#L56494):**

```lm2
image\gpu\sokol\sapp_lock_mouse(input_lock)
```

**Implementation in header:** [sokol_app.h:14794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14794) · [LMX adapter: image.lm2:56489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56489)

Source: [sokol_app.h:2235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2235) · [LMX adapter: image.lm2:56489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56489) · [sokol_app.h:2236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2236) · [LMX adapter: image.lm2:56489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56489) · [sokol_app.h:2236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2236) · [LMX adapter: image.lm2:56489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56489)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2236 (sokol: sapp_lock_mouse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2236) · [LMX adapter: image.lm2:56489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56489)


<a id="method-capi_cb8db6d5b7fc4ce9"></a>
## `sapp_macos_get_window`

macOS: get bridged pointer to macOS NSWindow

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_macos_get_window ( void )
```

**Native result:** `const void *`.

**Call shape [`sapp_macos_get_window`](../image.lm2#L56564):**

```lm2
image\gpu\sokol\sapp_macos_get_window()
```

**Implementation in header:** [sokol_app.h:15141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15141) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_app.h:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2293) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2294) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2294 (sokol: sapp_macos_get_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2294) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_855b2eeaa5fe6064"></a>
## `sapp_mouse_locked`

return true if in mouse-pointer-lock mode (this may toggle a few frames later)

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_mouse_locked ( void )
```

**Native result:** `bool`.

**Call shape [`sapp_mouse_locked`](../image.lm2#L56791):**

```lm2
image\gpu\sokol\sapp_mouse_locked()
```

**Implementation in header:** [sokol_app.h:14808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14808) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

Source: [sokol_app.h:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2237) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755) · [sokol_app.h:2238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2238) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2238 (sokol: sapp_mouse_locked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2238) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)


<a id="method-capi_6c5c5270c1bb6cbc"></a>
## `sapp_mouse_shown`

show or hide the mouse cursor

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_mouse_shown ( void )
```

**Native result:** `bool`.

**Call shape [`sapp_mouse_shown`](../image.lm2#L56797):**

```lm2
image\gpu\sokol\sapp_mouse_shown()
```

**Implementation in header:** [sokol_app.h:14790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14790) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

Source: [sokol_app.h:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2233) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755) · [sokol_app.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2234) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2234 (sokol: sapp_mouse_shown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2234) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)


<a id="method-capi_8357d0cbe844e672"></a>
## `sapp_query_desc`

return a copy of the sapp_desc structure

### Arguments

No arguments.

**LMX result type:** `sapp_desc`.

```c
SOKOL_APP_API_DECL sapp_desc sapp_query_desc ( void )
```

**Native result:** `sapp_desc`.

**Call shape [`sapp_query_desc`](../image.lm2#L56837):**

```lm2
image\gpu\sokol\sapp_query_desc()
```

**Implementation in header:** [sokol_app.h:14587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14587) · [LMX adapter: image.lm2:56831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56831)

Source: [sokol_app.h:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2249) · [LMX adapter: image.lm2:56831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56831) · [sokol_app.h:2250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2250) · [LMX adapter: image.lm2:56831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56831)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2250 (sokol: sapp_query_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2250) · [LMX adapter: image.lm2:56831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56831)


<a id="method-capi_490a09576b9fb415"></a>
## `sapp_quit`

initiate a "hard quit" (quit application without sending SAPP_EVENTTYPE_QUIT_REQUESTED)

### Arguments

No arguments.

```c
SOKOL_APP_API_DECL void sapp_quit ( void )
```

**Native result:** `void`.

**Call shape [`sapp_quit`](../image.lm2#L57128):**

```lm2
image\gpu\sokol\sapp_quit()
```

**Implementation in header:** [sokol_app.h:14886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14886) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_app.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2255) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_app.h:2256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2256) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2256 (sokol: sapp_quit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2256) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_da473aa61e98e4e4"></a>
## `sapp_request_quit`

initiate a "soft quit" (sends SAPP_EVENTTYPE_QUIT_REQUESTED)

### Arguments

No arguments.

```c
SOKOL_APP_API_DECL void sapp_request_quit ( void )
```

**Native result:** `void`.

**Call shape [`sapp_request_quit`](../image.lm2#L57134):**

```lm2
image\gpu\sokol\sapp_request_quit()
```

**Implementation in header:** [sokol_app.h:14878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14878) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_app.h:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2251) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_app.h:2252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2252) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2252 (sokol: sapp_request_quit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2252) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_235e5a78a9c0715a"></a>
## `sapp_run`

special run-function for SOKOL_NO_ENTRY (in standard mode this is an empty stub)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sapp_desc` | Prepared Sokol application configuration supplied to this operation. † |

```c
SOKOL_APP_API_DECL void sapp_run ( const sapp_desc * desc )
```

**Native result:** `void`.

**Call shape [`sapp_run`](../image.lm2#L57363):**

```lm2
image\gpu\sokol\sapp_run(input_desc)
```

**Implementation in header — source variants:** [sokol_app.h:14548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14548) · [LMX adapter: image.lm2:57358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57358) · [sokol_app.h:14574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14574) · [LMX adapter: image.lm2:57358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57358)

Source: [sokol_app.h:2278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2278) · [LMX adapter: image.lm2:57358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57358) · [sokol_app.h:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2279) · [LMX adapter: image.lm2:57358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57358)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2279 (sokol: sapp_run)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2279) · [LMX adapter: image.lm2:57358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57358)


<a id="method-capi_0d9435c8130395e8"></a>
## `sapp_sample_count`

get default framebuffer sample count

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_sample_count ( void )
```

**Native result:** `int`.

**Call shape [`sapp_sample_count`](../image.lm2#L56717):**

```lm2
image\gpu\sokol\sapp_sample_count()
```

**Implementation in header:** [sokol_app.h:14705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14705) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

Source: [sokol_app.h:2217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2217) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687) · [sokol_app.h:2218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2218) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2218 (sokol: sapp_sample_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2218) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)


<a id="method-capi_8876c61ce2715fb6"></a>
## `sapp_set_clipboard_string`

write string into clipboard

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |

```c
SOKOL_APP_API_DECL void sapp_set_clipboard_string ( const char * str )
```

**Native result:** `void`.

**Call shape [`sapp_set_clipboard_string`](../image.lm2#L55046):**

```lm2
image\gpu\sokol\sapp_set_clipboard_string(input_str)
```

**Implementation in header:** [sokol_app.h:14895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14895) · [LMX adapter: image.lm2:55041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041)

Source: [sokol_app.h:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2265) · [LMX adapter: image.lm2:55041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041) · [sokol_app.h:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2266) · [LMX adapter: image.lm2:55041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2266 (sokol: sapp_set_clipboard_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2266) · [LMX adapter: image.lm2:55041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041)


<a id="method-capi_64fc134a29f79b1f"></a>
## `sapp_set_icon`

set the window icon (only on Windows and Linux)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `icon_desc` | `const: @sapp_icon_desc` | Application icon images and their pixel data. † |

```c
SOKOL_APP_API_DECL void sapp_set_icon ( const sapp_icon_desc * icon_desc )
```

**Native result:** `void`.

**Call shape [`sapp_set_icon`](../image.lm2#L57384):**

```lm2
image\gpu\sokol\sapp_set_icon(input_icon_desc)
```

**Implementation in header:** [sokol_app.h:14944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14944) · [LMX adapter: image.lm2:57379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57379)

Source: [sokol_app.h:2271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2271) · [LMX adapter: image.lm2:57379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57379) · [sokol_app.h:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2272) · [LMX adapter: image.lm2:57379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57379) · [sokol_app.h:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2272) · [LMX adapter: image.lm2:57379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57379)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2272 (sokol: sapp_set_icon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2272) · [LMX adapter: image.lm2:57379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57379)


<a id="method-capi_4f9a788a55e2a66d"></a>
## `sapp_set_mouse_cursor`

set mouse cursor type

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Mouse cursor slot selected by its sapp_mouse_cursor value. † |

```c
SOKOL_APP_API_DECL void sapp_set_mouse_cursor ( sapp_mouse_cursor cursor )
```

**Native result:** `void`.

**Call shape [`sapp_set_mouse_cursor`](../image.lm2#L57891):**

```lm2
image\gpu\sokol\sapp_set_mouse_cursor(input_cursor)
```

**Implementation in header:** [sokol_app.h:14812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14812) · [LMX adapter: image.lm2:57886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)

Source: [sokol_app.h:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2239) · [LMX adapter: image.lm2:57886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886) · [sokol_app.h:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2240) · [LMX adapter: image.lm2:57886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886) · [sokol_app.h:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2240) · [LMX adapter: image.lm2:57886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2240 (sokol: sapp_set_mouse_cursor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2240) · [LMX adapter: image.lm2:57886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)


<a id="method-capi_a16182cb1264fa3c"></a>
## `sapp_set_window_title`

set the window title (only on desktop platforms)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |

```c
SOKOL_APP_API_DECL void sapp_set_window_title ( const char * str )
```

**Native result:** `void`.

**Call shape [`sapp_set_window_title`](../image.lm2#L55052):**

```lm2
image\gpu\sokol\sapp_set_window_title(input_str)
```

**Implementation in header:** [sokol_app.h:14932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14932) · [LMX adapter: image.lm2:55041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041)

Source: [sokol_app.h:2269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2269) · [LMX adapter: image.lm2:55041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041) · [sokol_app.h:2270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2270) · [LMX adapter: image.lm2:55041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2270 (sokol: sapp_set_window_title)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2270) · [LMX adapter: image.lm2:55041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041)


<a id="method-capi_466f09151d4ab72e"></a>
## `sapp_show_keyboard`

show or hide the mobile device onscreen keyboard

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `show` | `native_bool` | Whether the on-screen keyboard should be visible. † |

```c
SOKOL_APP_API_DECL void sapp_show_keyboard ( bool show )
```

**Native result:** `void`.

**Call shape [`sapp_show_keyboard`](../image.lm2#L56503):**

```lm2
image\gpu\sokol\sapp_show_keyboard(input_show)
```

**Implementation in header:** [sokol_app.h:14739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14739) · [LMX adapter: image.lm2:56498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)

Source: [sokol_app.h:2223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2223) · [LMX adapter: image.lm2:56498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498) · [sokol_app.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2224) · [LMX adapter: image.lm2:56498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498) · [sokol_app.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2224) · [LMX adapter: image.lm2:56498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2224 (sokol: sapp_show_keyboard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2224) · [LMX adapter: image.lm2:56498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)


<a id="method-capi_84398679bc19841f"></a>
## `sapp_show_mouse`

show or hide the mouse cursor

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `show` | `native_bool` | Whether the mouse cursor should be visible. † |

```c
SOKOL_APP_API_DECL void sapp_show_mouse ( bool show )
```

**Native result:** `void`.

**Call shape [`sapp_show_mouse`](../image.lm2#L56509):**

```lm2
image\gpu\sokol\sapp_show_mouse(input_show)
```

<a id="worked-capi_84398679bc19841f"></a>
**LMX example · `sapp_show_mouse`**

Count calls to `sapp_show_mouse` while processing the next item.

```lm2
if: hasItem
    image\gpu\sokol\sapp_show_mouse(show)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [sokol_app.h:14784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14784) · [LMX adapter: image.lm2:56498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)

Source: [sokol_app.h:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2231) · [LMX adapter: image.lm2:56498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498) · [sokol_app.h:2232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2232) · [LMX adapter: image.lm2:56498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498) · [sokol_app.h:2232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2232) · [LMX adapter: image.lm2:56498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2232 (sokol: sapp_show_mouse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2232) · [LMX adapter: image.lm2:56498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)


<a id="method-capi_5cad4510bc023e6b"></a>
## `sapp_toggle_fullscreen`

toggle fullscreen mode

### Arguments

No arguments.

```c
SOKOL_APP_API_DECL void sapp_toggle_fullscreen ( void )
```

**Native result:** `void`.

**Call shape [`sapp_toggle_fullscreen`](../image.lm2#L57140):**

```lm2
image\gpu\sokol\sapp_toggle_fullscreen()
```

**Implementation in header:** [sokol_app.h:14757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14757) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_app.h:2229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2229) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_app.h:2230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2230) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2230 (sokol: sapp_toggle_fullscreen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2230) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_f22c39375ce23287"></a>
## `sapp_unbind_mouse_cursor_image`

restore the sapp_mouse_cursor enum entry to it's default system appearance

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Mouse cursor slot selected by its sapp_mouse_cursor value. † |

```c
SOKOL_APP_API_DECL void sapp_unbind_mouse_cursor_image ( sapp_mouse_cursor cursor )
```

**Native result:** `void`.

**Call shape [`sapp_unbind_mouse_cursor_image`](../image.lm2#L57897):**

```lm2
image\gpu\sokol\sapp_unbind_mouse_cursor_image(input_cursor)
```

**Implementation in header:** [sokol_app.h:14856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14856) · [LMX adapter: image.lm2:57886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)

Source: [sokol_app.h:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2245) · [LMX adapter: image.lm2:57886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886) · [sokol_app.h:2246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2246) · [LMX adapter: image.lm2:57886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886) · [sokol_app.h:2246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2246) · [LMX adapter: image.lm2:57886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2246 (sokol: sapp_unbind_mouse_cursor_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2246) · [LMX adapter: image.lm2:57886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)


<a id="method-capi_57f4d59185203e75"></a>
## `sapp_userdata`

return the userdata pointer optionally provided in sapp_desc

### Arguments

No arguments.

**LMX result type:** `@`.

```c
SOKOL_APP_API_DECL void * sapp_userdata ( void )
```

**Native result:** `void *`.

**Call shape [`sapp_userdata`](../image.lm2#L56828):**

```lm2
image\gpu\sokol\sapp_userdata()
```

**Implementation in header:** [sokol_app.h:14583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14583) · [LMX adapter: image.lm2:56822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56822)

Source: [sokol_app.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2247) · [LMX adapter: image.lm2:56822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56822) · [sokol_app.h:2248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2248) · [LMX adapter: image.lm2:56822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56822)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2248 (sokol: sapp_userdata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2248) · [LMX adapter: image.lm2:56822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56822)


<a id="method-capi_02bac28d5695febe"></a>
## `sapp_width`

returns the current framebuffer width in pixels

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_APP_API_DECL int sapp_width ( void )
```

**Native result:** `int`.

**Call shape [`sapp_width`](../image.lm2#L56723):**

```lm2
image\gpu\sokol\sapp_width()
```

**Implementation in header:** [sokol_app.h:14616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14616) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

Source: [sokol_app.h:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2205) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687) · [sokol_app.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2206) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2206 (sokol: sapp_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2206) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)


<a id="method-capi_f96bdd372983d3d9"></a>
## `sapp_widthf`

same as sapp_width(), but returns float

### Arguments

No arguments.

**LMX result type:** `float`.

```c
SOKOL_APP_API_DECL float sapp_widthf ( void )
```

**Native result:** `float`.

**Call shape [`sapp_widthf`](../image.lm2#L56684):**

```lm2
image\gpu\sokol\sapp_widthf()
```

<a id="worked-capi_f96bdd372983d3d9"></a>
**LMX example · `sapp_widthf`**

Measure how far the result of `sapp_widthf` lies from `reference`.

```lm2
float: observed := image\gpu\sokol\sapp_widthf(), difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**Implementation in header:** [sokol_app.h:14620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14620) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)

Source: [sokol_app.h:2207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2207) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666) · [sokol_app.h:2208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2208) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2208 (sokol: sapp_widthf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2208) · [LMX adapter: image.lm2:56666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)


<a id="method-capi_25d842952495a37f"></a>
## `sapp_win32_get_hwnd`

Win32: get the HWND window handle

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_win32_get_hwnd ( void )
```

**Native result:** `const void *`.

**Call shape [`sapp_win32_get_hwnd`](../image.lm2#L56570):**

```lm2
image\gpu\sokol\sapp_win32_get_hwnd()
```

<a id="worked-capi_25d842952495a37f"></a>
**LMX example · `sapp_win32_get_hwnd`**

Save the address returned by `sapp_win32_get_hwnd` and check it before accessing the data.

```lm2
const: @: address := image\gpu\sokol\sapp_win32_get_hwnd()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [sokol_app.h:15170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15170) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_app.h:2301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2301) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2302) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2302 (sokol: sapp_win32_get_hwnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2302) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_d19225752bc91e1d"></a>
## `sapp_x11_get_display`

X11: get Display

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_x11_get_display ( void )
```

**Native result:** `const void *`.

**Call shape [`sapp_x11_get_display`](../image.lm2#L56576):**

```lm2
image\gpu\sokol\sapp_x11_get_display()
```

**Implementation in header:** [sokol_app.h:15213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15213) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_app.h:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2313) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2314) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2314 (sokol: sapp_x11_get_display)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2314) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_e2b0c3a3732168e4"></a>
## `sapp_x11_get_window`

X11: get Window

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_x11_get_window ( void )
```

**Native result:** `const void *`.

**Call shape [`sapp_x11_get_window`](../image.lm2#L56582):**

```lm2
image\gpu\sokol\sapp_x11_get_window()
```

<a id="worked-capi_e2b0c3a3732168e4"></a>
**LMX example · `sapp_x11_get_window`**

Save the address returned by `sapp_x11_get_window` and check it before accessing the data.

```lm2
const: @: address := image\gpu\sokol\sapp_x11_get_window()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [sokol_app.h:15205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15205) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_app.h:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2311) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2312) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2312 (sokol: sapp_x11_get_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2312) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_fe8abf2eb106b130"></a>
## `sargs_boolean`

return true if key's value is "true", "yes", "on" or an existing key has no value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const: @char` | Command-line option name to look up. † |

**LMX result type:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_boolean ( const char * key )
```

**Native result:** `bool`.

**Call shape [`sargs_boolean`](../image.lm2#L55012):**

```lm2
image\gpu\sokol\sargs_boolean(input_key)
```

**Implementation in header:** [sokol_args.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-842) · [LMX adapter: image.lm2:55006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55006)

Source: [sokol_args.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-350) · [LMX adapter: image.lm2:55006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55006) · [sokol_args.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-351) · [LMX adapter: image.lm2:55006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55006) · [sokol_args.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-351) · [LMX adapter: image.lm2:55006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55006)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_dee5fc551c304078"></a>
## `sargs_equals`

return true if val arg matches the value associated with key

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const: @char` | Command-line option name to look up. † |
| `val` | `const: @char` | Expected value used for the command-line option comparison. † |

**LMX result type:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_equals ( const char * key , const char * val )
```

**Native result:** `bool`.

**Call shape [`sargs_equals`](../image.lm2#L55029):**

```lm2
image\gpu\sokol\sargs_equals(input_key input_val)
```

**Implementation in header:** [sokol_args.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-837) · [LMX adapter: image.lm2:55022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55022)

Source: [sokol_args.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-348) · [LMX adapter: image.lm2:55022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55022) · [sokol_args.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-349) · [LMX adapter: image.lm2:55022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55022) · [sokol_args.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-349) · [LMX adapter: image.lm2:55022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55022)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_994190245292b1f9"></a>
## `sargs_exists`

test if an argument exists by key name

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const: @char` | Command-line option name to look up. † |

**LMX result type:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_exists ( const char * key )
```

**Native result:** `bool`.

**Call shape [`sargs_exists`](../image.lm2#L55018):**

```lm2
image\gpu\sokol\sargs_exists(input_key)
```

**Implementation in header:** [sokol_args.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-811) · [LMX adapter: image.lm2:55006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55006)

Source: [sokol_args.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-342) · [LMX adapter: image.lm2:55006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55006) · [sokol_args.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-343) · [LMX adapter: image.lm2:55006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55006) · [sokol_args.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-343) · [LMX adapter: image.lm2:55006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55006)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d63dee681f910296"></a>
## `sargs_find`

get index of arg by key name, return -1 if not exists

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const: @char` | Command-line option name to look up. † |

**LMX result type:** `int`.

```c
SOKOL_ARGS_API_DECL int sargs_find ( const char * key )
```

**Native result:** `int`.

**Call shape [`sargs_find`](../image.lm2#L55002):**

```lm2
image\gpu\sokol\sargs_find(input_key)
```

**Implementation in header:** [sokol_args.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-776) · [LMX adapter: image.lm2:54996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54996)

Source: [sokol_args.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-352) · [LMX adapter: image.lm2:54996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54996) · [sokol_args.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-353) · [LMX adapter: image.lm2:54996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54996) · [sokol_args.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-353) · [LMX adapter: image.lm2:54996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54996)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_222b6bf6e6ff7fc2"></a>
## `sargs_isvalid`

true between sargs_setup() and sargs_shutdown()

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_isvalid ( void )
```

**Native result:** `bool`.

**Call shape [`sargs_isvalid`](../image.lm2#L56803):**

```lm2
image\gpu\sokol\sargs_isvalid()
```

<a id="worked-capi_222b6bf6e6ff7fc2"></a>
**LMX example · `sargs_isvalid`**

Record the answer from `sargs_isvalid` and count true results.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sargs_isvalid()
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [sokol_args.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-772) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

Source: [sokol_args.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-340) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755) · [sokol_args.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-341) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7230a82a34f47566"></a>
## `sargs_key_at`

get key name of argument at index, or empty string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `index` | `int` | Index of an entry in the parsed command-line arguments. † |

**LMX result type:** `const: @char`.

```c
SOKOL_ARGS_API_DECL const char * sargs_key_at ( int index )
```

**Native result:** `const char *`.

**Call shape [`sargs_key_at`](../image.lm2#L55535):**

```lm2
image\gpu\sokol\sargs_key_at(input_index)
```

**Implementation in header:** [sokol_args.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-791) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523)

Source: [sokol_args.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-356) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523) · [sokol_args.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-357) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523) · [sokol_args.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-357) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e48bd3f1f2923583"></a>
## `sargs_num_args`

get number of parsed arguments

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_ARGS_API_DECL int sargs_num_args ( void )
```

**Native result:** `int`.

**Call shape [`sargs_num_args`](../image.lm2#L56729):**

```lm2
image\gpu\sokol\sargs_num_args()
```

**Implementation in header:** [sokol_args.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-786) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

Source: [sokol_args.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-354) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687) · [sokol_args.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-355) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2571d1b93ea694fe"></a>
## `sargs_setup`

setup sokol-args

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sargs_desc` | Command-line parsing configuration containing arguments and parser storage limits. † |

```c
SOKOL_ARGS_API_DECL void sargs_setup ( const sargs_desc * desc )
```

**Native result:** `void`.

**Call shape [`sargs_setup`](../image.lm2#L57394):**

```lm2
image\gpu\sokol\sargs_setup(input_desc)
```

**Implementation in header:** [sokol_args.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-737) · [LMX adapter: image.lm2:57389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57389)

Source: [sokol_args.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-336) · [LMX adapter: image.lm2:57389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57389) · [sokol_args.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-337) · [LMX adapter: image.lm2:57389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57389) · [sokol_args.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-337) · [LMX adapter: image.lm2:57389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57389)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="scenario-more_systems_sokol_arguments"></a>
**Parse launch settings without a graphics window**

Pass width=640 and vsync=true to sokol_args. This Sokol module parses key=value pairs independently of the renderer.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/graphics_sokol.lm2"

MoreSystemsSokolArguments:
    return: int
    run:
        []char:
            program := "viewer"
            width := "width=640"
            sync := "vsync=true"
        []@char: args := [@program[0] @width[0] @sync[0]]
        SokolNative\Arguments: config
        Standard\memset(@config 0 sizeof(config))
        config\argc := 3
        config\argv := @args[0]
        image\gpu\sokol\sargs_setup(@config)
        Standard\assert(image\gpu\sokol\sargs_isvalid())
        Standard\assert(Standard\strcmp(image\gpu\sokol\sargs_value("width") "640") = 0)
        Standard\assert(image\gpu\sokol\sargs_boolean("vsync"))
        Standard\assert(Standard\strcmp(image\gpu\sokol\sargs_value_def("title" "Preview") "Preview") = 0)
        Standard\assert(image\gpu\sokol\sargs_exists("title") = 0)
        image\gpu\sokol\sargs_shutdown()
        Standard\puts("Sokol args: width=640; vsync=true; title=Preview")
        return: 0
```

The width is read as “640”, vertical synchronization is enabled, and the missing title uses the supplied default.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sokol_arguments.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sokol_arguments.lm3&lang=en&ref=main#line-1)


<a id="method-capi_bbb9f8b48e5a2bb7"></a>
## `sargs_shutdown`

shutdown sokol-args

### Arguments

No arguments.

```c
SOKOL_ARGS_API_DECL void sargs_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`sargs_shutdown`](../image.lm2#L57146):**

```lm2
image\gpu\sokol\sargs_shutdown()
```

**Implementation in header:** [sokol_args.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-759) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_args.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-338) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_args.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-339) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b586ff9c91aedc3c"></a>
## `sargs_value`

get value by key name, return empty string if key doesn't exist or an existing key has no value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const: @char` | Command-line option name to look up. † |

**LMX result type:** `const: @char`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value ( const char * key )
```

**Native result:** `const char *`.

**Call shape [`sargs_value`](../image.lm2#L54981):**

```lm2
image\gpu\sokol\sargs_value(input_key)
```

**Implementation in header:** [sokol_args.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-816) · [LMX adapter: image.lm2:54975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54975)

Source: [sokol_args.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-344) · [LMX adapter: image.lm2:54975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54975) · [sokol_args.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-345) · [LMX adapter: image.lm2:54975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54975) · [sokol_args.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-345) · [LMX adapter: image.lm2:54975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54975)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bd98e08bf3880ac4"></a>
## `sargs_value_at`

get value string of argument at index, or empty string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `index` | `int` | Index of an entry in the parsed command-line arguments. † |

**LMX result type:** `const: @char`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value_at ( int index )
```

**Native result:** `const char *`.

**Call shape [`sargs_value_at`](../image.lm2#L55541):**

```lm2
image\gpu\sokol\sargs_value_at(input_index)
```

**Implementation in header:** [sokol_args.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-801) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523)

Source: [sokol_args.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-358) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523) · [sokol_args.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-359) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523) · [sokol_args.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-359) · [LMX adapter: image.lm2:55523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55523)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f89beab4a60f10ac"></a>
## `sargs_value_def`

get value by key name, return provided default if key doesn't exist or has no value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const: @char` | Command-line option name to look up. † |
| `def` | `const: @char` | Default value returned when the option is absent. † |

**LMX result type:** `const: @char`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value_def ( const char * key , const char * def )
```

**Native result:** `const char *`.

**Call shape [`sargs_value_def`](../image.lm2#L54992):**

```lm2
image\gpu\sokol\sargs_value_def(input_key input_def)
```

**Implementation in header:** [sokol_args.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-821) · [LMX adapter: image.lm2:54985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54985)

Source: [sokol_args.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-346) · [LMX adapter: image.lm2:54985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54985) · [sokol_args.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-347) · [LMX adapter: image.lm2:54985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54985) · [sokol_args.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=en#line-347) · [LMX adapter: image.lm2:54985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54985)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_00feed6ad57d195a"></a>
## `scb_apply_bindings`

record apply bindings command

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `bindings` | `const: @sg_bindings` | Graphics bindings selecting the vertex/index buffers, images and samplers. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_bindings ( scb_cmdbuf cb , const sg_bindings * bindings )
```

**Native result:** `void`.

**Call shape [`scb_apply_bindings`](../image.lm2#L56172):**

```lm2
image\gpu\sokol\scb_apply_bindings(input_cb input_bindings)
```

**Implementation in header:** [sokol_cmdbuf.h:1373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1373) · [LMX adapter: image.lm2:56165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56165)

Source: [sokol_cmdbuf.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-427) · [LMX adapter: image.lm2:56165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56165) · [sokol_cmdbuf.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-428) · [LMX adapter: image.lm2:56165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56165)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ea490dac4c73e808"></a>
## `scb_apply_pipeline`

record apply pipeline command

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_pipeline ( scb_cmdbuf cb , sg_pipeline pip )
```

**Native result:** `void`.

**Call shape [`scb_apply_pipeline`](../image.lm2#L56206):**

```lm2
image\gpu\sokol\scb_apply_pipeline(input_cb input_pip)
```

**Implementation in header:** [sokol_cmdbuf.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1363) · [LMX adapter: image.lm2:56199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56199)

Source: [sokol_cmdbuf.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-425) · [LMX adapter: image.lm2:56199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56199) · [sokol_cmdbuf.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-426) · [LMX adapter: image.lm2:56199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56199)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e42221d3c491d903"></a>
## `scb_apply_scissor_rect`

record apply-scissor-rect command (integer variant)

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

**Native result:** `void`.

**Call shape [`scb_apply_scissor_rect`](../image.lm2#L56135):**

```lm2
image\gpu\sokol\scb_apply_scissor_rect(input_cb input_x input_y input_width input_height input_origin_top_left)
```

**Implementation in header:** [sokol_cmdbuf.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1342) · [LMX adapter: image.lm2:56123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56123)

Source: [sokol_cmdbuf.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-421) · [LMX adapter: image.lm2:56123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56123) · [sokol_cmdbuf.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-422) · [LMX adapter: image.lm2:56123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56123)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9bf32404a33fb0b5"></a>
## `scb_apply_scissor_rectf`

record apply-scissor-rect command (float variant)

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

**Native result:** `void`.

**Call shape [`scb_apply_scissor_rectf`](../image.lm2#L56064):**

```lm2
image\gpu\sokol\scb_apply_scissor_rectf(input_cb input_x input_y input_width input_height input_origin_top_left)
```

**Implementation in header:** [sokol_cmdbuf.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1352) · [LMX adapter: image.lm2:56052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56052)

Source: [sokol_cmdbuf.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-423) · [LMX adapter: image.lm2:56052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56052) · [sokol_cmdbuf.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-424) · [LMX adapter: image.lm2:56052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56052)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0b23ca2b2e7d7f79"></a>
## `scb_apply_uniforms`

record apply uniforms command

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `ub_slot` | `int` | Shader uniform-block slot receiving the supplied data. † |
| `data` | `const: @sg_range` | Memory-range descriptor pairing an address with its size. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_uniforms ( scb_cmdbuf cb , int ub_slot , const sg_range * data )
```

**Native result:** `void`.

**Call shape [`scb_apply_uniforms`](../image.lm2#L56160):**

```lm2
image\gpu\sokol\scb_apply_uniforms(input_cb input_ub_slot input_data)
```

**Implementation in header:** [sokol_cmdbuf.h:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1384) · [LMX adapter: image.lm2:56151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56151)

Source: [sokol_cmdbuf.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-429) · [LMX adapter: image.lm2:56151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56151) · [sokol_cmdbuf.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-430) · [LMX adapter: image.lm2:56151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56151) · [sokol_cmdbuf.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-430) · [LMX adapter: image.lm2:56151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56151)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5d0e3812176532b4"></a>
## `scb_apply_viewport`

record apply-viewport command (integer variant)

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

**Native result:** `void`.

**Call shape [`scb_apply_viewport`](../image.lm2#L56146):**

```lm2
image\gpu\sokol\scb_apply_viewport(input_cb input_x input_y input_width input_height input_origin_top_left)
```

**Implementation in header:** [sokol_cmdbuf.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1321) · [LMX adapter: image.lm2:56123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56123)

Source: [sokol_cmdbuf.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-417) · [LMX adapter: image.lm2:56123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56123) · [sokol_cmdbuf.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-418) · [LMX adapter: image.lm2:56123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56123)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_8f6b065fa88c7568"></a>
## `scb_apply_viewportf`

record apply-viewport command (float variant)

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

**Native result:** `void`.

**Call shape [`scb_apply_viewportf`](../image.lm2#L56075):**

```lm2
image\gpu\sokol\scb_apply_viewportf(input_cb input_x input_y input_width input_height input_origin_top_left)
```

**Implementation in header:** [sokol_cmdbuf.h:1331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1331) · [LMX adapter: image.lm2:56052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56052)

Source: [sokol_cmdbuf.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-419) · [LMX adapter: image.lm2:56052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56052) · [sokol_cmdbuf.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-420) · [LMX adapter: image.lm2:56052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56052)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_62571f3d562178bd"></a>
## `scb_destroy_cmdbuf`

destroy cmdbuf object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |

```c
SOKOL_CMDBUF_API_DECL void scb_destroy_cmdbuf ( scb_cmdbuf cb )
```

**Native result:** `void`.

**Call shape [`scb_destroy_cmdbuf`](../image.lm2#L57975):**

```lm2
image\gpu\sokol\scb_destroy_cmdbuf(input_cb)
```

**Implementation in header:** [sokol_cmdbuf.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1284) · [LMX adapter: image.lm2:57970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57970)

Source: [sokol_cmdbuf.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-410) · [LMX adapter: image.lm2:57970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57970) · [sokol_cmdbuf.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-411) · [LMX adapter: image.lm2:57970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57970)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5829eee1bfbab247"></a>
## `scb_dispatch`

record dispatch command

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

**Native result:** `void`.

**Call shape [`scb_dispatch`](../image.lm2#L56102):**

```lm2
image\gpu\sokol\scb_dispatch(input_cb input_num_groups_x input_num_groups_y input_num_groups_z)
```

**Implementation in header:** [sokol_cmdbuf.h:1425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1425) · [LMX adapter: image.lm2:56093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56093)

Source: [sokol_cmdbuf.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-437) · [LMX adapter: image.lm2:56093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56093) · [sokol_cmdbuf.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-438) · [LMX adapter: image.lm2:56093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56093) · [sokol_cmdbuf.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-438) · [LMX adapter: image.lm2:56093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56093)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_861e61afa6a4304e"></a>
## `scb_dispatch_indirect`

record dispatch-indirect command

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |
| `offset` | `int` | Byte offset of the command parameters in the indirect buffer. † |

```c
SOKOL_CMDBUF_API_DECL void scb_dispatch_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )
```

**Native result:** `void`.

**Call shape [`scb_dispatch_indirect`](../image.lm2#L56186):**

```lm2
image\gpu\sokol\scb_dispatch_indirect(input_cb input_buf input_offset)
```

**Implementation in header:** [sokol_cmdbuf.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1435) · [LMX adapter: image.lm2:56177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56177)

Source: [sokol_cmdbuf.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-439) · [LMX adapter: image.lm2:56177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56177) · [sokol_cmdbuf.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-440) · [LMX adapter: image.lm2:56177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56177) · [sokol_cmdbuf.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-440) · [LMX adapter: image.lm2:56177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56177)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f90d8b9bff619402"></a>
## `scb_draw`

record draw command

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

**Native result:** `void`.

**Call shape [`scb_draw`](../image.lm2#L56089):**

```lm2
image\gpu\sokol\scb_draw(input_cb input_base_element input_num_elements input_num_instances)
```

**Implementation in header:** [sokol_cmdbuf.h:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1395) · [LMX adapter: image.lm2:56080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56080)

Source: [sokol_cmdbuf.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-431) · [LMX adapter: image.lm2:56080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56080) · [sokol_cmdbuf.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-432) · [LMX adapter: image.lm2:56080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56080)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a199630b026537eb"></a>
## `scb_draw_ex`

record draw-ex command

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

**Native result:** `void`.

**Call shape [`scb_draw_ex`](../image.lm2#L56118):**

```lm2
image\gpu\sokol\scb_draw_ex(input_cb input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
```

**Implementation in header:** [sokol_cmdbuf.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1405) · [LMX adapter: image.lm2:56107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56107)

Source: [sokol_cmdbuf.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-433) · [LMX adapter: image.lm2:56107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56107) · [sokol_cmdbuf.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-434) · [LMX adapter: image.lm2:56107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56107) · [sokol_cmdbuf.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-434) · [LMX adapter: image.lm2:56107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56107)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f369882713cd681c"></a>
## `scb_draw_indirect`

record draw-indirect command

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |
| `offset` | `int` | Byte offset of the command parameters in the indirect buffer. † |

```c
SOKOL_CMDBUF_API_DECL void scb_draw_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )
```

**Native result:** `void`.

**Call shape [`scb_draw_indirect`](../image.lm2#L56194):**

```lm2
image\gpu\sokol\scb_draw_indirect(input_cb input_buf input_offset)
```

**Implementation in header:** [sokol_cmdbuf.h:1415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1415) · [LMX adapter: image.lm2:56177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56177)

Source: [sokol_cmdbuf.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-435) · [LMX adapter: image.lm2:56177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56177) · [sokol_cmdbuf.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-436) · [LMX adapter: image.lm2:56177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56177) · [sokol_cmdbuf.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-436) · [LMX adapter: image.lm2:56177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56177)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6dbac76ff62de967"></a>
## `scb_make_cmdbuf`

create a cmdbuf object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @scb_cmdbuf_desc` | Command-buffer descriptor controlling storage and recorded commands. † |

**LMX result type:** `scb_cmdbuf`.

```c
SOKOL_CMDBUF_API_DECL scb_cmdbuf scb_make_cmdbuf ( const scb_cmdbuf_desc * desc )
```

**Native result:** `scb_cmdbuf`.

**Call shape [`scb_make_cmdbuf`](../image.lm2#L57405):**

```lm2
image\gpu\sokol\scb_make_cmdbuf(input_desc)
```

**Implementation in header:** [sokol_cmdbuf.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1270) · [LMX adapter: image.lm2:57399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57399)

Source: [sokol_cmdbuf.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-408) · [LMX adapter: image.lm2:57399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57399) · [sokol_cmdbuf.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-409) · [LMX adapter: image.lm2:57399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57399) · [sokol_cmdbuf.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-409) · [LMX adapter: image.lm2:57399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57399)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_838140879eaa6e1a"></a>
## `scb_query_cmdbuf_info`

query current command buffer properties

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |

**LMX result type:** `scb_cmdbuf_info`.

```c
SOKOL_CMDBUF_API_DECL scb_cmdbuf_info scb_query_cmdbuf_info ( scb_cmdbuf cb )
```

**Native result:** `scb_cmdbuf_info`.

**Call shape [`scb_query_cmdbuf_info`](../image.lm2#L57956):**

```lm2
image\gpu\sokol\scb_query_cmdbuf_info(input_cb)
```

**Implementation in header:** [sokol_cmdbuf.h:1305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1305) · [LMX adapter: image.lm2:57950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57950)

Source: [sokol_cmdbuf.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-444) · [LMX adapter: image.lm2:57950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57950) · [sokol_cmdbuf.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-445) · [LMX adapter: image.lm2:57950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57950)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7ecd18d74d578286"></a>
## `scb_query_cmdbuf_state`

query command buffer resource state (valid, failed, invalid)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |

**LMX result type:** `scb_resource_state`.

```c
SOKOL_CMDBUF_API_DECL scb_resource_state scb_query_cmdbuf_state ( scb_cmdbuf cb )
```

**Native result:** `scb_resource_state`.

**Call shape [`scb_query_cmdbuf_state`](../image.lm2#L57966):**

```lm2
image\gpu\sokol\scb_query_cmdbuf_state(input_cb)
```

**Implementation in header:** [sokol_cmdbuf.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1299) · [LMX adapter: image.lm2:57960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57960)

Source: [sokol_cmdbuf.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-442) · [LMX adapter: image.lm2:57960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57960) · [sokol_cmdbuf.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-443) · [LMX adapter: image.lm2:57960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57960)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f70805c15cb5d53d"></a>
## `scb_reset`

reset a recorded command buffer, discarding its content

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |

```c
SOKOL_CMDBUF_API_DECL void scb_reset ( scb_cmdbuf cb )
```

**Native result:** `void`.

**Call shape [`scb_reset`](../image.lm2#L57981):**

```lm2
image\gpu\sokol\scb_reset(input_cb)
```

<a id="worked-capi_f70805c15cb5d53d"></a>
**LMX example · `scb_reset`**

Call `scb_reset` only after a settings change.

```lm2
if: settingsChanged
    image\gpu\sokol\scb_reset(cb)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**Implementation in header:** [sokol_cmdbuf.h:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1512) · [LMX adapter: image.lm2:57970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57970)

Source: [sokol_cmdbuf.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-414) · [LMX adapter: image.lm2:57970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57970) · [sokol_cmdbuf.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-415) · [LMX adapter: image.lm2:57970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57970)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f2d045ae349cc935"></a>
## `scb_setup`

setup sokol-cmdbuf

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @scb_desc` | Command-buffer subsystem setup and allocation/logging configuration. † |

```c
SOKOL_CMDBUF_API_DECL void scb_setup ( const scb_desc * desc )
```

**Native result:** `void`.

**Call shape [`scb_setup`](../image.lm2#L57415):**

```lm2
image\gpu\sokol\scb_setup(input_desc)
```

**Implementation in header:** [sokol_cmdbuf.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1254) · [LMX adapter: image.lm2:57410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57410)

Source: [sokol_cmdbuf.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-403) · [LMX adapter: image.lm2:57410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57410) · [sokol_cmdbuf.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-404) · [LMX adapter: image.lm2:57410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57410) · [sokol_cmdbuf.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-404) · [LMX adapter: image.lm2:57410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57410)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2688487161835955"></a>
## `scb_shutdown`

shutdown sokol-cmdbuf

### Arguments

No arguments.

```c
SOKOL_CMDBUF_API_DECL void scb_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`scb_shutdown`](../image.lm2#L57152):**

```lm2
image\gpu\sokol\scb_shutdown()
```

**Implementation in header:** [sokol_cmdbuf.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1263) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_cmdbuf.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-405) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_cmdbuf.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-406) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9473501d55c3ffb2"></a>
## `scb_submit`

submit command buffer to sokol-gfx and rewind the command buffer (call inside a sokol-gfx pass)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `scb_cmdbuf` | Graphics command buffer containing recorded draw-state commands. † |

```c
SOKOL_CMDBUF_API_DECL void scb_submit ( scb_cmdbuf cb )
```

**Native result:** `void`.

**Call shape [`scb_submit`](../image.lm2#L57987):**

```lm2
image\gpu\sokol\scb_submit(input_cb)
```

<a id="worked-capi_9473501d55c3ffb2"></a>
**LMX example · `scb_submit`**

Count calls to `scb_submit` while processing the next item.

```lm2
if: hasItem
    image\gpu\sokol\scb_submit(cb)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [sokol_cmdbuf.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1445) · [LMX adapter: image.lm2:57970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57970)

Source: [sokol_cmdbuf.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-412) · [LMX adapter: image.lm2:57970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57970) · [sokol_cmdbuf.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-413) · [LMX adapter: image.lm2:57970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57970)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1b243b73f44475aa"></a>
## `sdtx_canvas`

set a new virtual canvas size in screen pixels

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `w` | `float` | Width of the rectangular rendering region. † |
| `h` | `float` | Height of the rectangular rendering region. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_canvas ( float w , float h )
```

**Native result:** `void`.

**Call shape [`sdtx_canvas`](../image.lm2#L55290):**

```lm2
image\gpu\sokol\sdtx_canvas(input_w input_h)
```

**Implementation in header:** [sokol_debugtext.h:4522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4522) · [LMX adapter: image.lm2:55284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55284)

Source: [sokol_debugtext.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-727) · [LMX adapter: image.lm2:55284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55284) · [sokol_debugtext.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-728) · [LMX adapter: image.lm2:55284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55284)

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

**Call shape [`sdtx_color1i`](../image.lm2#L60110):**

```lm2
image\gpu\sokol\sdtx_color1i(input_rgba)
```

**Implementation in header:** [sokol_debugtext.h:4649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4649) · [LMX adapter: image.lm2:60106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60106)

Source: [sokol_debugtext.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-748) · [LMX adapter: image.lm2:60106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60106)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6bec9442227d3dbe"></a>
## `sdtx_color3b`

set the current text color

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `uint8_t` | Color component or packed color value used for drawing. † |
| `g` | `uint8_t` | Color component or packed color value used for drawing. † |
| `b` | `uint8_t` | Color component or packed color value used for drawing. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color3b ( uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `void`.

**Call shape [`sdtx_color3b`](../image.lm2#L60191):**

```lm2
image\gpu\sokol\sdtx_color3b(input_r input_g input_b)
```

**Implementation in header:** [sokol_debugtext.h:4617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4617) · [LMX adapter: image.lm2:60184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60184)

Source: [sokol_debugtext.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-743) · [LMX adapter: image.lm2:60184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60184) · [sokol_debugtext.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-744) · [LMX adapter: image.lm2:60184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60184)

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

**Call shape [`sdtx_color3f`](../image.lm2#L55222):**

```lm2
image\gpu\sokol\sdtx_color3f(input_r input_g input_b)
```

**Implementation in header:** [sokol_debugtext.h:4625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4625) · [LMX adapter: image.lm2:55216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55216)

Source: [sokol_debugtext.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-745) · [LMX adapter: image.lm2:55216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55216)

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

**Call shape [`sdtx_color4b`](../image.lm2#L60241):**

```lm2
image\gpu\sokol\sdtx_color4b(input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_debugtext.h:4633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4633) · [LMX adapter: image.lm2:60234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60234)

Source: [sokol_debugtext.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-746) · [LMX adapter: image.lm2:60234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60234)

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

**Call shape [`sdtx_color4f`](../image.lm2#L55253):**

```lm2
image\gpu\sokol\sdtx_color4f(input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_debugtext.h:4641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4641) · [LMX adapter: image.lm2:55246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55246)

Source: [sokol_debugtext.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-747) · [LMX adapter: image.lm2:55246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55246)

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

**Call shape [`sdtx_context_draw`](../image.lm2#L58056):**

```lm2
image\gpu\sokol\sdtx_context_draw(input_ctx)
```

**Implementation in header:** [sokol_debugtext.h:4731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4731) · [LMX adapter: image.lm2:58052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58052)

Source: [sokol_debugtext.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-717) · [LMX adapter: image.lm2:58052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58052)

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

**Call shape [`sdtx_context_draw_layer`](../image.lm2#L56217):**

```lm2
image\gpu\sokol\sdtx_context_draw_layer(input_ctx input_layer_id)
```

**Implementation in header:** [sokol_debugtext.h:4747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4747) · [LMX adapter: image.lm2:56211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56211)

Source: [sokol_debugtext.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-719) · [LMX adapter: image.lm2:56211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56211) · [sokol_debugtext.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-719) · [LMX adapter: image.lm2:56211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56211)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_dc4c2b0a6d97fb84"></a>
## `sdtx_crlf`

### Arguments

No arguments.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_crlf ( void )
```

**Native result:** `void`.

**Call shape [`sdtx_crlf`](../image.lm2#L57157):**

```lm2
image\gpu\sokol\sdtx_crlf()
```

**Implementation in header:** [sokol_debugtext.h:4608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4608) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_debugtext.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-741) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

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

**Call shape [`sdtx_default_context`](../image.lm2#L56887):**

```lm2
image\gpu\sokol\sdtx_default_context()
```

**Implementation in header:** [sokol_debugtext.h:4501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4501) · [LMX adapter: image.lm2:56882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56882)

Source: [sokol_debugtext.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-713) · [LMX adapter: image.lm2:56882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56882)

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

**Call shape [`sdtx_destroy_context`](../image.lm2#L58061):**

```lm2
image\gpu\sokol\sdtx_destroy_context(input_ctx)
```

**Implementation in header:** [sokol_debugtext.h:4473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4473) · [LMX adapter: image.lm2:58052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58052)

Source: [sokol_debugtext.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-710) · [LMX adapter: image.lm2:58052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58052)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_c338f542c7e21e39"></a>
## `sdtx_draw`

drawing functions (call inside sokol-gfx render pass)

### Arguments

No arguments.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_draw ( void )
```

**Native result:** `void`.

**Call shape [`sdtx_draw`](../image.lm2#L57163):**

```lm2
image\gpu\sokol\sdtx_draw()
```

**Implementation in header:** [sokol_debugtext.h:4723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4723) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_debugtext.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-715) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_debugtext.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-716) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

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

**Call shape [`sdtx_draw_layer`](../image.lm2#L55559):**

```lm2
image\gpu\sokol\sdtx_draw_layer(input_layer_id)
```

**Implementation in header:** [sokol_debugtext.h:4739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4739) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)

Source: [sokol_debugtext.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-718) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555) · [sokol_debugtext.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-718) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ef0e67f19d58f34e"></a>
## `sdtx_font`

switch to a different font

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_index` | `int` | Index of the configured debug-text font. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_font ( int font_index )
```

**Native result:** `void`.

**Call shape [`sdtx_font`](../image.lm2#L55519):**

```lm2
image\gpu\sokol\sdtx_font(input_font_index)
```

**Implementation in header:** [sokol_debugtext.h:4513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4513) · [LMX adapter: image.lm2:55514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55514)

Source: [sokol_debugtext.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-724) · [LMX adapter: image.lm2:55514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55514) · [sokol_debugtext.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-725) · [LMX adapter: image.lm2:55514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55514) · [sokol_debugtext.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-725) · [LMX adapter: image.lm2:55514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55514)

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

**Call shape [`sdtx_font_c64`](../image.lm2#L56900):**

```lm2
image\gpu\sokol\sdtx_font_c64()
```

**Implementation in header:** [sokol_debugtext.h:4451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4451) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

Source: [sokol_debugtext.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-705) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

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

**Call shape [`sdtx_font_cpc`](../image.lm2#L56905):**

```lm2
image\gpu\sokol\sdtx_font_cpc()
```

**Implementation in header:** [sokol_debugtext.h:4446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4446) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

Source: [sokol_debugtext.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-704) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1c124ff15efc715e"></a>
## `sdtx_font_kc853`

builtin font data (use to populate sdtx_desc.font[])

### Arguments

No arguments.

**LMX result type:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_kc853 ( void )
```

**Native result:** `sdtx_font_desc_t`.

**Call shape [`sdtx_font_kc853`](../image.lm2#L56911):**

```lm2
image\gpu\sokol\sdtx_font_kc853()
```

**Implementation in header:** [sokol_debugtext.h:4431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4431) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

Source: [sokol_debugtext.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-700) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895) · [sokol_debugtext.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-701) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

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

**Call shape [`sdtx_font_kc854`](../image.lm2#L56916):**

```lm2
image\gpu\sokol\sdtx_font_kc854()
```

**Implementation in header:** [sokol_debugtext.h:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4436) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

Source: [sokol_debugtext.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-702) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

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

**Call shape [`sdtx_font_oric`](../image.lm2#L56921):**

```lm2
image\gpu\sokol\sdtx_font_oric()
```

**Implementation in header:** [sokol_debugtext.h:4456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4456) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

Source: [sokol_debugtext.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-706) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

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

**Call shape [`sdtx_font_z1013`](../image.lm2#L56926):**

```lm2
image\gpu\sokol\sdtx_font_z1013()
```

**Implementation in header:** [sokol_debugtext.h:4441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4441) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

Source: [sokol_debugtext.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-703) · [LMX adapter: image.lm2:56895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56895)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f5daf4dc9ed8cedf"></a>
## `sdtx_get_cleared_fmt_buffer`

language bindings helper: get the internal printf format buffer

### Arguments

No arguments.

**LMX result type:** `sdtx_range`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_range sdtx_get_cleared_fmt_buffer ( void )
```

**Native result:** `sdtx_range`.

**Call shape [`sdtx_get_cleared_fmt_buffer`](../image.lm2#L56935):**

```lm2
image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
```

<a id="worked-capi_f5daf4dc9ed8cedf"></a>
**LMX example · `sdtx_get_cleared_fmt_buffer`**

Collect the inputs of `sdtx_get_cleared_fmt_buffer` in one method description.

```lm2
ReadSdtxGetClearedFmtBuffer:
    return: image\gpu\sokol\sdtx_range
    run:
        return: image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
```

Calling `run` yields a `sdtx_range` value that another method of the same input type can receive.

**Implementation in header:** [sokol_debugtext.h:4713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4713) · [LMX adapter: image.lm2:56929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56929)

Source: [sokol_debugtext.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-757) · [LMX adapter: image.lm2:56929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56929) · [sokol_debugtext.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-758) · [LMX adapter: image.lm2:56929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56929)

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

**Call shape [`sdtx_get_context`](../image.lm2#L56892):**

```lm2
image\gpu\sokol\sdtx_get_context()
```

**Implementation in header:** [sokol_debugtext.h:4496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4496) · [LMX adapter: image.lm2:56882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56882)

Source: [sokol_debugtext.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-712) · [LMX adapter: image.lm2:56882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56882)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_093d3a6c6fa8a54a"></a>
## `sdtx_home`

cursor movement functions (relative to origin in character grid coordinates)

### Arguments

No arguments.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_home ( void )
```

**Native result:** `void`.

**Call shape [`sdtx_home`](../image.lm2#L57169):**

```lm2
image\gpu\sokol\sdtx_home()
```

**Implementation in header:** [sokol_debugtext.h:4549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4549) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_debugtext.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-733) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_debugtext.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-734) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a201bc2aea883220"></a>
## `sdtx_layer`

switch render layer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer_id` | `int` | Debug-text drawing layer to select or render. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_layer ( int layer_id )
```

**Native result:** `void`.

**Call shape [`sdtx_layer`](../image.lm2#L55565):**

```lm2
image\gpu\sokol\sdtx_layer(input_layer_id)
```

**Implementation in header:** [sokol_debugtext.h:4505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4505) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)

Source: [sokol_debugtext.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-721) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555) · [sokol_debugtext.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-722) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555) · [sokol_debugtext.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-722) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_61786012798584d1"></a>
## `sdtx_make_context`

context functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sdtx_context_desc_t` | Text context configuration: text capacity, canvas dimensions and render-target formats. † |

**LMX result type:** `sdtx_context`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_make_context ( const sdtx_context_desc_t * desc )
```

**Native result:** `sdtx_context`.

**Call shape [`sdtx_make_context`](../image.lm2#L57427):**

```lm2
image\gpu\sokol\sdtx_make_context(input_desc)
```

**Implementation in header:** [sokol_debugtext.h:4461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4461) · [LMX adapter: image.lm2:57420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57420)

Source: [sokol_debugtext.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-708) · [LMX adapter: image.lm2:57420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57420) · [sokol_debugtext.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-709) · [LMX adapter: image.lm2:57420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57420) · [sokol_debugtext.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-709) · [LMX adapter: image.lm2:57420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57420)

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

**Call shape [`sdtx_move`](../image.lm2#L55126):**

```lm2
image\gpu\sokol\sdtx_move(input_dx input_dy)
```

**Implementation in header:** [sokol_debugtext.h:4583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4583) · [LMX adapter: image.lm2:55121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55121)

Source: [sokol_debugtext.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-738) · [LMX adapter: image.lm2:55121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55121) · [sokol_debugtext.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-738) · [LMX adapter: image.lm2:55121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55121)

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

**Call shape [`sdtx_move_x`](../image.lm2#L55134):**

```lm2
image\gpu\sokol\sdtx_move_x(input_dx)
```

**Implementation in header:** [sokol_debugtext.h:4592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4592) · [LMX adapter: image.lm2:55130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55130)

Source: [sokol_debugtext.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-739) · [LMX adapter: image.lm2:55130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55130) · [sokol_debugtext.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-739) · [LMX adapter: image.lm2:55130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55130)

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

**Call shape [`sdtx_move_y`](../image.lm2#L55142):**

```lm2
image\gpu\sokol\sdtx_move_y(input_dy)
```

**Implementation in header:** [sokol_debugtext.h:4600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4600) · [LMX adapter: image.lm2:55138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55138)

Source: [sokol_debugtext.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-740) · [LMX adapter: image.lm2:55138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55138) · [sokol_debugtext.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-740) · [LMX adapter: image.lm2:55138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55138)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_203dc6b697e9ade7"></a>
## `sdtx_origin`

set a new origin in character grid coordinates

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Position component of the viewport, scissor or text cursor. † |
| `y` | `float` | Position component of the viewport, scissor or text cursor. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_origin ( float x , float y )
```

**Native result:** `void`.

**Call shape [`sdtx_origin`](../image.lm2#L55308):**

```lm2
image\gpu\sokol\sdtx_origin(input_x input_y)
```

**Implementation in header:** [sokol_debugtext.h:4540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4540) · [LMX adapter: image.lm2:55302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302)

Source: [sokol_debugtext.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-730) · [LMX adapter: image.lm2:55302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302) · [sokol_debugtext.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-731) · [LMX adapter: image.lm2:55302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302)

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

**Call shape [`sdtx_pos`](../image.lm2#L55314):**

```lm2
image\gpu\sokol\sdtx_pos(input_x input_y)
```

**Implementation in header:** [sokol_debugtext.h:4558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4558) · [LMX adapter: image.lm2:55302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302)

Source: [sokol_debugtext.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-735) · [LMX adapter: image.lm2:55302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302)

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

**Call shape [`sdtx_pos_x`](../image.lm2#L55298):**

```lm2
image\gpu\sokol\sdtx_pos_x(input_x)
```

**Implementation in header:** [sokol_debugtext.h:4567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4567) · [LMX adapter: image.lm2:55294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55294)

Source: [sokol_debugtext.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-736) · [LMX adapter: image.lm2:55294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55294)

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

**Call shape [`sdtx_pos_y`](../image.lm2#L55487):**

```lm2
image\gpu\sokol\sdtx_pos_y(input_y)
```

**Implementation in header:** [sokol_debugtext.h:4575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4575) · [LMX adapter: image.lm2:55483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55483)

Source: [sokol_debugtext.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-737) · [LMX adapter: image.lm2:55483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55483)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_3f19a11d23165678"></a>
## `sdtx_printf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
SOKOL_DEBUGTEXT_API_DECL int sdtx_printf ( const char * fmt , ... ) SOKOL_DEBUGTEXT_PRINTF_ATTR
```

**Native result:** `int`.

**Call form `sdtx_printf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [sokol_debugtext.h:4700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4700) · [LMX description: graphics_sokol.lmx:2183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_sokol.lmx&lang=en#line-2183)

Source: [sokol_debugtext.h:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-754) · [LMX description: graphics_sokol.lmx:2183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_sokol.lmx&lang=en#line-2183)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0636c408909c897a"></a>
## `sdtx_putc`

text rendering

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character to append to the debug-text output. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_putc ( char c )
```

**Native result:** `void`.

**Call shape [`sdtx_putc`](../image.lm2#L54970):**

```lm2
image\gpu\sokol\sdtx_putc(input_c)
```

**Implementation in header:** [sokol_debugtext.h:4657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4657) · [LMX adapter: image.lm2:54965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54965)

Source: [sokol_debugtext.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-750) · [LMX adapter: image.lm2:54965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54965) · [sokol_debugtext.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-751) · [LMX adapter: image.lm2:54965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54965) · [sokol_debugtext.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-751) · [LMX adapter: image.lm2:54965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54965)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_96a532c193633905"></a>
## `sdtx_putr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `len` | `int` | Number of characters appended from the text range. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_putr ( const char * str , int len )
```

**Native result:** `void`.

**Call shape [`sdtx_putr`](../image.lm2#L55596):**

```lm2
image\gpu\sokol\sdtx_putr(input_str input_len)
```

**Implementation in header:** [sokol_debugtext.h:4676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4676) · [LMX adapter: image.lm2:55590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55590)

Source: [sokol_debugtext.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-753) · [LMX adapter: image.lm2:55590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55590) · [sokol_debugtext.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-753) · [LMX adapter: image.lm2:55590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55590)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0649b9dc2dca3ce5"></a>
## `sdtx_puts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_puts ( const char * str )
```

**Native result:** `void`.

**Call shape [`sdtx_puts`](../image.lm2#L55057):**

```lm2
image\gpu\sokol\sdtx_puts(input_str)
```

**Implementation in header:** [sokol_debugtext.h:4665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4665) · [LMX adapter: image.lm2:55041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041)

Source: [sokol_debugtext.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-752) · [LMX adapter: image.lm2:55041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041)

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

**Call shape [`sdtx_set_context`](../image.lm2#L58066):**

```lm2
image\gpu\sokol\sdtx_set_context(input_ctx)
```

**Implementation in header:** [sokol_debugtext.h:4485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4485) · [LMX adapter: image.lm2:58052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58052)

Source: [sokol_debugtext.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-711) · [LMX adapter: image.lm2:58052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58052)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_3a78e512e288d930"></a>
## `sdtx_setup`

initialization/shutdown

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sdtx_desc_t` | Debug-text setup containing fonts, default context and resource configuration. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_setup ( const sdtx_desc_t * desc )
```

**Native result:** `void`.

**Call shape [`sdtx_setup`](../image.lm2#L57437):**

```lm2
image\gpu\sokol\sdtx_setup(input_desc)
```

**Implementation in header:** [sokol_debugtext.h:4408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4408) · [LMX adapter: image.lm2:57432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57432)

Source: [sokol_debugtext.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-696) · [LMX adapter: image.lm2:57432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57432) · [sokol_debugtext.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-697) · [LMX adapter: image.lm2:57432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57432) · [sokol_debugtext.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-697) · [LMX adapter: image.lm2:57432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57432)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7dd2b9d55b20b83a"></a>
## `sdtx_shutdown`

### Arguments

No arguments.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`sdtx_shutdown`](../image.lm2#L57174):**

```lm2
image\gpu\sokol\sdtx_shutdown()
```

**Implementation in header:** [sokol_debugtext.h:4420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4420) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_debugtext.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-698) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_fe3196d5d07f52ad"></a>
## `sdtx_vprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
SOKOL_DEBUGTEXT_API_DECL int sdtx_vprintf ( const char * fmt , va_list args )
```

**Native result:** `int`.

**Call shape [`sdtx_vprintf`](../image.lm2#L55630):**

```lm2
image\gpu\sokol\sdtx_vprintf(input_fmt input_args)
```

**Implementation in header:** [sokol_debugtext.h:4690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-4690) · [LMX adapter: image.lm2:55623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55623)

Source: [sokol_debugtext.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=en#line-755) · [LMX adapter: image.lm2:55623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55623)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_14f001ecf379b527"></a>
## `sfb_destroy_framebuffer`

destroy framebuffer object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_destroy_framebuffer ( sfb_framebuffer fb )
```

**Native result:** `void`.

**Call shape [`sfb_destroy_framebuffer`](../image.lm2#L58178):**

```lm2
image\gpu\sokol\sfb_destroy_framebuffer(input_fb)
```

**Implementation in header:** [sokol_framebuffer.h:5539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5539) · [LMX adapter: image.lm2:58173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58173)

Source: [sokol_framebuffer.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-538) · [LMX adapter: image.lm2:58173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58173) · [sokol_framebuffer.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-539) · [LMX adapter: image.lm2:58173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58173)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4bb429fb25b09e58"></a>
## `sfb_make_framebuffer`

create a framebuffer object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sfb_framebuffer_desc` | Framebuffer dimensions, attachment formats and sampling configuration. † |

**LMX result type:** `sfb_framebuffer`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer sfb_make_framebuffer ( const sfb_framebuffer_desc * desc )
```

**Native result:** `sfb_framebuffer`.

**Call shape [`sfb_make_framebuffer`](../image.lm2#L57458):**

```lm2
image\gpu\sokol\sfb_make_framebuffer(input_desc)
```

<a id="worked-capi_4bb429fb25b09e58"></a>
**LMX example · `sfb_make_framebuffer`**

Collect the inputs of `sfb_make_framebuffer` in one method description.

```lm2
ReadSfbMakeFramebuffer:
    const: @image\gpu\sokol\sfb_framebuffer_desc: desc
    return: image\gpu\sokol\sfb_framebuffer
    run:
        return: image\gpu\sokol\sfb_make_framebuffer(desc)
```

Calling `run` yields a `sfb_framebuffer` value that another method of the same input type can receive.

**Implementation in header:** [sokol_framebuffer.h:5526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5526) · [LMX adapter: image.lm2:57452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57452)

Source: [sokol_framebuffer.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-536) · [LMX adapter: image.lm2:57452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57452) · [sokol_framebuffer.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-537) · [LMX adapter: image.lm2:57452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57452) · [sokol_framebuffer.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-537) · [LMX adapter: image.lm2:57452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57452)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_46973499858fb29b"></a>
## `sfb_query_framebuffer_desc`

query the framebuffer desc, with default values patched in

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |

**LMX result type:** `sfb_framebuffer_desc`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_desc sfb_query_framebuffer_desc ( sfb_framebuffer fb )
```

**Native result:** `sfb_framebuffer_desc`.

**Call shape [`sfb_query_framebuffer_desc`](../image.lm2#L58149):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_desc(input_fb)
```

**Implementation in header:** [sokol_framebuffer.h:5594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5594) · [LMX adapter: image.lm2:58143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58143)

Source: [sokol_framebuffer.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-553) · [LMX adapter: image.lm2:58143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58143) · [sokol_framebuffer.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-554) · [LMX adapter: image.lm2:58143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58143)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a342b8e63fa0d465"></a>
## `sfb_query_framebuffer_info`

query current framebuffer properties

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |

**LMX result type:** `sfb_framebuffer_info`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_info sfb_query_framebuffer_info ( sfb_framebuffer fb )
```

**Native result:** `sfb_framebuffer_info`.

**Call shape [`sfb_query_framebuffer_info`](../image.lm2#L58159):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_info(input_fb)
```

**Implementation in header:** [sokol_framebuffer.h:5560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5560) · [LMX adapter: image.lm2:58153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58153)

Source: [sokol_framebuffer.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-551) · [LMX adapter: image.lm2:58153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58153) · [sokol_framebuffer.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-552) · [LMX adapter: image.lm2:58153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58153)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_037e1ee040cc35cc"></a>
## `sfb_query_framebuffer_state`

query framebuffer resource state (valid or failed)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |

**LMX result type:** `sfb_resource_state`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_resource_state sfb_query_framebuffer_state ( sfb_framebuffer fb )
```

**Native result:** `sfb_resource_state`.

**Call shape [`sfb_query_framebuffer_state`](../image.lm2#L58169):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_state(input_fb)
```

**Implementation in header:** [sokol_framebuffer.h:5554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5554) · [LMX adapter: image.lm2:58163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58163)

Source: [sokol_framebuffer.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-549) · [LMX adapter: image.lm2:58163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58163) · [sokol_framebuffer.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-550) · [LMX adapter: image.lm2:58163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58163)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_28e1fb3c968a5a5c"></a>
## `sfb_render`

draw framebuffer content with default shader (must be called inside a sokol-gfx render pass)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_render ( sfb_framebuffer fb )
```

**Native result:** `void`.

**Call shape [`sfb_render`](../image.lm2#L58184):**

```lm2
image\gpu\sokol\sfb_render(input_fb)
```

**Implementation in header:** [sokol_framebuffer.h:5708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5708) · [LMX adapter: image.lm2:58173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58173)

Source: [sokol_framebuffer.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-544) · [LMX adapter: image.lm2:58173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58173) · [sokol_framebuffer.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-545) · [LMX adapter: image.lm2:58173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58173)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bfc15723a39ef88a"></a>
## `sfb_render_ex`

draw framebuffer content with injected shader (must be called inside a sokol-gfx render pass)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |
| `desc` | `const: @sfb_render_desc` | Framebuffer rendering parameters, including destination rectangle and render state. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_render_ex ( sfb_framebuffer fb , const sfb_render_desc * desc )
```

**Native result:** `void`.

**Call shape [`sfb_render_ex`](../image.lm2#L56230):**

```lm2
image\gpu\sokol\sfb_render_ex(input_fb input_desc)
```

**Implementation in header:** [sokol_framebuffer.h:5714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5714) · [LMX adapter: image.lm2:56222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56222)

Source: [sokol_framebuffer.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-546) · [LMX adapter: image.lm2:56222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56222) · [sokol_framebuffer.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-547) · [LMX adapter: image.lm2:56222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56222) · [sokol_framebuffer.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-547) · [LMX adapter: image.lm2:56222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56222)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_52e8da7ad0fd667e"></a>
## `sfb_resize`

resize internal images (no-op if resize isn't needed), return true when images had to be re-created

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |
| `desc` | `const: @sfb_resize_desc` | Framebuffer handle and new dimensions used by the resize operation. † |

**LMX result type:** `native_bool`.

```c
SOKOL_FRAMEBUFFER_API_DECL bool sfb_resize ( sfb_framebuffer fb , const sfb_resize_desc * desc )
```

**Native result:** `bool`.

**Call shape [`sfb_resize`](../image.lm2#L56243):**

```lm2
image\gpu\sokol\sfb_resize(input_fb input_desc)
```

<a id="worked-capi_52e8da7ad0fd667e"></a>
**LMX example · `sfb_resize`**

Record the answer from `sfb_resize` and count true results.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sfb_resize(fb desc)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [sokol_framebuffer.h:5612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5612) · [LMX adapter: image.lm2:56235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56235)

Source: [sokol_framebuffer.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-540) · [LMX adapter: image.lm2:56235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56235) · [sokol_framebuffer.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-541) · [LMX adapter: image.lm2:56235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56235) · [sokol_framebuffer.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-541) · [LMX adapter: image.lm2:56235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56235)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_11c4cd32053f073a"></a>
## `sfb_setup`

setup sokol-framebuffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sfb_desc` | Framebuffer-helper setup: resource pool, allocator and logging configuration. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_setup ( const sfb_desc * desc )
```

**Native result:** `void`.

**Call shape [`sfb_setup`](../image.lm2#L57447):**

```lm2
image\gpu\sokol\sfb_setup(input_desc)
```

**Implementation in header:** [sokol_framebuffer.h:5506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5506) · [LMX adapter: image.lm2:57442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57442)

Source: [sokol_framebuffer.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-531) · [LMX adapter: image.lm2:57442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57442) · [sokol_framebuffer.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-532) · [LMX adapter: image.lm2:57442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57442) · [sokol_framebuffer.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-532) · [LMX adapter: image.lm2:57442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57442)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_277e5712b3f60aaa"></a>
## `sfb_shutdown`

shutdown sokol-framebuffer

### Arguments

No arguments.

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`sfb_shutdown`](../image.lm2#L57180):**

```lm2
image\gpu\sokol\sfb_shutdown()
```

**Implementation in header:** [sokol_framebuffer.h:5517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5517) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_framebuffer.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-533) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_framebuffer.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-534) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_54a5499b232860c8"></a>
## `sfb_update`

update framebuffer and/or color palette content (must be called outside any sokol-gfx pass)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fb` | `sfb_framebuffer` | Framebuffer object collecting render targets. † |
| `desc` | `const: @sfb_update_desc` | Framebuffer handle and pixel data used to update its image. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_update ( sfb_framebuffer fb , const sfb_update_desc * desc )
```

**Native result:** `void`.

**Call shape [`sfb_update`](../image.lm2#L56255):**

```lm2
image\gpu\sokol\sfb_update(input_fb input_desc)
```

**Implementation in header:** [sokol_framebuffer.h:5648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5648) · [LMX adapter: image.lm2:56248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56248)

Source: [sokol_framebuffer.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-542) · [LMX adapter: image.lm2:56248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56248) · [sokol_framebuffer.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-543) · [LMX adapter: image.lm2:56248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56248) · [sokol_framebuffer.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-543) · [LMX adapter: image.lm2:56248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56248)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_29e32547e7c87923"></a>
## `sfetch_bind_buffer`

bind a data buffer to a request (request must not currently have a buffer bound, must be called from response callback

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |
| `buffer` | `sfetch_range_t` | Memory range used to receive fetched file data. † |

```c
SOKOL_FETCH_API_DECL void sfetch_bind_buffer ( sfetch_handle_t h , sfetch_range_t buffer )
```

**Native result:** `void`.

**Call shape [`sfetch_bind_buffer`](../image.lm2#L56268):**

```lm2
image\gpu\sokol\sfetch_bind_buffer(input_h input_buffer)
```

**Implementation in header:** [sokol_fetch.h:2748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2748) · [LMX adapter: image.lm2:56260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56260)

Source: [sokol_fetch.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1105) · [LMX adapter: image.lm2:56260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56260) · [sokol_fetch.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1106) · [LMX adapter: image.lm2:56260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56260) · [sokol_fetch.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1106) · [LMX adapter: image.lm2:56260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56260)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1d1d0999cd245bf5"></a>
## `sfetch_cancel`

cancel a request that's in flight (will call response callback with .cancelled + .finished)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |

```c
SOKOL_FETCH_API_DECL void sfetch_cancel ( sfetch_handle_t h )
```

**Native result:** `void`.

**Call shape [`sfetch_cancel`](../image.lm2#L58311):**

```lm2
image\gpu\sokol\sfetch_cancel(input_h)
```

**Implementation in header:** [sokol_fetch.h:2795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2795) · [LMX adapter: image.lm2:58306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58306)

Source: [sokol_fetch.h:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1109) · [LMX adapter: image.lm2:58306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58306) · [sokol_fetch.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1110) · [LMX adapter: image.lm2:58306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58306)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d57e6fa33b499ea4"></a>
## `sfetch_continue`

continue a paused request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |

```c
SOKOL_FETCH_API_DECL void sfetch_continue ( sfetch_handle_t h )
```

**Native result:** `void`.

**Call shape [`sfetch_continue`](../image.lm2#L58317):**

```lm2
image\gpu\sokol\sfetch_continue(input_h)
```

**Implementation in header:** [sokol_fetch.h:2785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2785) · [LMX adapter: image.lm2:58306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58306)

Source: [sokol_fetch.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1113) · [LMX adapter: image.lm2:58306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58306) · [sokol_fetch.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1114) · [LMX adapter: image.lm2:58306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58306)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e030d28b9a93e786"></a>
## `sfetch_desc`

get the desc struct that was passed to sfetch_setup()

### Arguments

No arguments.

**LMX result type:** `sfetch_desc_t`.

```c
SOKOL_FETCH_API_DECL sfetch_desc_t sfetch_desc ( void )
```

**Native result:** `sfetch_desc_t`.

**Call shape [`sfetch_desc`](../image.lm2#L56944):**

```lm2
image\gpu\sokol\sfetch_desc()
```

**Implementation in header:** [sokol_fetch.h:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2679) · [LMX adapter: image.lm2:56938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56938)

Source: [sokol_fetch.h:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1091) · [LMX adapter: image.lm2:56938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56938) · [sokol_fetch.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1092) · [LMX adapter: image.lm2:56938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56938)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_c816a048b9fc50a1"></a>
## `sfetch_dowork`

do per-frame work, moves requests into and out of IO threads, and invokes response-callbacks

### Arguments

No arguments.

```c
SOKOL_FETCH_API_DECL void sfetch_dowork ( void )
```

**Native result:** `void`.

**Call shape [`sfetch_dowork`](../image.lm2#L57186):**

```lm2
image\gpu\sokol\sfetch_dowork()
```

**Implementation in header:** [sokol_fetch.h:2729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2729) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_fetch.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1102) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_fetch.h:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1103) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a423a31cacd78c04"></a>
## `sfetch_handle_valid`

return true if a handle is valid *and* the request is alive

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |

**LMX result type:** `native_bool`.

```c
SOKOL_FETCH_API_DECL bool sfetch_handle_valid ( sfetch_handle_t h )
```

**Native result:** `bool`.

**Call shape [`sfetch_handle_valid`](../image.lm2#L58291):**

```lm2
image\gpu\sokol\sfetch_handle_valid(input_h)
```

<a id="worked-capi_a423a31cacd78c04"></a>
**LMX example · `sfetch_handle_valid`**

Record the answer from `sfetch_handle_valid` and count true results.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sfetch_handle_valid(h)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [sokol_fetch.h:2693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2693) · [LMX adapter: image.lm2:58285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58285)

Source: [sokol_fetch.h:1100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1100) · [LMX adapter: image.lm2:58285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58285) · [sokol_fetch.h:1101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1101) · [LMX adapter: image.lm2:58285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58285)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_cd4725b56a252026"></a>
## `sfetch_max_path`

return the value of the SFETCH_MAX_PATH implementation config value

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_FETCH_API_DECL int sfetch_max_path ( void )
```

**Native result:** `int`.

**Call shape [`sfetch_max_path`](../image.lm2#L56735):**

```lm2
image\gpu\sokol\sfetch_max_path()
```

**Implementation in header:** [sokol_fetch.h:2689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2689) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

Source: [sokol_fetch.h:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1095) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687) · [sokol_fetch.h:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1096) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_335889a590959b85"></a>
## `sfetch_max_userdata_bytes`

return the max userdata size in number of bytes (SFETCH_MAX_USERDATA_UINT64 * sizeof(uint64_t))

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_FETCH_API_DECL int sfetch_max_userdata_bytes ( void )
```

**Native result:** `int`.

**Call shape [`sfetch_max_userdata_bytes`](../image.lm2#L56741):**

```lm2
image\gpu\sokol\sfetch_max_userdata_bytes()
```

**Implementation in header:** [sokol_fetch.h:2685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2685) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

Source: [sokol_fetch.h:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1093) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687) · [sokol_fetch.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1094) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_33535e37564a56ae"></a>
## `sfetch_pause`

pause a request (will call response callback each frame with .paused)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |

```c
SOKOL_FETCH_API_DECL void sfetch_pause ( sfetch_handle_t h )
```

**Native result:** `void`.

**Call shape [`sfetch_pause`](../image.lm2#L58323):**

```lm2
image\gpu\sokol\sfetch_pause(input_h)
```

**Implementation in header:** [sokol_fetch.h:2775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2775) · [LMX adapter: image.lm2:58306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58306)

Source: [sokol_fetch.h:1111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1111) · [LMX adapter: image.lm2:58306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58306) · [sokol_fetch.h:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1112) · [LMX adapter: image.lm2:58306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58306)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_284b03b8528bb0ac"></a>
## `sfetch_send`

send a fetch-request, get handle to request back

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `request` | `const: @sfetch_request_t` | Asynchronous file request specifying path, range, buffer and callback. † |

**LMX result type:** `sfetch_handle_t`.

```c
SOKOL_FETCH_API_DECL sfetch_handle_t sfetch_send ( const sfetch_request_t * request )
```

**Native result:** `sfetch_handle_t`.

**Call shape [`sfetch_send`](../image.lm2#L57480):**

```lm2
image\gpu\sokol\sfetch_send(input_request)
```

**Implementation in header:** [sokol_fetch.h:2703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2703) · [LMX adapter: image.lm2:57474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57474)

Source: [sokol_fetch.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1098) · [LMX adapter: image.lm2:57474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57474) · [sokol_fetch.h:1099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1099) · [LMX adapter: image.lm2:57474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57474) · [sokol_fetch.h:1099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1099) · [LMX adapter: image.lm2:57474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57474)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4d0aa44ade260cb3"></a>
## `sfetch_setup`

setup sokol-fetch (can be called on multiple threads)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sfetch_desc_t` | Asynchronous fetch limits, channel/lane counts and allocation/logging configuration. † |

```c
SOKOL_FETCH_API_DECL void sfetch_setup ( const sfetch_desc_t * desc )
```

**Native result:** `void`.

**Call shape [`sfetch_setup`](../image.lm2#L57469):**

```lm2
image\gpu\sokol\sfetch_setup(input_desc)
```

**Implementation in header:** [sokol_fetch.h:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2630) · [LMX adapter: image.lm2:57463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57463)

Source: [sokol_fetch.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1085) · [LMX adapter: image.lm2:57463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57463) · [sokol_fetch.h:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1086) · [LMX adapter: image.lm2:57463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57463) · [sokol_fetch.h:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1086) · [LMX adapter: image.lm2:57463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57463)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6ac27dcbe143a197"></a>
## `sfetch_shutdown`

discard a sokol-fetch context

### Arguments

No arguments.

```c
SOKOL_FETCH_API_DECL void sfetch_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`sfetch_shutdown`](../image.lm2#L57192):**

```lm2
image\gpu\sokol\sfetch_shutdown()
```

**Implementation in header:** [sokol_fetch.h:2658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2658) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_fetch.h:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1087) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_fetch.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1088) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a7de266250cd401c"></a>
## `sfetch_unbind_buffer`

clear the 'buffer binding' of a request, returns previous buffer pointer (can be 0), must be called from response callback

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `sfetch_handle_t` | Handle of an asynchronous resource-fetch request. † |

**LMX result type:** `@`.

```c
SOKOL_FETCH_API_DECL void * sfetch_unbind_buffer ( sfetch_handle_t h )
```

**Native result:** `void *`.

**Call shape [`sfetch_unbind_buffer`](../image.lm2#L58302):**

```lm2
image\gpu\sokol\sfetch_unbind_buffer(input_h)
```

**Implementation in header:** [sokol_fetch.h:2760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2760) · [LMX adapter: image.lm2:58295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58295)

Source: [sokol_fetch.h:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1107) · [LMX adapter: image.lm2:58295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58295) · [sokol_fetch.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1108) · [LMX adapter: image.lm2:58295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58295)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4d8a6f54865540f1"></a>
## `sfetch_valid`

return true if sokol-fetch has been setup

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_FETCH_API_DECL bool sfetch_valid ( void )
```

**Native result:** `bool`.

**Call shape [`sfetch_valid`](../image.lm2#L56809):**

```lm2
image\gpu\sokol\sfetch_valid()
```

**Implementation in header:** [sokol_fetch.h:2674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-2674) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

Source: [sokol_fetch.h:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1089) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755) · [sokol_fetch.h:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=en#line-1090) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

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

**Call shape [`sg_add_commit_listener`](../image.lm2#L58571):**

```lm2
image\gpu\sokol\sg_add_commit_listener(input_listener)
```

<a id="worked-capi_b1cea3acbd560b9f"></a>
**LMX example · `sg_add_commit_listener`**

Record the answer from `sg_add_commit_listener` and count true results.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sg_add_commit_listener(listener)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [sokol_gfx.h:30119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30119) · [LMX adapter: image.lm2:58566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566)

Source: [sokol_gfx.h:6293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6293) · [LMX adapter: image.lm2:58566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566) · [sokol_gfx.h:6293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6293) · [LMX adapter: image.lm2:58566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6293 (sokol: sg_add_commit_listener)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6293) · [LMX adapter: image.lm2:58566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566)


<a id="method-capi_09738acafa7e4d1a"></a>
## `sg_alloc_buffer`

separate resource allocation and initialization (for async setup)

### Arguments

No arguments.

**LMX result type:** `sg_buffer`.

```c
SOKOL_GFX_API_DECL sg_buffer sg_alloc_buffer ( void )
```

**Native result:** `sg_buffer`.

**Call shape [`sg_alloc_buffer`](../image.lm2#L56968):**

```lm2
image\gpu\sokol\sg_alloc_buffer()
```

**Implementation in header:** [sokol_gfx.h:28915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28915) · [LMX adapter: image.lm2:56962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56962)

Source: [sokol_gfx.h:6390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6390) · [LMX adapter: image.lm2:56962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56962) · [sokol_gfx.h:6391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6391) · [LMX adapter: image.lm2:56962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56962)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6391 (sokol: sg_alloc_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6391) · [LMX adapter: image.lm2:56962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56962)


<a id="method-capi_8c88be59670521a9"></a>
## `sg_alloc_image`

### Arguments

No arguments.

**LMX result type:** `sg_image`.

```c
SOKOL_GFX_API_DECL sg_image sg_alloc_image ( void )
```

**Native result:** `sg_image`.

**Call shape [`sg_alloc_image`](../image.lm2#L57001):**

```lm2
image\gpu\sokol\sg_alloc_image()
```

**Implementation in header:** [sokol_gfx.h:28922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28922) · [LMX adapter: image.lm2:56996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56996)

Source: [sokol_gfx.h:6392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6392) · [LMX adapter: image.lm2:56996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56996)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6392 (sokol: sg_alloc_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6392) · [LMX adapter: image.lm2:56996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56996)


<a id="method-capi_1f290f1c1e6f4239"></a>
## `sg_alloc_pipeline`

### Arguments

No arguments.

**LMX result type:** `sg_pipeline`.

```c
SOKOL_GFX_API_DECL sg_pipeline sg_alloc_pipeline ( void )
```

**Native result:** `sg_pipeline`.

**Call shape [`sg_alloc_pipeline`](../image.lm2#L57025):**

```lm2
image\gpu\sokol\sg_alloc_pipeline()
```

**Implementation in header:** [sokol_gfx.h:28943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28943) · [LMX adapter: image.lm2:57020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57020)

Source: [sokol_gfx.h:6395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6395) · [LMX adapter: image.lm2:57020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57020)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6395 (sokol: sg_alloc_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6395) · [LMX adapter: image.lm2:57020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57020)


<a id="method-capi_7a597791f21655cb"></a>
## `sg_alloc_sampler`

### Arguments

No arguments.

**LMX result type:** `sg_sampler`.

```c
SOKOL_GFX_API_DECL sg_sampler sg_alloc_sampler ( void )
```

**Native result:** `sg_sampler`.

**Call shape [`sg_alloc_sampler`](../image.lm2#L57033):**

```lm2
image\gpu\sokol\sg_alloc_sampler()
```

**Implementation in header:** [sokol_gfx.h:28929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28929) · [LMX adapter: image.lm2:57028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57028)

Source: [sokol_gfx.h:6393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6393) · [LMX adapter: image.lm2:57028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57028)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6393 (sokol: sg_alloc_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6393) · [LMX adapter: image.lm2:57028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57028)


<a id="method-capi_7782fbd68a4798e7"></a>
## `sg_alloc_shader`

### Arguments

No arguments.

**LMX result type:** `sg_shader`.

```c
SOKOL_GFX_API_DECL sg_shader sg_alloc_shader ( void )
```

**Native result:** `sg_shader`.

**Call shape [`sg_alloc_shader`](../image.lm2#L57041):**

```lm2
image\gpu\sokol\sg_alloc_shader()
```

**Implementation in header:** [sokol_gfx.h:28936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28936) · [LMX adapter: image.lm2:57036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57036)

Source: [sokol_gfx.h:6394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6394) · [LMX adapter: image.lm2:57036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57036)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6394 (sokol: sg_alloc_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6394) · [LMX adapter: image.lm2:57036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57036)


<a id="method-capi_20c05f0bb70312b2"></a>
## `sg_alloc_view`

### Arguments

No arguments.

**LMX result type:** `sg_view`.

```c
SOKOL_GFX_API_DECL sg_view sg_alloc_view ( void )
```

**Native result:** `sg_view`.

**Call shape [`sg_alloc_view`](../image.lm2#L57065):**

```lm2
image\gpu\sokol\sg_alloc_view()
```

**Implementation in header:** [sokol_gfx.h:28950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28950) · [LMX adapter: image.lm2:57060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57060)

Source: [sokol_gfx.h:6396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6396) · [LMX adapter: image.lm2:57060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57060)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6396 (sokol: sg_alloc_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6396) · [LMX adapter: image.lm2:57060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57060)


<a id="method-capi_5ef6423c728e1edd"></a>
## `sg_apply_bindings`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bindings` | `const: @sg_bindings` | Graphics bindings selecting the vertex/index buffers, images and samplers. † |

```c
SOKOL_GFX_API_DECL void sg_apply_bindings ( const sg_bindings * bindings )
```

**Native result:** `void`.

**Call shape [`sg_apply_bindings`](../image.lm2#L57489):**

```lm2
image\gpu\sokol\sg_apply_bindings(input_bindings)
```

**Implementation in header:** [sokol_gfx.h:29628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29628) · [LMX adapter: image.lm2:57485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57485)

Source: [sokol_gfx.h:6317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6317) · [LMX adapter: image.lm2:57485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57485)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6317 (sokol: sg_apply_bindings)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6317) · [LMX adapter: image.lm2:57485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57485)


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

**Call shape [`sg_apply_pipeline`](../image.lm2#L59166):**

```lm2
image\gpu\sokol\sg_apply_pipeline(input_pip)
```

**Implementation in header:** [sokol_gfx.h:29604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29604) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

Source: [sokol_gfx.h:6316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6316) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6316 (sokol: sg_apply_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6316) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)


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

**Call shape [`sg_apply_scissor_rect`](../image.lm2#L55906):**

```lm2
image\gpu\sokol\sg_apply_scissor_rect(input_x input_y input_width input_height input_origin_top_left)
```

**Implementation in header:** [sokol_gfx.h:29585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29585) · [LMX adapter: image.lm2:55897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55897)

Source: [sokol_gfx.h:6314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6314) · [LMX adapter: image.lm2:55897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55897)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6314 (sokol: sg_apply_scissor_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6314) · [LMX adapter: image.lm2:55897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55897)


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

**Call shape [`sg_apply_scissor_rectf`](../image.lm2#L55716):**

```lm2
image\gpu\sokol\sg_apply_scissor_rectf(input_x input_y input_width input_height input_origin_top_left)
```

**Implementation in header:** [sokol_gfx.h:29600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29600) · [LMX adapter: image.lm2:55707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55707)

Source: [sokol_gfx.h:6315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6315) · [LMX adapter: image.lm2:55707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55707)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6315 (sokol: sg_apply_scissor_rectf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6315) · [LMX adapter: image.lm2:55707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55707)


<a id="method-capi_1f513f20dc749dec"></a>
## `sg_apply_uniforms`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ub_slot` | `int` | Shader uniform-block slot receiving the supplied data. † |
| `data` | `const: @sg_range` | Memory-range descriptor pairing an address with its size. † |

```c
SOKOL_GFX_API_DECL void sg_apply_uniforms ( int ub_slot , const sg_range * data )
```

**Native result:** `void`.

**Call shape [`sg_apply_uniforms`](../image.lm2#L55941):**

```lm2
image\gpu\sokol\sg_apply_uniforms(input_ub_slot input_data)
```

**Implementation in header:** [sokol_gfx.h:29711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29711) · [LMX adapter: image.lm2:55935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55935)

Source: [sokol_gfx.h:6318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6318) · [LMX adapter: image.lm2:55935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55935) · [sokol_gfx.h:6318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6318) · [LMX adapter: image.lm2:55935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55935)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6318 (sokol: sg_apply_uniforms)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6318) · [LMX adapter: image.lm2:55935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55935)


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

**Call shape [`sg_apply_viewport`](../image.lm2#L55915):**

```lm2
image\gpu\sokol\sg_apply_viewport(input_x input_y input_width input_height input_origin_top_left)
```

**Implementation in header:** [sokol_gfx.h:29566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29566) · [LMX adapter: image.lm2:55897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55897)

Source: [sokol_gfx.h:6312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6312) · [LMX adapter: image.lm2:55897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55897)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6312 (sokol: sg_apply_viewport)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6312) · [LMX adapter: image.lm2:55897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55897)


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

**Call shape [`sg_apply_viewportf`](../image.lm2#L55725):**

```lm2
image\gpu\sokol\sg_apply_viewportf(input_x input_y input_width input_height input_origin_top_left)
```

**Implementation in header:** [sokol_gfx.h:29581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29581) · [LMX adapter: image.lm2:55707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55707)

Source: [sokol_gfx.h:6313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6313) · [LMX adapter: image.lm2:55707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55707)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6313 (sokol: sg_apply_viewportf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6313) · [LMX adapter: image.lm2:55707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55707)


<a id="method-capi_083a7f9f856384e9"></a>
## `sg_begin_pass`

render and compute functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pass` | `const: @sg_pass` | Render-pass attachments, clear/load actions and swapchain selection. † |

```c
SOKOL_GFX_API_DECL void sg_begin_pass ( const sg_pass * pass )
```

**Native result:** `void`.

**Call shape [`sg_begin_pass`](../image.lm2#L57580):**

```lm2
image\gpu\sokol\sg_begin_pass(input_pass)
```

**Implementation in header:** [sokol_gfx.h:29521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29521) · [LMX adapter: image.lm2:57575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57575)

Source: [sokol_gfx.h:6310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6310) · [LMX adapter: image.lm2:57575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57575) · [sokol_gfx.h:6311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6311) · [LMX adapter: image.lm2:57575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57575) · [sokol_gfx.h:6311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6311) · [LMX adapter: image.lm2:57575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57575)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6311 (sokol: sg_begin_pass)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6311) · [LMX adapter: image.lm2:57575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57575)


<a id="method-capi_f135ca15f0fa0ae5"></a>
## `sg_color_lerp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `color_a` | `const: @sg_color` | RGBA color value. † |
| `color_b` | `const: @sg_color` | RGBA color value. † |
| `amount` | `float` | Interpolation factor between the two input colors. † |

**LMX result type:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_lerp ( const sg_color * color_a , const sg_color * color_b , float amount )
```

**Native result:** `sg_color`.

**Call shape [`sg_color_lerp`](../image.lm2#L55966):**

```lm2
image\gpu\sokol\sg_color_lerp(input_color_a input_color_b input_amount)
```

**Implementation in header:** [sokol_color.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1114) · [LMX adapter: image.lm2:55958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958)

Source: [sokol_color.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-157) · [LMX adapter: image.lm2:55958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958) · [sokol_color.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-157) · [LMX adapter: image.lm2:55958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_47d704b9cc76d005"></a>
## `sg_color_lerp_precise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `color_a` | `const: @sg_color` | RGBA color value. † |
| `color_b` | `const: @sg_color` | RGBA color value. † |
| `amount` | `float` | Interpolation factor between the two input colors. † |

**LMX result type:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_lerp_precise ( const sg_color * color_a , const sg_color * color_b , float amount )
```

**Native result:** `sg_color`.

**Call shape [`sg_color_lerp_precise`](../image.lm2#L55973):**

```lm2
image\gpu\sokol\sg_color_lerp_precise(input_color_a input_color_b input_amount)
```

**Implementation in header:** [sokol_color.h:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1126) · [LMX adapter: image.lm2:55958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958)

Source: [sokol_color.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-158) · [LMX adapter: image.lm2:55958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958) · [sokol_color.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-158) · [LMX adapter: image.lm2:55958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55958)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_487ac5882f456983"></a>
## `sg_color_multiply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `color` | `const: @sg_color` | RGBA color value. † |
| `scale` | `float` | Scalar multiplier applied to the input color components. † |

**LMX result type:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_multiply ( const sg_color * color , float scale )
```

**Native result:** `sg_color`.

**Call shape [`sg_color_multiply`](../image.lm2#L55953):**

```lm2
image\gpu\sokol\sg_color_multiply(input_color input_scale)
```

**Implementation in header:** [sokol_color.h:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1138) · [LMX adapter: image.lm2:55946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55946)

Source: [sokol_color.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-159) · [LMX adapter: image.lm2:55946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55946) · [sokol_color.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-159) · [LMX adapter: image.lm2:55946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55946)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e1680854d18b5ae7"></a>
## `sg_commit`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_commit ( void )
```

**Native result:** `void`.

**Call shape [`sg_commit`](../image.lm2#L57197):**

```lm2
image\gpu\sokol\sg_commit()
```

**Implementation in header:** [sokol_gfx.h:29857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29857) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gfx.h:6325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6325) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6325 (sokol: sg_commit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6325) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_d8914ac9086374e8"></a>
## `sg_copy_buffer_to_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_copy_buffer_to_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_copy_buffer_to_buffer ( const sg_copy_buffer_to_buffer_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_copy_buffer_to_buffer`](../image.lm2#L57520):**

```lm2
image\gpu\sokol\sg_copy_buffer_to_buffer(input_desc)
```

**Implementation in header:** [sokol_gfx.h:30002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30002) · [LMX adapter: image.lm2:57515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57515)

Source: [sokol_gfx.h:6334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6334) · [LMX adapter: image.lm2:57515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57515)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6334 (sokol: sg_copy_buffer_to_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6334) · [LMX adapter: image.lm2:57515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57515)


<a id="method-capi_c78ffec26a83a3f8"></a>
## `sg_copy_buffer_to_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_copy_buffer_to_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_copy_buffer_to_image ( const sg_copy_buffer_to_image_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_copy_buffer_to_image`](../image.lm2#L57530):**

```lm2
image\gpu\sokol\sg_copy_buffer_to_image(input_desc)
```

**Implementation in header:** [sokol_gfx.h:30031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30031) · [LMX adapter: image.lm2:57525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57525)

Source: [sokol_gfx.h:6335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6335) · [LMX adapter: image.lm2:57525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57525)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6335 (sokol: sg_copy_buffer_to_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6335) · [LMX adapter: image.lm2:57525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57525)


<a id="method-capi_9ae0a1c3111dc8ee"></a>
## `sg_copy_image_to_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_copy_image_to_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_copy_image_to_image ( const sg_copy_image_to_image_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_copy_image_to_image`](../image.lm2#L57540):**

```lm2
image\gpu\sokol\sg_copy_image_to_image(input_desc)
```

**Implementation in header:** [sokol_gfx.h:30067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30067) · [LMX adapter: image.lm2:57535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57535)

Source: [sokol_gfx.h:6336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6336) · [LMX adapter: image.lm2:57535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57535)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6336 (sokol: sg_copy_image_to_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6336) · [LMX adapter: image.lm2:57535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57535)


<a id="method-capi_6327a15c0ca548e6"></a>
## `sg_d3d11_device`

D3D11: return ID3D11Device

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_d3d11_device ( void )
```

**Native result:** `const void *`.

**Call shape [`sg_d3d11_device`](../image.lm2#L56588):**

```lm2
image\gpu\sokol\sg_d3d11_device()
```

**Implementation in header:** [sokol_gfx.h:30548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30548) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_gfx.h:6546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6546) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6547) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6547 (sokol: sg_d3d11_device)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6547) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_ff2fbfe62da9a483"></a>
## `sg_d3d11_device_context`

D3D11: return ID3D11DeviceContext

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_d3d11_device_context ( void )
```

**Native result:** `const void *`.

**Call shape [`sg_d3d11_device_context`](../image.lm2#L56594):**

```lm2
image\gpu\sokol\sg_d3d11_device_context()
```

**Implementation in header:** [sokol_gfx.h:30556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30556) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_gfx.h:6548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6548) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6549) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6549 (sokol: sg_d3d11_device_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6549) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_50a0653fa3bea8e9"></a>
## `sg_d3d11_query_buffer_info`

D3D11: get internal buffer resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_d3d11_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_buffer_info sg_d3d11_query_buffer_info ( sg_buffer buf )
```

**Native result:** `sg_d3d11_buffer_info`.

**Call shape [`sg_d3d11_query_buffer_info`](../image.lm2#L58423):**

```lm2
image\gpu\sokol\sg_d3d11_query_buffer_info(input_buf)
```

**Implementation in header:** [sokol_gfx.h:30564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30564) · [LMX adapter: image.lm2:58417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58417)

Source: [sokol_gfx.h:6550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6550) · [LMX adapter: image.lm2:58417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58417) · [sokol_gfx.h:6551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6551) · [LMX adapter: image.lm2:58417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58417)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6551 (sokol: sg_d3d11_query_buffer_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6551) · [LMX adapter: image.lm2:58417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58417)


<a id="method-capi_ca06fc0762145145"></a>
## `sg_d3d11_query_image_info`

D3D11: get internal image resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_d3d11_image_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_image_info sg_d3d11_query_image_info ( sg_image img )
```

**Native result:** `sg_d3d11_image_info`.

**Call shape [`sg_d3d11_query_image_info`](../image.lm2#L58832):**

```lm2
image\gpu\sokol\sg_d3d11_query_image_info(input_img)
```

**Implementation in header:** [sokol_gfx.h:30578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30578) · [LMX adapter: image.lm2:58826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58826)

Source: [sokol_gfx.h:6552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6552) · [LMX adapter: image.lm2:58826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58826) · [sokol_gfx.h:6553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6553) · [LMX adapter: image.lm2:58826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58826)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6553 (sokol: sg_d3d11_query_image_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6553) · [LMX adapter: image.lm2:58826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58826)


<a id="method-capi_fc6dbc9febb90a87"></a>
## `sg_d3d11_query_pipeline_info`

D3D11: get internal pipeline resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

**LMX result type:** `sg_d3d11_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_pipeline_info sg_d3d11_query_pipeline_info ( sg_pipeline pip )
```

**Native result:** `sg_d3d11_pipeline_info`.

**Call shape [`sg_d3d11_query_pipeline_info`](../image.lm2#L59111):**

```lm2
image\gpu\sokol\sg_d3d11_query_pipeline_info(input_pip)
```

**Implementation in header:** [sokol_gfx.h:30626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30626) · [LMX adapter: image.lm2:59105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59105)

Source: [sokol_gfx.h:6558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6558) · [LMX adapter: image.lm2:59105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59105) · [sokol_gfx.h:6559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6559) · [LMX adapter: image.lm2:59105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59105)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6559 (sokol: sg_d3d11_query_pipeline_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6559) · [LMX adapter: image.lm2:59105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59105)


<a id="method-capi_afee6860332f9683"></a>
## `sg_d3d11_query_sampler_info`

D3D11: get internal sampler resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

**LMX result type:** `sg_d3d11_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_sampler_info sg_d3d11_query_sampler_info ( sg_sampler smp )
```

**Native result:** `sg_d3d11_sampler_info`.

**Call shape [`sg_d3d11_query_sampler_info`](../image.lm2#L59291):**

```lm2
image\gpu\sokol\sg_d3d11_query_sampler_info(input_smp)
```

**Implementation in header:** [sokol_gfx.h:30594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30594) · [LMX adapter: image.lm2:59285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59285)

Source: [sokol_gfx.h:6554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6554) · [LMX adapter: image.lm2:59285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59285) · [sokol_gfx.h:6555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6555) · [LMX adapter: image.lm2:59285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59285)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6555 (sokol: sg_d3d11_query_sampler_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6555) · [LMX adapter: image.lm2:59285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59285)


<a id="method-capi_fc09662a54efe2c2"></a>
## `sg_d3d11_query_shader_info`

D3D11: get internal shader resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

**LMX result type:** `sg_d3d11_shader_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_shader_info sg_d3d11_query_shader_info ( sg_shader shd )
```

**Native result:** `sg_d3d11_shader_info`.

**Call shape [`sg_d3d11_query_shader_info`](../image.lm2#L59418):**

```lm2
image\gpu\sokol\sg_d3d11_query_shader_info(input_shd)
```

**Implementation in header:** [sokol_gfx.h:30608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30608) · [LMX adapter: image.lm2:59412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59412)

Source: [sokol_gfx.h:6556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6556) · [LMX adapter: image.lm2:59412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59412) · [sokol_gfx.h:6557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6557) · [LMX adapter: image.lm2:59412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59412)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6557 (sokol: sg_d3d11_query_shader_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6557) · [LMX adapter: image.lm2:59412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59412)


<a id="method-capi_917a2c5203f338a0"></a>
## `sg_d3d11_query_view_info`

D3D11: get internal view resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_d3d11_view_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_view_info sg_d3d11_query_view_info ( sg_view view )
```

**Native result:** `sg_d3d11_view_info`.

**Call shape [`sg_d3d11_query_view_info`](../image.lm2#L59614):**

```lm2
image\gpu\sokol\sg_d3d11_query_view_info(input_view)
```

**Implementation in header:** [sokol_gfx.h:30643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30643) · [LMX adapter: image.lm2:59608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59608)

Source: [sokol_gfx.h:6560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6560) · [LMX adapter: image.lm2:59608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59608) · [sokol_gfx.h:6561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6561) · [LMX adapter: image.lm2:59608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59608)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6561 (sokol: sg_d3d11_query_view_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6561) · [LMX adapter: image.lm2:59608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59608)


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

**Call shape [`sg_dealloc_buffer`](../image.lm2#L58481):**

```lm2
image\gpu\sokol\sg_dealloc_buffer(input_buf)
```

**Implementation in header:** [sokol_gfx.h:28957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28957) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)

Source: [sokol_gfx.h:6397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6397) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6397 (sokol: sg_dealloc_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6397) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)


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

**Call shape [`sg_dealloc_image`](../image.lm2#L58924):**

```lm2
image\gpu\sokol\sg_dealloc_image(input_img)
```

**Implementation in header:** [sokol_gfx.h:28970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28970) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)

Source: [sokol_gfx.h:6398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6398) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6398 (sokol: sg_dealloc_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6398) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)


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

**Call shape [`sg_dealloc_pipeline`](../image.lm2#L59171):**

```lm2
image\gpu\sokol\sg_dealloc_pipeline(input_pip)
```

**Implementation in header:** [sokol_gfx.h:29009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29009) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

Source: [sokol_gfx.h:6401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6401) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6401 (sokol: sg_dealloc_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6401) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)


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

**Call shape [`sg_dealloc_sampler`](../image.lm2#L59356):**

```lm2
image\gpu\sokol\sg_dealloc_sampler(input_smp)
```

**Implementation in header:** [sokol_gfx.h:28983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28983) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)

Source: [sokol_gfx.h:6399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6399) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6399 (sokol: sg_dealloc_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6399) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)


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

**Call shape [`sg_dealloc_shader`](../image.lm2#L59483):**

```lm2
image\gpu\sokol\sg_dealloc_shader(input_shd)
```

**Implementation in header:** [sokol_gfx.h:28996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28996) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

Source: [sokol_gfx.h:6400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6400) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6400 (sokol: sg_dealloc_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6400) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)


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

**Call shape [`sg_dealloc_view`](../image.lm2#L59687):**

```lm2
image\gpu\sokol\sg_dealloc_view(input_view)
```

**Implementation in header:** [sokol_gfx.h:29022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29022) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)

Source: [sokol_gfx.h:6402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6402) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6402 (sokol: sg_dealloc_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6402) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)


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

**Call shape [`sg_destroy_buffer`](../image.lm2#L58486):**

```lm2
image\gpu\sokol\sg_destroy_buffer(input_buf)
```

**Implementation in header:** [sokol_gfx.h:29425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29425) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)

Source: [sokol_gfx.h:6303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6303) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6303 (sokol: sg_destroy_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6303) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)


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

**Call shape [`sg_destroy_image`](../image.lm2#L58929):**

```lm2
image\gpu\sokol\sg_destroy_image(input_img)
```

**Implementation in header:** [sokol_gfx.h:29441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29441) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)

Source: [sokol_gfx.h:6304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6304) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6304 (sokol: sg_destroy_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6304) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)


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

**Call shape [`sg_destroy_pipeline`](../image.lm2#L59176):**

```lm2
image\gpu\sokol\sg_destroy_pipeline(input_pip)
```

**Implementation in header:** [sokol_gfx.h:29489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29489) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

Source: [sokol_gfx.h:6307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6307) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6307 (sokol: sg_destroy_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6307) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)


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

**Call shape [`sg_destroy_sampler`](../image.lm2#L59361):**

```lm2
image\gpu\sokol\sg_destroy_sampler(input_smp)
```

**Implementation in header:** [sokol_gfx.h:29457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29457) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)

Source: [sokol_gfx.h:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6305) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6305 (sokol: sg_destroy_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6305) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)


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

**Call shape [`sg_destroy_shader`](../image.lm2#L59488):**

```lm2
image\gpu\sokol\sg_destroy_shader(input_shd)
```

**Implementation in header:** [sokol_gfx.h:29473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29473) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

Source: [sokol_gfx.h:6306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6306) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6306 (sokol: sg_destroy_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6306) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)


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

**Call shape [`sg_destroy_view`](../image.lm2#L59692):**

```lm2
image\gpu\sokol\sg_destroy_view(input_view)
```

**Implementation in header:** [sokol_gfx.h:29505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29505) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)

Source: [sokol_gfx.h:6308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6308) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6308 (sokol: sg_destroy_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6308) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)


<a id="method-capi_4ae8db1f0b6a6dd8"></a>
## `sg_disable_stats`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_disable_stats ( void )
```

**Native result:** `void`.

**Call shape [`sg_disable_stats`](../image.lm2#L57202):**

```lm2
image\gpu\sokol\sg_disable_stats()
```

**Implementation in header:** [sokol_gfx.h:30134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30134) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gfx.h:6424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6424) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6424 (sokol: sg_disable_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6424) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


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

**Call shape [`sg_dispatch`](../image.lm2#L55585):**

```lm2
image\gpu\sokol\sg_dispatch(input_num_groups_x input_num_groups_y input_num_groups_z)
```

**Implementation in header:** [sokol_gfx.h:29798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29798) · [LMX adapter: image.lm2:55579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55579)

Source: [sokol_gfx.h:6322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6322) · [LMX adapter: image.lm2:55579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55579) · [sokol_gfx.h:6322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6322) · [LMX adapter: image.lm2:55579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55579)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6322 (sokol: sg_dispatch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6322) · [LMX adapter: image.lm2:55579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55579)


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

**Call shape [`sg_dispatch_indirect`](../image.lm2#L56279):**

```lm2
image\gpu\sokol\sg_dispatch_indirect(input_buf input_offset)
```

<a id="worked-capi_a79e48141c6eb60e"></a>
**LMX example · `sg_dispatch_indirect`**

Count calls to `sg_dispatch_indirect` while processing the next item.

```lm2
if: hasItem
    image\gpu\sokol\sg_dispatch_indirect(buf offset)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [sokol_gfx.h:29817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29817) · [LMX adapter: image.lm2:56273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)

Source: [sokol_gfx.h:6323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6323) · [LMX adapter: image.lm2:56273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273) · [sokol_gfx.h:6323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6323) · [LMX adapter: image.lm2:56273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6323 (sokol: sg_dispatch_indirect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6323) · [LMX adapter: image.lm2:56273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)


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

**Call shape [`sg_draw`](../image.lm2#L55510):**

```lm2
image\gpu\sokol\sg_draw(input_base_element input_num_elements input_num_instances)
```

**Implementation in header:** [sokol_gfx.h:29742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29742) · [LMX adapter: image.lm2:55504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55504)

Source: [sokol_gfx.h:6319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6319) · [LMX adapter: image.lm2:55504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55504)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6319 (sokol: sg_draw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6319) · [LMX adapter: image.lm2:55504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55504)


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

**Call shape [`sg_draw_ex`](../image.lm2#L55500):**

```lm2
image\gpu\sokol\sg_draw_ex(input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
```

**Implementation in header:** [sokol_gfx.h:29757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29757) · [LMX adapter: image.lm2:55492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55492)

Source: [sokol_gfx.h:6320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6320) · [LMX adapter: image.lm2:55492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55492) · [sokol_gfx.h:6320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6320) · [LMX adapter: image.lm2:55492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55492)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6320 (sokol: sg_draw_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6320) · [LMX adapter: image.lm2:55492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55492)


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

**Call shape [`sg_draw_indirect`](../image.lm2#L56285):**

```lm2
image\gpu\sokol\sg_draw_indirect(input_buf input_offset)
```

<a id="worked-capi_9224b9376933d079"></a>
**LMX example · `sg_draw_indirect`**

Count calls to `sg_draw_indirect` while processing the next item.

```lm2
if: hasItem
    image\gpu\sokol\sg_draw_indirect(buf offset)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [sokol_gfx.h:29772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29772) · [LMX adapter: image.lm2:56273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)

Source: [sokol_gfx.h:6321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6321) · [LMX adapter: image.lm2:56273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273) · [sokol_gfx.h:6321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6321) · [LMX adapter: image.lm2:56273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6321 (sokol: sg_draw_indirect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6321) · [LMX adapter: image.lm2:56273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56273)


<a id="method-capi_0f85543de587714e"></a>
## `sg_enable_stats`

frame and total stats

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_enable_stats ( void )
```

**Native result:** `void`.

**Call shape [`sg_enable_stats`](../image.lm2#L57208):**

```lm2
image\gpu\sokol\sg_enable_stats()
```

**Implementation in header:** [sokol_gfx.h:30129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30129) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gfx.h:6422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6422) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_gfx.h:6423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6423) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6423 (sokol: sg_enable_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6423) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_5820b1e798b883c5"></a>
## `sg_end_pass`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_end_pass ( void )
```

**Native result:** `void`.

**Call shape [`sg_end_pass`](../image.lm2#L57213):**

```lm2
image\gpu\sokol\sg_end_pass()
```

**Implementation in header:** [sokol_gfx.h:29843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29843) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gfx.h:6324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6324) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6324 (sokol: sg_end_pass)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6324) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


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

**Call shape [`sg_fail_buffer`](../image.lm2#L58491):**

```lm2
image\gpu\sokol\sg_fail_buffer(input_buf)
```

**Implementation in header:** [sokol_gfx.h:29215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29215) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)

Source: [sokol_gfx.h:6415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6415) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6415 (sokol: sg_fail_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6415) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)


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

**Call shape [`sg_fail_image`](../image.lm2#L58934):**

```lm2
image\gpu\sokol\sg_fail_image(input_img)
```

**Implementation in header:** [sokol_gfx.h:29228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29228) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)

Source: [sokol_gfx.h:6416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6416) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6416 (sokol: sg_fail_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6416) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)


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

**Call shape [`sg_fail_pipeline`](../image.lm2#L59181):**

```lm2
image\gpu\sokol\sg_fail_pipeline(input_pip)
```

**Implementation in header:** [sokol_gfx.h:29267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29267) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

Source: [sokol_gfx.h:6419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6419) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6419 (sokol: sg_fail_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6419) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)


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

**Call shape [`sg_fail_sampler`](../image.lm2#L59366):**

```lm2
image\gpu\sokol\sg_fail_sampler(input_smp)
```

**Implementation in header:** [sokol_gfx.h:29241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29241) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)

Source: [sokol_gfx.h:6417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6417) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6417 (sokol: sg_fail_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6417) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)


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

**Call shape [`sg_fail_shader`](../image.lm2#L59493):**

```lm2
image\gpu\sokol\sg_fail_shader(input_shd)
```

**Implementation in header:** [sokol_gfx.h:29254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29254) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

Source: [sokol_gfx.h:6418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6418) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6418 (sokol: sg_fail_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6418) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)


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

**Call shape [`sg_fail_view`](../image.lm2#L59697):**

```lm2
image\gpu\sokol\sg_fail_view(input_view)
```

**Implementation in header:** [sokol_gfx.h:29280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29280) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)

Source: [sokol_gfx.h:6420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6420) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6420 (sokol: sg_fail_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6420) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)


<a id="method-capi_40c4068eba976987"></a>
## `sg_gl_query_buffer_info`

GL: get internal buffer resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_gl_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_gl_buffer_info sg_gl_query_buffer_info ( sg_buffer buf )
```

**Native result:** `sg_gl_buffer_info`.

**Call shape [`sg_gl_query_buffer_info`](../image.lm2#L58433):**

```lm2
image\gpu\sokol\sg_gl_query_buffer_info(input_buf)
```

**Implementation in header:** [sokol_gfx.h:30937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30937) · [LMX adapter: image.lm2:58427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58427)

Source: [sokol_gfx.h:6605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6605) · [LMX adapter: image.lm2:58427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58427) · [sokol_gfx.h:6606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6606) · [LMX adapter: image.lm2:58427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58427)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6606 (sokol: sg_gl_query_buffer_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6606) · [LMX adapter: image.lm2:58427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58427)


<a id="method-capi_7638835bd159df24"></a>
## `sg_gl_query_image_info`

GL: get internal image resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_gl_image_info`.

```c
SOKOL_GFX_API_DECL sg_gl_image_info sg_gl_query_image_info ( sg_image img )
```

**Native result:** `sg_gl_image_info`.

**Call shape [`sg_gl_query_image_info`](../image.lm2#L58842):**

```lm2
image\gpu\sokol\sg_gl_query_image_info(input_img)
```

**Implementation in header:** [sokol_gfx.h:30954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30954) · [LMX adapter: image.lm2:58836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58836)

Source: [sokol_gfx.h:6607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6607) · [LMX adapter: image.lm2:58836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58836) · [sokol_gfx.h:6608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6608) · [LMX adapter: image.lm2:58836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58836)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6608 (sokol: sg_gl_query_image_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6608) · [LMX adapter: image.lm2:58836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58836)


<a id="method-capi_7f8b0113b465c04b"></a>
## `sg_gl_query_sampler_info`

GL: get internal sampler resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

**LMX result type:** `sg_gl_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_gl_sampler_info sg_gl_query_sampler_info ( sg_sampler smp )
```

**Native result:** `sg_gl_sampler_info`.

**Call shape [`sg_gl_query_sampler_info`](../image.lm2#L59301):**

```lm2
image\gpu\sokol\sg_gl_query_sampler_info(input_smp)
```

**Implementation in header:** [sokol_gfx.h:30972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30972) · [LMX adapter: image.lm2:59295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59295)

Source: [sokol_gfx.h:6609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6609) · [LMX adapter: image.lm2:59295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59295) · [sokol_gfx.h:6610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6610) · [LMX adapter: image.lm2:59295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59295)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6610 (sokol: sg_gl_query_sampler_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6610) · [LMX adapter: image.lm2:59295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59295)


<a id="method-capi_3788fdb4396a0267"></a>
## `sg_gl_query_shader_info`

GL: get internal shader resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

**LMX result type:** `sg_gl_shader_info`.

```c
SOKOL_GFX_API_DECL sg_gl_shader_info sg_gl_query_shader_info ( sg_shader shd )
```

**Native result:** `sg_gl_shader_info`.

**Call shape [`sg_gl_query_shader_info`](../image.lm2#L59428):**

```lm2
image\gpu\sokol\sg_gl_query_shader_info(input_shd)
```

**Implementation in header:** [sokol_gfx.h:30986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30986) · [LMX adapter: image.lm2:59422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59422)

Source: [sokol_gfx.h:6611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6611) · [LMX adapter: image.lm2:59422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59422) · [sokol_gfx.h:6612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6612) · [LMX adapter: image.lm2:59422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59422)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6612 (sokol: sg_gl_query_shader_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6612) · [LMX adapter: image.lm2:59422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59422)


<a id="method-capi_e8b895ded74f4817"></a>
## `sg_gl_query_view_info`

GL: get internal view resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_gl_view_info`.

```c
SOKOL_GFX_API_DECL sg_gl_view_info sg_gl_query_view_info ( sg_view view )
```

**Native result:** `sg_gl_view_info`.

**Call shape [`sg_gl_query_view_info`](../image.lm2#L59624):**

```lm2
image\gpu\sokol\sg_gl_query_view_info(input_view)
```

**Implementation in header:** [sokol_gfx.h:31000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-31000) · [LMX adapter: image.lm2:59618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59618)

Source: [sokol_gfx.h:6613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6613) · [LMX adapter: image.lm2:59618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59618) · [sokol_gfx.h:6614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6614) · [LMX adapter: image.lm2:59618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59618)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6614 (sokol: sg_gl_query_view_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6614) · [LMX adapter: image.lm2:59618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59618)


<a id="method-capi_7d6d9d0b4b33f8b5"></a>
## `sg_init_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |
| `desc` | `const: @sg_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_buffer ( sg_buffer buf , const sg_buffer_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_buffer`](../image.lm2#L56296):**

```lm2
image\gpu\sokol\sg_init_buffer(input_buf input_desc)
```

**Implementation in header:** [sokol_gfx.h:29035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29035) · [LMX adapter: image.lm2:56290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56290)

Source: [sokol_gfx.h:6403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6403) · [LMX adapter: image.lm2:56290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56290)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6403 (sokol: sg_init_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6403) · [LMX adapter: image.lm2:56290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56290)


<a id="method-capi_bf8bf5c38ced686b"></a>
## `sg_init_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |
| `desc` | `const: @sg_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_image ( sg_image img , const sg_image_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_image`](../image.lm2#L56307):**

```lm2
image\gpu\sokol\sg_init_image(input_img input_desc)
```

**Implementation in header:** [sokol_gfx.h:29051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29051) · [LMX adapter: image.lm2:56301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56301)

Source: [sokol_gfx.h:6404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6404) · [LMX adapter: image.lm2:56301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56301)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6404 (sokol: sg_init_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6404) · [LMX adapter: image.lm2:56301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56301)


<a id="method-capi_c0710656402da259"></a>
## `sg_init_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |
| `desc` | `const: @sg_pipeline_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_pipeline ( sg_pipeline pip , const sg_pipeline_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_pipeline`](../image.lm2#L56318):**

```lm2
image\gpu\sokol\sg_init_pipeline(input_pip input_desc)
```

**Implementation in header:** [sokol_gfx.h:29099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29099) · [LMX adapter: image.lm2:56312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56312)

Source: [sokol_gfx.h:6407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6407) · [LMX adapter: image.lm2:56312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56312)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6407 (sokol: sg_init_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6407) · [LMX adapter: image.lm2:56312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56312)


<a id="method-capi_acf346912ad5c88d"></a>
## `sg_init_sampler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smg` | `sg_sampler` | Texture-sampling state resource handle. † |
| `desc` | `const: @sg_sampler_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_sampler ( sg_sampler smg , const sg_sampler_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_sampler`](../image.lm2#L56356):**

```lm2
image\gpu\sokol\sg_init_sampler(input_smg input_desc)
```

**Implementation in header:** [sokol_gfx.h:29067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29067) · [LMX adapter: image.lm2:56350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56350)

Source: [sokol_gfx.h:6405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6405) · [LMX adapter: image.lm2:56350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56350)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6405 (sokol: sg_init_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6405) · [LMX adapter: image.lm2:56350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56350)


<a id="method-capi_37749d756578ae63"></a>
## `sg_init_shader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |
| `desc` | `const: @sg_shader_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_shader ( sg_shader shd , const sg_shader_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_shader`](../image.lm2#L56367):**

```lm2
image\gpu\sokol\sg_init_shader(input_shd input_desc)
```

**Implementation in header:** [sokol_gfx.h:29083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29083) · [LMX adapter: image.lm2:56361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56361)

Source: [sokol_gfx.h:6406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6406) · [LMX adapter: image.lm2:56361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56361)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6406 (sokol: sg_init_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6406) · [LMX adapter: image.lm2:56361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56361)


<a id="method-capi_500ff17eb1bddbbf"></a>
## `sg_init_view`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |
| `desc` | `const: @sg_view_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_init_view ( sg_view view , const sg_view_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_init_view`](../image.lm2#L56378):**

```lm2
image\gpu\sokol\sg_init_view(input_view input_desc)
```

**Implementation in header:** [sokol_gfx.h:29115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29115) · [LMX adapter: image.lm2:56372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56372)

Source: [sokol_gfx.h:6408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6408) · [LMX adapter: image.lm2:56372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56372)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6408 (sokol: sg_init_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6408) · [LMX adapter: image.lm2:56372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56372)


<a id="method-capi_fc707a7d40365aa3"></a>
## `sg_install_trace_hooks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `trace_hooks` | `const: @sg_trace_hooks` | Callbacks observing graphics API operations for tracing. † |

**LMX result type:** `sg_trace_hooks`.

```c
SOKOL_GFX_API_DECL sg_trace_hooks sg_install_trace_hooks ( const sg_trace_hooks * trace_hooks )
```

**Native result:** `sg_trace_hooks`.

**Call shape [`sg_install_trace_hooks`](../image.lm2#L57657):**

```lm2
image\gpu\sokol\sg_install_trace_hooks(input_trace_hooks)
```

<a id="worked-capi_fc707a7d40365aa3"></a>
**LMX example · `sg_install_trace_hooks`**

Collect the inputs of `sg_install_trace_hooks` in one method description.

```lm2
ReadSgInstallTraceHooks:
    const: @image\gpu\sokol\sg_trace_hooks: trace_hooks
    return: image\gpu\sokol\sg_trace_hooks
    run:
        return: image\gpu\sokol\sg_install_trace_hooks(trace_hooks)
```

Calling `run` yields a `sg_trace_hooks` value that another method of the same input type can receive.

**Implementation in header:** [sokol_gfx.h:28901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28901) · [LMX adapter: image.lm2:57652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57652)

Source: [sokol_gfx.h:6290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6290) · [LMX adapter: image.lm2:57652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57652) · [sokol_gfx.h:6290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6290) · [LMX adapter: image.lm2:57652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57652)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6290 (sokol: sg_install_trace_hooks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6290) · [LMX adapter: image.lm2:57652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57652)


<a id="method-capi_5ba9f62d7d2ec7ef"></a>
## `sg_isvalid`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_isvalid ( void )
```

**Native result:** `bool`.

**Call shape [`sg_isvalid`](../image.lm2#L56814):**

```lm2
image\gpu\sokol\sg_isvalid()
```

<a id="worked-capi_5ba9f62d7d2ec7ef"></a>
**LMX example · `sg_isvalid`**

Record the answer from `sg_isvalid` and count true results.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sg_isvalid()
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [sokol_gfx.h:28818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28818) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

Source: [sokol_gfx.h:6288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6288) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6288 (sokol: sg_isvalid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6288) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)


<a id="method-capi_0c6947c205901ea5"></a>
## `sg_make_buffer`

resource creation and destruction

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_buffer`.

```c
SOKOL_GFX_API_DECL sg_buffer sg_make_buffer ( const sg_buffer_desc * desc )
```

**Native result:** `sg_buffer`.

**Call shape [`sg_make_buffer`](../image.lm2#L57500):**

```lm2
image\gpu\sokol\sg_make_buffer(input_desc)
```

**Implementation in header:** [sokol_gfx.h:29335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29335) · [LMX adapter: image.lm2:57494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57494)

Source: [sokol_gfx.h:6296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6296) · [LMX adapter: image.lm2:57494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57494) · [sokol_gfx.h:6297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6297) · [LMX adapter: image.lm2:57494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57494)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6297 (sokol: sg_make_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6297) · [LMX adapter: image.lm2:57494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57494)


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

**Call shape [`sg_make_color`](../image.lm2#L60210):**

```lm2
image\gpu\sokol\sg_make_color(input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_color.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1043) · [LMX adapter: image.lm2:60202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60202)

Source: [sokol_color.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1043) · [LMX adapter: image.lm2:60202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60202)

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

**Call shape [`sg_make_color_1i`](../image.lm2#L60102):**

```lm2
image\gpu\sokol\sg_make_color_1i(input_rgba)
```

<a id="worked-capi_847faeaf4c70010c"></a>
**LMX example · `sg_make_color_1i`**

Collect the inputs of `sg_make_color_1i` in one method description.

```lm2
ReadSgMakeColor1i:
    uint32_t: rgba
    return: image\gpu\sokol\sg_color
    run:
        return: image\gpu\sokol\sg_make_color_1i(rgba)
```

Calling `run` yields a `sg_color` value that another method of the same input type can receive.

**Implementation in header:** [sokol_color.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1105) · [LMX adapter: image.lm2:60097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60097)

Source: [sokol_color.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-156) · [LMX adapter: image.lm2:60097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60097)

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

**Call shape [`sg_make_color_4b`](../image.lm2#L60218):**

```lm2
image\gpu\sokol\sg_make_color_4b(input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_color.h:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-1096) · [LMX adapter: image.lm2:60202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60202)

Source: [sokol_color.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=en#line-155) · [LMX adapter: image.lm2:60202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60202)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_cce7d56c35ad349b"></a>
## `sg_make_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_image`.

```c
SOKOL_GFX_API_DECL sg_image sg_make_image ( const sg_image_desc * desc )
```

**Native result:** `sg_image`.

**Call shape [`sg_make_image`](../image.lm2#L57561):**

```lm2
image\gpu\sokol\sg_make_image(input_desc)
```

<a id="worked-capi_cce7d56c35ad349b"></a>
**LMX example · `sg_make_image`**

Collect the inputs of `sg_make_image` in one method description.

```lm2
ReadSgMakeImage:
    const: @image\gpu\sokol\sg_image_desc: desc
    return: image\gpu\sokol\sg_image
    run:
        return: image\gpu\sokol\sg_make_image(desc)
```

Calling `run` yields a `sg_image` value that another method of the same input type can receive.

**Implementation in header:** [sokol_gfx.h:29350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29350) · [LMX adapter: image.lm2:57556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57556)

Source: [sokol_gfx.h:6298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6298) · [LMX adapter: image.lm2:57556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57556)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6298 (sokol: sg_make_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6298) · [LMX adapter: image.lm2:57556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57556)


<a id="method-capi_b63352b3c89bbde6"></a>
## `sg_make_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_pipeline_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_pipeline`.

```c
SOKOL_GFX_API_DECL sg_pipeline sg_make_pipeline ( const sg_pipeline_desc * desc )
```

**Native result:** `sg_pipeline`.

**Call shape [`sg_make_pipeline`](../image.lm2#L57590):**

```lm2
image\gpu\sokol\sg_make_pipeline(input_desc)
```

**Implementation in header:** [sokol_gfx.h:29395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29395) · [LMX adapter: image.lm2:57585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57585)

Source: [sokol_gfx.h:6301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6301) · [LMX adapter: image.lm2:57585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57585)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6301 (sokol: sg_make_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6301) · [LMX adapter: image.lm2:57585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57585)


<a id="method-capi_cbc97fa46b0773bf"></a>
## `sg_make_sampler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_sampler_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_sampler`.

```c
SOKOL_GFX_API_DECL sg_sampler sg_make_sampler ( const sg_sampler_desc * desc )
```

**Native result:** `sg_sampler`.

**Call shape [`sg_make_sampler`](../image.lm2#L57619):**

```lm2
image\gpu\sokol\sg_make_sampler(input_desc)
```

**Implementation in header:** [sokol_gfx.h:29365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29365) · [LMX adapter: image.lm2:57614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57614)

Source: [sokol_gfx.h:6299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6299) · [LMX adapter: image.lm2:57614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57614)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6299 (sokol: sg_make_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6299) · [LMX adapter: image.lm2:57614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57614)


<a id="method-capi_85ba67e1db2b469a"></a>
## `sg_make_shader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_shader_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_shader`.

```c
SOKOL_GFX_API_DECL sg_shader sg_make_shader ( const sg_shader_desc * desc )
```

**Native result:** `sg_shader`.

**Call shape [`sg_make_shader`](../image.lm2#L57638):**

```lm2
image\gpu\sokol\sg_make_shader(input_desc)
```

<a id="worked-capi_85ba67e1db2b469a"></a>
**LMX example · `sg_make_shader`**

Collect the inputs of `sg_make_shader` in one method description.

```lm2
ReadSgMakeShader:
    const: @image\gpu\sokol\sg_shader_desc: desc
    return: image\gpu\sokol\sg_shader
    run:
        return: image\gpu\sokol\sg_make_shader(desc)
```

Calling `run` yields a `sg_shader` value that another method of the same input type can receive.

**Implementation in header:** [sokol_gfx.h:29380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29380) · [LMX adapter: image.lm2:57633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57633)

Source: [sokol_gfx.h:6300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6300) · [LMX adapter: image.lm2:57633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57633)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6300 (sokol: sg_make_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6300) · [LMX adapter: image.lm2:57633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57633)


<a id="method-capi_c9ca93e6bdaa04fd"></a>
## `sg_make_view`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_view_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_view`.

```c
SOKOL_GFX_API_DECL sg_view sg_make_view ( const sg_view_desc * desc )
```

**Native result:** `sg_view`.

**Call shape [`sg_make_view`](../image.lm2#L57667):**

```lm2
image\gpu\sokol\sg_make_view(input_desc)
```

**Implementation in header:** [sokol_gfx.h:29410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29410) · [LMX adapter: image.lm2:57662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57662)

Source: [sokol_gfx.h:6302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6302) · [LMX adapter: image.lm2:57662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57662)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6302 (sokol: sg_make_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6302) · [LMX adapter: image.lm2:57662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57662)


<a id="method-capi_d13017f1192edad6"></a>
## `sg_mtl_command_queue`

Metal: return __bridge-casted MTLCommandQueue

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_command_queue ( void )
```

**Native result:** `const void *`.

**Call shape [`sg_mtl_command_queue`](../image.lm2#L56600):**

```lm2
image\gpu\sokol\sg_mtl_command_queue()
```

**Implementation in header:** [sokol_gfx.h:30696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30696) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_gfx.h:6569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6569) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6570) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6570 (sokol: sg_mtl_command_queue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6570) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_53d1e166447e156b"></a>
## `sg_mtl_compute_command_encoder`

Metal: return __bridge-casted MTLComputeCommandEncoder when inside compute pass (otherwise zero)

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_compute_command_encoder ( void )
```

**Native result:** `const void *`.

**Call shape [`sg_mtl_compute_command_encoder`](../image.lm2#L56606):**

```lm2
image\gpu\sokol\sg_mtl_compute_command_encoder()
```

**Implementation in header:** [sokol_gfx.h:30684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30684) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_gfx.h:6567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6567) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6568) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6568 (sokol: sg_mtl_compute_command_encoder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6568) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_e6ce67faa7eef5dc"></a>
## `sg_mtl_device`

Metal: return __bridge-casted MTLDevice

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_device ( void )
```

**Native result:** `const void *`.

**Call shape [`sg_mtl_device`](../image.lm2#L56612):**

```lm2
image\gpu\sokol\sg_mtl_device()
```

**Implementation in header:** [sokol_gfx.h:30660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30660) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_gfx.h:6563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6563) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6564) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6564 (sokol: sg_mtl_device)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6564) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_922b23adc829ee28"></a>
## `sg_mtl_query_buffer_info`

Metal: get internal __bridge-casted buffer resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_mtl_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_buffer_info sg_mtl_query_buffer_info ( sg_buffer buf )
```

**Native result:** `sg_mtl_buffer_info`.

**Call shape [`sg_mtl_query_buffer_info`](../image.lm2#L58443):**

```lm2
image\gpu\sokol\sg_mtl_query_buffer_info(input_buf)
```

**Implementation in header:** [sokol_gfx.h:30708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30708) · [LMX adapter: image.lm2:58437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58437)

Source: [sokol_gfx.h:6571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6571) · [LMX adapter: image.lm2:58437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58437) · [sokol_gfx.h:6572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6572) · [LMX adapter: image.lm2:58437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58437)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6572 (sokol: sg_mtl_query_buffer_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6572) · [LMX adapter: image.lm2:58437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58437)


<a id="method-capi_62c87473198c2377"></a>
## `sg_mtl_query_image_info`

Metal: get internal __bridge-casted image resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_mtl_image_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_image_info sg_mtl_query_image_info ( sg_image img )
```

**Native result:** `sg_mtl_image_info`.

**Call shape [`sg_mtl_query_image_info`](../image.lm2#L58888):**

```lm2
image\gpu\sokol\sg_mtl_query_image_info(input_img)
```

**Implementation in header:** [sokol_gfx.h:30727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30727) · [LMX adapter: image.lm2:58882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58882)

Source: [sokol_gfx.h:6573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6573) · [LMX adapter: image.lm2:58882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58882) · [sokol_gfx.h:6574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6574) · [LMX adapter: image.lm2:58882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58882)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6574 (sokol: sg_mtl_query_image_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6574) · [LMX adapter: image.lm2:58882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58882)


<a id="method-capi_e28a815c982cbce9"></a>
## `sg_mtl_query_pipeline_info`

Metal: get internal __bridge-casted pipeline resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

**LMX result type:** `sg_mtl_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_pipeline_info sg_mtl_query_pipeline_info ( sg_pipeline pip )
```

**Native result:** `sg_mtl_pipeline_info`.

**Call shape [`sg_mtl_query_pipeline_info`](../image.lm2#L59121):**

```lm2
image\gpu\sokol\sg_mtl_query_pipeline_info(input_pip)
```

**Implementation in header:** [sokol_gfx.h:30791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30791) · [LMX adapter: image.lm2:59115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59115)

Source: [sokol_gfx.h:6579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6579) · [LMX adapter: image.lm2:59115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59115) · [sokol_gfx.h:6580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6580) · [LMX adapter: image.lm2:59115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59115)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6580 (sokol: sg_mtl_query_pipeline_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6580) · [LMX adapter: image.lm2:59115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59115)


<a id="method-capi_162617a4eb23ea01"></a>
## `sg_mtl_query_sampler_info`

Metal: get internal __bridge-casted sampler resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

**LMX result type:** `sg_mtl_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_sampler_info sg_mtl_query_sampler_info ( sg_sampler smp )
```

**Native result:** `sg_mtl_sampler_info`.

**Call shape [`sg_mtl_query_sampler_info`](../image.lm2#L59311):**

```lm2
image\gpu\sokol\sg_mtl_query_sampler_info(input_smp)
```

**Implementation in header:** [sokol_gfx.h:30746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30746) · [LMX adapter: image.lm2:59305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59305)

Source: [sokol_gfx.h:6575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6575) · [LMX adapter: image.lm2:59305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59305) · [sokol_gfx.h:6576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6576) · [LMX adapter: image.lm2:59305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59305)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6576 (sokol: sg_mtl_query_sampler_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6576) · [LMX adapter: image.lm2:59305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59305)


<a id="method-capi_e6cf78e8b5912925"></a>
## `sg_mtl_query_shader_info`

Metal: get internal __bridge-casted shader resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

**LMX result type:** `sg_mtl_shader_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_shader_info sg_mtl_query_shader_info ( sg_shader shd )
```

**Native result:** `sg_mtl_shader_info`.

**Call shape [`sg_mtl_query_shader_info`](../image.lm2#L59438):**

```lm2
image\gpu\sokol\sg_mtl_query_shader_info(input_shd)
```

**Implementation in header:** [sokol_gfx.h:30762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30762) · [LMX adapter: image.lm2:59432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59432)

Source: [sokol_gfx.h:6577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6577) · [LMX adapter: image.lm2:59432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59432) · [sokol_gfx.h:6578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6578) · [LMX adapter: image.lm2:59432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59432)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6578 (sokol: sg_mtl_query_shader_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6578) · [LMX adapter: image.lm2:59432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59432)


<a id="method-capi_25f96e04dc0d3def"></a>
## `sg_mtl_render_command_encoder`

Metal: return __bridge-casted MTLRenderCommandEncoder when inside render pass (otherwise zero)

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_render_command_encoder ( void )
```

**Native result:** `const void *`.

**Call shape [`sg_mtl_render_command_encoder`](../image.lm2#L56618):**

```lm2
image\gpu\sokol\sg_mtl_render_command_encoder()
```

**Implementation in header:** [sokol_gfx.h:30672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30672) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_gfx.h:6565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6565) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6566) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6566 (sokol: sg_mtl_render_command_encoder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6566) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_37265cdaeacc12d3"></a>
## `sg_pop_debug_group`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_pop_debug_group ( void )
```

**Native result:** `void`.

**Call shape [`sg_pop_debug_group`](../image.lm2#L57218):**

```lm2
image\gpu\sokol\sg_pop_debug_group()
```

**Implementation in header:** [sokol_gfx.h:30113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30113) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gfx.h:6292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6292) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6292 (sokol: sg_pop_debug_group)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6292) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_553395a61496c229"></a>
## `sg_push_debug_group`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | Label of the graphics debug group. † |

```c
SOKOL_GFX_API_DECL void sg_push_debug_group ( const char * name )
```

**Native result:** `void`.

**Call shape [`sg_push_debug_group`](../image.lm2#L55037):**

```lm2
image\gpu\sokol\sg_push_debug_group(input_name)
```

**Implementation in header:** [sokol_gfx.h:30106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30106) · [LMX adapter: image.lm2:55033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55033)

Source: [sokol_gfx.h:6291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6291) · [LMX adapter: image.lm2:55033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55033) · [sokol_gfx.h:6291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6291) · [LMX adapter: image.lm2:55033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55033)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6291 (sokol: sg_push_debug_group)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6291) · [LMX adapter: image.lm2:55033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55033)


<a id="method-capi_96ebffc685c00a9b"></a>
## `sg_query_backend`

### Arguments

No arguments.

**LMX result type:** `sg_backend`.

```c
SOKOL_GFX_API_DECL sg_backend sg_query_backend ( void )
```

**Native result:** `sg_backend`.

**Call shape [`sg_query_backend`](../image.lm2#L56959):**

```lm2
image\gpu\sokol\sg_query_backend()
```

**Implementation in header:** [sokol_gfx.h:28827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28827) · [LMX adapter: image.lm2:56947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56947)

Source: [sokol_gfx.h:6340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6340) · [LMX adapter: image.lm2:56947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56947)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6340 (sokol: sg_query_backend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6340) · [LMX adapter: image.lm2:56947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56947)


<a id="method-capi_6e6b2b4dbcd182d7"></a>
## `sg_query_buffer_defaults`

get resource creation desc struct with their default values replaced

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_buffer_desc`.

```c
SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_defaults ( const sg_buffer_desc * desc )
```

**Native result:** `sg_buffer_desc`.

**Call shape [`sg_query_buffer_defaults`](../image.lm2#L57510):**

```lm2
image\gpu\sokol\sg_query_buffer_defaults(input_desc)
```

**Implementation in header:** [sokol_gfx.h:30518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30518) · [LMX adapter: image.lm2:57504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57504)

Source: [sokol_gfx.h:6368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6368) · [LMX adapter: image.lm2:57504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57504) · [sokol_gfx.h:6369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6369) · [LMX adapter: image.lm2:57504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57504)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6369 (sokol: sg_query_buffer_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6369) · [LMX adapter: image.lm2:57504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57504)


<a id="method-capi_fa304bbf38b053dd"></a>
## `sg_query_buffer_desc`

get desc structs matching a specific resource (NOTE that not all creation attributes may be provided)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_buffer_desc`.

```c
SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_desc ( sg_buffer buf )
```

**Native result:** `sg_buffer_desc`.

**Call shape [`sg_query_buffer_desc`](../image.lm2#L58394):**

```lm2
image\gpu\sokol\sg_query_buffer_desc(input_buf)
```

**Implementation in header:** [sokol_gfx.h:30229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30229) · [LMX adapter: image.lm2:58388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58388)

Source: [sokol_gfx.h:6361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6361) · [LMX adapter: image.lm2:58388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58388) · [sokol_gfx.h:6362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6362) · [LMX adapter: image.lm2:58388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58388)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6362 (sokol: sg_query_buffer_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6362) · [LMX adapter: image.lm2:58388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58388)


<a id="method-capi_61da51dc43fb38d9"></a>
## `sg_query_buffer_info`

get runtime information about a resource

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_buffer_info sg_query_buffer_info ( sg_buffer buf )
```

**Native result:** `sg_buffer_info`.

**Call shape [`sg_query_buffer_info`](../image.lm2#L58404):**

```lm2
image\gpu\sokol\sg_query_buffer_info(input_buf)
```

**Implementation in header:** [sokol_gfx.h:30143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30143) · [LMX adapter: image.lm2:58398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58398)

Source: [sokol_gfx.h:6354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6354) · [LMX adapter: image.lm2:58398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58398) · [sokol_gfx.h:6355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6355) · [LMX adapter: image.lm2:58398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58398)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6355 (sokol: sg_query_buffer_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6355) · [LMX adapter: image.lm2:58398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58398)


<a id="method-capi_5c8f02a8b41b6479"></a>
## `sg_query_buffer_size`

assorted query functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `size_t`.

```c
SOKOL_GFX_API_DECL size_t sg_query_buffer_size ( sg_buffer buf )
```

**Native result:** `size_t`.

**Call shape [`sg_query_buffer_size`](../image.lm2#L58473):**

```lm2
image\gpu\sokol\sg_query_buffer_size(input_buf)
```

<a id="worked-capi_5c8f02a8b41b6479"></a>
**LMX example · `sg_query_buffer_size`**

Compare the result of `sg_query_buffer_size` with a threshold of 16, including the boundary.

```lm2
size_t: measured := image\gpu\sokol\sg_query_buffer_size(buf)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [sokol_gfx.h:30240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30240) · [LMX adapter: image.lm2:58467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58467)

Source: [sokol_gfx.h:6375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6375) · [LMX adapter: image.lm2:58467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58467) · [sokol_gfx.h:6376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6376) · [LMX adapter: image.lm2:58467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58467)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6376 (sokol: sg_query_buffer_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6376) · [LMX adapter: image.lm2:58467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58467)


<a id="method-capi_4a9c4aa72e703ed4"></a>
## `sg_query_buffer_state`

get current state of a resource (INITIAL, ALLOC, VALID, FAILED, INVALID)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_buffer_state ( sg_buffer buf )
```

**Native result:** `sg_resource_state`.

**Call shape [`sg_query_buffer_state`](../image.lm2#L58453):**

```lm2
image\gpu\sokol\sg_query_buffer_state(input_buf)
```

**Implementation in header:** [sokol_gfx.h:29293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29293) · [LMX adapter: image.lm2:58447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58447)

Source: [sokol_gfx.h:6347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6347) · [LMX adapter: image.lm2:58447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58447) · [sokol_gfx.h:6348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6348) · [LMX adapter: image.lm2:58447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58447)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6348 (sokol: sg_query_buffer_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6348) · [LMX adapter: image.lm2:58447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58447)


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

**Call shape [`sg_query_buffer_usage`](../image.lm2#L58413):**

```lm2
image\gpu\sokol\sg_query_buffer_usage(input_buf)
```

**Implementation in header:** [sokol_gfx.h:30249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30249) · [LMX adapter: image.lm2:58408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58408)

Source: [sokol_gfx.h:6377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6377) · [LMX adapter: image.lm2:58408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58408)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6377 (sokol: sg_query_buffer_usage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6377) · [LMX adapter: image.lm2:58408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58408)


<a id="method-capi_9613dda770f3bdd6"></a>
## `sg_query_desc`

getting information

### Arguments

No arguments.

**LMX result type:** `sg_desc`.

```c
SOKOL_GFX_API_DECL sg_desc sg_query_desc ( void )
```

**Native result:** `sg_desc`.

**Call shape [`sg_query_desc`](../image.lm2#L56977):**

```lm2
image\gpu\sokol\sg_query_desc()
```

**Implementation in header:** [sokol_gfx.h:28822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28822) · [LMX adapter: image.lm2:56971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56971)

Source: [sokol_gfx.h:6338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6338) · [LMX adapter: image.lm2:56971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56971) · [sokol_gfx.h:6339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6339) · [LMX adapter: image.lm2:56971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56971)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6339 (sokol: sg_query_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6339) · [LMX adapter: image.lm2:56971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56971)


<a id="method-capi_913e3fbfef94c03a"></a>
## `sg_query_features`

### Arguments

No arguments.

**LMX result type:** `sg_features`.

```c
SOKOL_GFX_API_DECL sg_features sg_query_features ( void )
```

**Native result:** `sg_features`.

**Call shape [`sg_query_features`](../image.lm2#L56993):**

```lm2
image\gpu\sokol\sg_query_features()
```

**Implementation in header:** [sokol_gfx.h:28832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28832) · [LMX adapter: image.lm2:56988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56988)

Source: [sokol_gfx.h:6341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6341) · [LMX adapter: image.lm2:56988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56988)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6341 (sokol: sg_query_features)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6341) · [LMX adapter: image.lm2:56988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56988)


<a id="method-capi_b951bb50119e04fe"></a>
## `sg_query_image_defaults`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_image_desc`.

```c
SOKOL_GFX_API_DECL sg_image_desc sg_query_image_defaults ( const sg_image_desc * desc )
```

**Native result:** `sg_image_desc`.

**Call shape [`sg_query_image_defaults`](../image.lm2#L57570):**

```lm2
image\gpu\sokol\sg_query_image_defaults(input_desc)
```

**Implementation in header:** [sokol_gfx.h:30523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30523) · [LMX adapter: image.lm2:57565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57565)

Source: [sokol_gfx.h:6370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6370) · [LMX adapter: image.lm2:57565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57565)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6370 (sokol: sg_query_image_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6370) · [LMX adapter: image.lm2:57565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57565)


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

**Call shape [`sg_query_image_desc`](../image.lm2#L58851):**

```lm2
image\gpu\sokol\sg_query_image_desc(input_img)
```

**Implementation in header:** [sokol_gfx.h:30259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30259) · [LMX adapter: image.lm2:58846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58846)

Source: [sokol_gfx.h:6363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6363) · [LMX adapter: image.lm2:58846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58846)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6363 (sokol: sg_query_image_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6363) · [LMX adapter: image.lm2:58846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58846)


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

**Call shape [`sg_query_image_height`](../image.lm2#L58802):**

```lm2
image\gpu\sokol\sg_query_image_height(input_img)
```

**Implementation in header:** [sokol_gfx.h:30294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30294) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)

Source: [sokol_gfx.h:6380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6380) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6380 (sokol: sg_query_image_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6380) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)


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

**Call shape [`sg_query_image_info`](../image.lm2#L58860):**

```lm2
image\gpu\sokol\sg_query_image_info(input_img)
```

**Implementation in header:** [sokol_gfx.h:30162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30162) · [LMX adapter: image.lm2:58855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58855)

Source: [sokol_gfx.h:6356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6356) · [LMX adapter: image.lm2:58855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58855)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6356 (sokol: sg_query_image_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6356) · [LMX adapter: image.lm2:58855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58855)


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

**Call shape [`sg_query_image_num_mipmaps`](../image.lm2#L58807):**

```lm2
image\gpu\sokol\sg_query_image_num_mipmaps(input_img)
```

**Implementation in header:** [sokol_gfx.h:30312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30312) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)

Source: [sokol_gfx.h:6382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6382) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6382 (sokol: sg_query_image_num_mipmaps)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6382) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)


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

**Call shape [`sg_query_image_num_slices`](../image.lm2#L58812):**

```lm2
image\gpu\sokol\sg_query_image_num_slices(input_img)
```

**Implementation in header:** [sokol_gfx.h:30303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30303) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)

Source: [sokol_gfx.h:6381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6381) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6381 (sokol: sg_query_image_num_slices)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6381) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)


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

**Call shape [`sg_query_image_pixelformat`](../image.lm2#L58897):**

```lm2
image\gpu\sokol\sg_query_image_pixelformat(input_img)
```

**Implementation in header:** [sokol_gfx.h:30321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30321) · [LMX adapter: image.lm2:58892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58892)

Source: [sokol_gfx.h:6383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6383) · [LMX adapter: image.lm2:58892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58892)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6383 (sokol: sg_query_image_pixelformat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6383) · [LMX adapter: image.lm2:58892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58892)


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

**Call shape [`sg_query_image_sample_count`](../image.lm2#L58817):**

```lm2
image\gpu\sokol\sg_query_image_sample_count(input_img)
```

**Implementation in header:** [sokol_gfx.h:30340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30340) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)

Source: [sokol_gfx.h:6385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6385) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6385 (sokol: sg_query_image_sample_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6385) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)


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

**Call shape [`sg_query_image_state`](../image.lm2#L58906):**

```lm2
image\gpu\sokol\sg_query_image_state(input_img)
```

**Implementation in header:** [sokol_gfx.h:29300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29300) · [LMX adapter: image.lm2:58901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58901)

Source: [sokol_gfx.h:6349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6349) · [LMX adapter: image.lm2:58901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58901)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6349 (sokol: sg_query_image_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6349) · [LMX adapter: image.lm2:58901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58901)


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

**Call shape [`sg_query_image_type`](../image.lm2#L58869):**

```lm2
image\gpu\sokol\sg_query_image_type(input_img)
```

**Implementation in header:** [sokol_gfx.h:30276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30276) · [LMX adapter: image.lm2:58864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58864)

Source: [sokol_gfx.h:6378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6378) · [LMX adapter: image.lm2:58864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58864)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6378 (sokol: sg_query_image_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6378) · [LMX adapter: image.lm2:58864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58864)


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

**Call shape [`sg_query_image_usage`](../image.lm2#L58878):**

```lm2
image\gpu\sokol\sg_query_image_usage(input_img)
```

**Implementation in header:** [sokol_gfx.h:30330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30330) · [LMX adapter: image.lm2:58873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58873)

Source: [sokol_gfx.h:6384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6384) · [LMX adapter: image.lm2:58873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58873)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6384 (sokol: sg_query_image_usage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6384) · [LMX adapter: image.lm2:58873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58873)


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

**Call shape [`sg_query_image_width`](../image.lm2#L58822):**

```lm2
image\gpu\sokol\sg_query_image_width(input_img)
```

**Implementation in header:** [sokol_gfx.h:30285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30285) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)

Source: [sokol_gfx.h:6379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6379) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6379 (sokol: sg_query_image_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6379) · [LMX adapter: image.lm2:58797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58797)


<a id="method-capi_9bc61ae1ed089dff"></a>
## `sg_query_limits`

### Arguments

No arguments.

**LMX result type:** `sg_limits`.

```c
SOKOL_GFX_API_DECL sg_limits sg_query_limits ( void )
```

**Native result:** `sg_limits`.

**Call shape [`sg_query_limits`](../image.lm2#L57009):**

```lm2
image\gpu\sokol\sg_query_limits()
```

**Implementation in header:** [sokol_gfx.h:28837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28837) · [LMX adapter: image.lm2:57004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57004)

Source: [sokol_gfx.h:6342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6342) · [LMX adapter: image.lm2:57004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57004)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6342 (sokol: sg_query_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6342) · [LMX adapter: image.lm2:57004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57004)


<a id="method-capi_061c11473983e06d"></a>
## `sg_query_pass_state`

### Arguments

No arguments.

**LMX result type:** `sg_pass_state`.

```c
SOKOL_GFX_API_DECL sg_pass_state sg_query_pass_state ( void )
```

**Native result:** `sg_pass_state`.

**Call shape [`sg_query_pass_state`](../image.lm2#L57017):**

```lm2
image\gpu\sokol\sg_query_pass_state()
```

**Implementation in header:** [sokol_gfx.h:28879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28879) · [LMX adapter: image.lm2:57012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57012)

Source: [sokol_gfx.h:6346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6346) · [LMX adapter: image.lm2:57012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57012)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6346 (sokol: sg_query_pass_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6346) · [LMX adapter: image.lm2:57012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57012)


<a id="method-capi_f2371f69f8d7835c"></a>
## `sg_query_pipeline_defaults`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_pipeline_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_pipeline_desc`.

```c
SOKOL_GFX_API_DECL sg_pipeline_desc sg_query_pipeline_defaults ( const sg_pipeline_desc * desc )
```

**Native result:** `sg_pipeline_desc`.

**Call shape [`sg_query_pipeline_defaults`](../image.lm2#L57599):**

```lm2
image\gpu\sokol\sg_query_pipeline_defaults(input_desc)
```

**Implementation in header:** [sokol_gfx.h:30538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30538) · [LMX adapter: image.lm2:57594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57594)

Source: [sokol_gfx.h:6373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6373) · [LMX adapter: image.lm2:57594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57594)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6373 (sokol: sg_query_pipeline_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6373) · [LMX adapter: image.lm2:57594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57594)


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

**Call shape [`sg_query_pipeline_desc`](../image.lm2#L59130):**

```lm2
image\gpu\sokol\sg_query_pipeline_desc(input_pip)
```

**Implementation in header:** [sokol_gfx.h:30449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30449) · [LMX adapter: image.lm2:59125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59125)

Source: [sokol_gfx.h:6366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6366) · [LMX adapter: image.lm2:59125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59125)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6366 (sokol: sg_query_pipeline_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6366) · [LMX adapter: image.lm2:59125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59125)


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

**Call shape [`sg_query_pipeline_info`](../image.lm2#L59139):**

```lm2
image\gpu\sokol\sg_query_pipeline_info(input_pip)
```

**Implementation in header:** [sokol_gfx.h:30205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30205) · [LMX adapter: image.lm2:59134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59134)

Source: [sokol_gfx.h:6359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6359) · [LMX adapter: image.lm2:59134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59134)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6359 (sokol: sg_query_pipeline_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6359) · [LMX adapter: image.lm2:59134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59134)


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

**Call shape [`sg_query_pipeline_state`](../image.lm2#L59148):**

```lm2
image\gpu\sokol\sg_query_pipeline_state(input_pip)
```

**Implementation in header:** [sokol_gfx.h:29321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29321) · [LMX adapter: image.lm2:59143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59143)

Source: [sokol_gfx.h:6352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6352) · [LMX adapter: image.lm2:59143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59143)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6352 (sokol: sg_query_pipeline_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6352) · [LMX adapter: image.lm2:59143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59143)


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

**Call shape [`sg_query_pixelformat`](../image.lm2#L59232):**

```lm2
image\gpu\sokol\sg_query_pixelformat(input_fmt)
```

**Implementation in header:** [sokol_gfx.h:28842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28842) · [LMX adapter: image.lm2:59227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59227)

Source: [sokol_gfx.h:6343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6343) · [LMX adapter: image.lm2:59227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59227) · [sokol_gfx.h:6343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6343) · [LMX adapter: image.lm2:59227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59227)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6343 (sokol: sg_query_pixelformat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6343) · [LMX adapter: image.lm2:59227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59227)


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

**Call shape [`sg_query_row_pitch`](../image.lm2#L56331):**

```lm2
image\gpu\sokol\sg_query_row_pitch(input_fmt input_width input_row_align_bytes)
```

**Implementation in header:** [sokol_gfx.h:28863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28863) · [LMX adapter: image.lm2:56323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56323)

Source: [sokol_gfx.h:6344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6344) · [LMX adapter: image.lm2:56323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56323) · [sokol_gfx.h:6344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6344) · [LMX adapter: image.lm2:56323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56323)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6344 (sokol: sg_query_row_pitch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6344) · [LMX adapter: image.lm2:56323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56323)


<a id="method-capi_c997d99414742128"></a>
## `sg_query_sampler_defaults`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_sampler_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_sampler_desc`.

```c
SOKOL_GFX_API_DECL sg_sampler_desc sg_query_sampler_defaults ( const sg_sampler_desc * desc )
```

**Native result:** `sg_sampler_desc`.

**Call shape [`sg_query_sampler_defaults`](../image.lm2#L57628):**

```lm2
image\gpu\sokol\sg_query_sampler_defaults(input_desc)
```

**Implementation in header:** [sokol_gfx.h:30528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30528) · [LMX adapter: image.lm2:57623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57623)

Source: [sokol_gfx.h:6371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6371) · [LMX adapter: image.lm2:57623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57623)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6371 (sokol: sg_query_sampler_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6371) · [LMX adapter: image.lm2:57623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57623)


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

**Call shape [`sg_query_sampler_desc`](../image.lm2#L59329):**

```lm2
image\gpu\sokol\sg_query_sampler_desc(input_smp)
```

**Implementation in header:** [sokol_gfx.h:30381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30381) · [LMX adapter: image.lm2:59324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59324)

Source: [sokol_gfx.h:6364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6364) · [LMX adapter: image.lm2:59324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59324)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6364 (sokol: sg_query_sampler_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6364) · [LMX adapter: image.lm2:59324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59324)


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

**Call shape [`sg_query_sampler_info`](../image.lm2#L59338):**

```lm2
image\gpu\sokol\sg_query_sampler_info(input_smp)
```

**Implementation in header:** [sokol_gfx.h:30181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30181) · [LMX adapter: image.lm2:59333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59333)

Source: [sokol_gfx.h:6357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6357) · [LMX adapter: image.lm2:59333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59333)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6357 (sokol: sg_query_sampler_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6357) · [LMX adapter: image.lm2:59333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59333)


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

**Call shape [`sg_query_sampler_state`](../image.lm2#L59320):**

```lm2
image\gpu\sokol\sg_query_sampler_state(input_smp)
```

**Implementation in header:** [sokol_gfx.h:29307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29307) · [LMX adapter: image.lm2:59315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59315)

Source: [sokol_gfx.h:6350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6350) · [LMX adapter: image.lm2:59315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59315)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6350 (sokol: sg_query_sampler_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6350) · [LMX adapter: image.lm2:59315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59315)


<a id="method-capi_76f367949bbaf742"></a>
## `sg_query_shader_defaults`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_shader_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_shader_desc`.

```c
SOKOL_GFX_API_DECL sg_shader_desc sg_query_shader_defaults ( const sg_shader_desc * desc )
```

**Native result:** `sg_shader_desc`.

**Call shape [`sg_query_shader_defaults`](../image.lm2#L57647):**

```lm2
image\gpu\sokol\sg_query_shader_defaults(input_desc)
```

**Implementation in header:** [sokol_gfx.h:30533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30533) · [LMX adapter: image.lm2:57642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57642)

Source: [sokol_gfx.h:6372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6372) · [LMX adapter: image.lm2:57642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57642)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6372 (sokol: sg_query_shader_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6372) · [LMX adapter: image.lm2:57642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57642)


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

**Call shape [`sg_query_shader_desc`](../image.lm2#L59456):**

```lm2
image\gpu\sokol\sg_query_shader_desc(input_shd)
```

**Implementation in header:** [sokol_gfx.h:30401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30401) · [LMX adapter: image.lm2:59451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59451)

Source: [sokol_gfx.h:6365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6365) · [LMX adapter: image.lm2:59451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59451)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6365 (sokol: sg_query_shader_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6365) · [LMX adapter: image.lm2:59451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59451)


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

**Call shape [`sg_query_shader_info`](../image.lm2#L59465):**

```lm2
image\gpu\sokol\sg_query_shader_info(input_shd)
```

**Implementation in header:** [sokol_gfx.h:30193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30193) · [LMX adapter: image.lm2:59460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59460)

Source: [sokol_gfx.h:6358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6358) · [LMX adapter: image.lm2:59460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59460)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6358 (sokol: sg_query_shader_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6358) · [LMX adapter: image.lm2:59460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59460)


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

**Call shape [`sg_query_shader_state`](../image.lm2#L59447):**

```lm2
image\gpu\sokol\sg_query_shader_state(input_shd)
```

**Implementation in header:** [sokol_gfx.h:29314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29314) · [LMX adapter: image.lm2:59442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59442)

Source: [sokol_gfx.h:6351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6351) · [LMX adapter: image.lm2:59442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59442)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6351 (sokol: sg_query_shader_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6351) · [LMX adapter: image.lm2:59442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59442)


<a id="method-capi_eb5a4dfea3f81055"></a>
## `sg_query_stats`

### Arguments

No arguments.

**LMX result type:** `sg_stats`.

```c
SOKOL_GFX_API_DECL sg_stats sg_query_stats ( void )
```

**Native result:** `sg_stats`.

**Call shape [`sg_query_stats`](../image.lm2#L57049):**

```lm2
image\gpu\sokol\sg_query_stats()
```

**Implementation in header:** [sokol_gfx.h:28890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28890) · [LMX adapter: image.lm2:57044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57044)

Source: [sokol_gfx.h:6426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6426) · [LMX adapter: image.lm2:57044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57044)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6426 (sokol: sg_query_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6426) · [LMX adapter: image.lm2:57044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57044)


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

**Call shape [`sg_query_surface_pitch`](../image.lm2#L56345):**

```lm2
image\gpu\sokol\sg_query_surface_pitch(input_fmt input_width input_height input_row_align_bytes)
```

**Implementation in header:** [sokol_gfx.h:28871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28871) · [LMX adapter: image.lm2:56336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56336)

Source: [sokol_gfx.h:6345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6345) · [LMX adapter: image.lm2:56336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56336) · [sokol_gfx.h:6345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6345) · [LMX adapter: image.lm2:56336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56336)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6345 (sokol: sg_query_surface_pitch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6345) · [LMX adapter: image.lm2:56336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56336)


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

**Call shape [`sg_query_view_buffer`](../image.lm2#L59604):**

```lm2
image\gpu\sokol\sg_query_view_buffer(input_view)
```

**Implementation in header:** [sokol_gfx.h:30371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30371) · [LMX adapter: image.lm2:59599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59599)

Source: [sokol_gfx.h:6388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6388) · [LMX adapter: image.lm2:59599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59599)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6388 (sokol: sg_query_view_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6388) · [LMX adapter: image.lm2:59599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59599)


<a id="method-capi_8104266ae14e5ce7"></a>
## `sg_query_view_defaults`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_view_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sg_view_desc`.

```c
SOKOL_GFX_API_DECL sg_view_desc sg_query_view_defaults ( const sg_view_desc * desc )
```

**Native result:** `sg_view_desc`.

**Call shape [`sg_query_view_defaults`](../image.lm2#L57676):**

```lm2
image\gpu\sokol\sg_query_view_defaults(input_desc)
```

**Implementation in header:** [sokol_gfx.h:30543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30543) · [LMX adapter: image.lm2:57671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57671)

Source: [sokol_gfx.h:6374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6374) · [LMX adapter: image.lm2:57671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57671)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6374 (sokol: sg_query_view_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6374) · [LMX adapter: image.lm2:57671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57671)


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

**Call shape [`sg_query_view_desc`](../image.lm2#L59651):**

```lm2
image\gpu\sokol\sg_query_view_desc(input_view)
```

**Implementation in header:** [sokol_gfx.h:30474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30474) · [LMX adapter: image.lm2:59646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59646)

Source: [sokol_gfx.h:6367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6367) · [LMX adapter: image.lm2:59646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59646)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6367 (sokol: sg_query_view_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6367) · [LMX adapter: image.lm2:59646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59646)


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

**Call shape [`sg_query_view_image`](../image.lm2#L59633):**

```lm2
image\gpu\sokol\sg_query_view_image(input_view)
```

**Implementation in header:** [sokol_gfx.h:30360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30360) · [LMX adapter: image.lm2:59628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59628)

Source: [sokol_gfx.h:6387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6387) · [LMX adapter: image.lm2:59628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59628)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6387 (sokol: sg_query_view_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6387) · [LMX adapter: image.lm2:59628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59628)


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

**Call shape [`sg_query_view_info`](../image.lm2#L59660):**

```lm2
image\gpu\sokol\sg_query_view_info(input_view)
```

**Implementation in header:** [sokol_gfx.h:30217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30217) · [LMX adapter: image.lm2:59655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59655)

Source: [sokol_gfx.h:6360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6360) · [LMX adapter: image.lm2:59655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59655)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6360 (sokol: sg_query_view_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6360) · [LMX adapter: image.lm2:59655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59655)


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

**Call shape [`sg_query_view_state`](../image.lm2#L59642):**

```lm2
image\gpu\sokol\sg_query_view_state(input_view)
```

**Implementation in header:** [sokol_gfx.h:29328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29328) · [LMX adapter: image.lm2:59637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59637)

Source: [sokol_gfx.h:6353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6353) · [LMX adapter: image.lm2:59637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59637)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6353 (sokol: sg_query_view_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6353) · [LMX adapter: image.lm2:59637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59637)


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

**Call shape [`sg_query_view_type`](../image.lm2#L59669):**

```lm2
image\gpu\sokol\sg_query_view_type(input_view)
```

**Implementation in header:** [sokol_gfx.h:30349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30349) · [LMX adapter: image.lm2:59664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59664)

Source: [sokol_gfx.h:6386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6386) · [LMX adapter: image.lm2:59664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59664)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6386 (sokol: sg_query_view_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6386) · [LMX adapter: image.lm2:59664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59664)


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

**Call shape [`sg_remove_commit_listener`](../image.lm2#L58576):**

```lm2
image\gpu\sokol\sg_remove_commit_listener(input_listener)
```

<a id="worked-capi_31aaf36b0a60203d"></a>
**LMX example · `sg_remove_commit_listener`**

Record the answer from `sg_remove_commit_listener` and count true results.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sg_remove_commit_listener(listener)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [sokol_gfx.h:30124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30124) · [LMX adapter: image.lm2:58566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566)

Source: [sokol_gfx.h:6294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6294) · [LMX adapter: image.lm2:58566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566) · [sokol_gfx.h:6294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6294) · [LMX adapter: image.lm2:58566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6294 (sokol: sg_remove_commit_listener)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6294) · [LMX adapter: image.lm2:58566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58566)


<a id="method-capi_b34ef914245948fc"></a>
## `sg_reset_state_cache`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_reset_state_cache ( void )
```

**Native result:** `void`.

**Call shape [`sg_reset_state_cache`](../image.lm2#L57223):**

```lm2
image\gpu\sokol\sg_reset_state_cache()
```

**Implementation in header:** [sokol_gfx.h:29868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29868) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gfx.h:6289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6289) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6289 (sokol: sg_reset_state_cache)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6289) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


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

**Call shape [`sg_seal_buffer`](../image.lm2#L58496):**

```lm2
image\gpu\sokol\sg_seal_buffer(input_buf)
```

**Implementation in header:** [sokol_gfx.h:29972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29972) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)

Source: [sokol_gfx.h:6332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6332) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6332 (sokol: sg_seal_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6332) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)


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

**Call shape [`sg_seal_image`](../image.lm2#L58939):**

```lm2
image\gpu\sokol\sg_seal_image(input_img)
```

<a id="worked-capi_1f2fd7aa907fe1c5"></a>
**LMX example · `sg_seal_image`**

Count calls to `sg_seal_image` while processing the next item.

```lm2
if: hasItem
    image\gpu\sokol\sg_seal_image(img)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [sokol_gfx.h:29987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29987) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)

Source: [sokol_gfx.h:6333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6333) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6333 (sokol: sg_seal_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6333) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)


<a id="method-capi_5ba4459c1b7e019e"></a>
## `sg_setup`

setup and misc functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_desc` | Graphics subsystem configuration, including resource limits, allocator, logger and backend environment. † |

```c
SOKOL_GFX_API_DECL void sg_setup ( const sg_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_setup`](../image.lm2#L57551):**

```lm2
image\gpu\sokol\sg_setup(input_desc)
```

**Implementation in header:** [sokol_gfx.h:28793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28793) · [LMX adapter: image.lm2:57545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57545)

Source: [sokol_gfx.h:6285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6285) · [LMX adapter: image.lm2:57545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57545) · [sokol_gfx.h:6286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6286) · [LMX adapter: image.lm2:57545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57545) · [sokol_gfx.h:6286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6286) · [LMX adapter: image.lm2:57545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57545)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6286 (sokol: sg_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6286) · [LMX adapter: image.lm2:57545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57545)


<a id="method-capi_09a464e7d00e3bb1"></a>
## `sg_shutdown`

### Arguments

No arguments.

```c
SOKOL_GFX_API_DECL void sg_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`sg_shutdown`](../image.lm2#L57228):**

```lm2
image\gpu\sokol\sg_shutdown()
```

**Implementation in header:** [sokol_gfx.h:28809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28809) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gfx.h:6287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6287) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6287 (sokol: sg_shutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6287) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_51fd64087da44d49"></a>
## `sg_stats_enabled`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_stats_enabled ( void )
```

**Native result:** `bool`.

**Call shape [`sg_stats_enabled`](../image.lm2#L56819):**

```lm2
image\gpu\sokol\sg_stats_enabled()
```

<a id="worked-capi_51fd64087da44d49"></a>
**LMX example · `sg_stats_enabled`**

Record the answer from `sg_stats_enabled` and count true results.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sg_stats_enabled()
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [sokol_gfx.h:30139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30139) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

Source: [sokol_gfx.h:6425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6425) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6425 (sokol: sg_stats_enabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6425) · [LMX adapter: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56755)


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

**Call shape [`sg_uninit_buffer`](../image.lm2#L58501):**

```lm2
image\gpu\sokol\sg_uninit_buffer(input_buf)
```

**Implementation in header:** [sokol_gfx.h:29131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29131) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)

Source: [sokol_gfx.h:6409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6409) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6409 (sokol: sg_uninit_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6409) · [LMX adapter: image.lm2:58477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58477)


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

**Call shape [`sg_uninit_image`](../image.lm2#L58944):**

```lm2
image\gpu\sokol\sg_uninit_image(input_img)
```

**Implementation in header:** [sokol_gfx.h:29145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29145) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)

Source: [sokol_gfx.h:6410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6410) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6410 (sokol: sg_uninit_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6410) · [LMX adapter: image.lm2:58920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58920)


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

**Call shape [`sg_uninit_pipeline`](../image.lm2#L59186):**

```lm2
image\gpu\sokol\sg_uninit_pipeline(input_pip)
```

**Implementation in header:** [sokol_gfx.h:29187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29187) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

Source: [sokol_gfx.h:6413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6413) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6413 (sokol: sg_uninit_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6413) · [LMX adapter: image.lm2:59162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59162)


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

**Call shape [`sg_uninit_sampler`](../image.lm2#L59371):**

```lm2
image\gpu\sokol\sg_uninit_sampler(input_smp)
```

**Implementation in header:** [sokol_gfx.h:29159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29159) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)

Source: [sokol_gfx.h:6411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6411) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6411 (sokol: sg_uninit_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6411) · [LMX adapter: image.lm2:59352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59352)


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

**Call shape [`sg_uninit_shader`](../image.lm2#L59498):**

```lm2
image\gpu\sokol\sg_uninit_shader(input_shd)
```

**Implementation in header:** [sokol_gfx.h:29173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29173) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

Source: [sokol_gfx.h:6412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6412) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6412 (sokol: sg_uninit_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6412) · [LMX adapter: image.lm2:59479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)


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

**Call shape [`sg_uninit_view`](../image.lm2#L59702):**

```lm2
image\gpu\sokol\sg_uninit_view(input_view)
```

**Implementation in header:** [sokol_gfx.h:29201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29201) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)

Source: [sokol_gfx.h:6414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6414) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6414 (sokol: sg_uninit_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6414) · [LMX adapter: image.lm2:59683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59683)


<a id="method-capi_522afd885b313bbe"></a>
## `sg_wgpu_command_encoder`

WebGPU: return this frame's WGPUCommandEncoder

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_command_encoder ( void )
```

**Native result:** `const void *`.

**Call shape [`sg_wgpu_command_encoder`](../image.lm2#L56624):**

```lm2
image\gpu\sokol\sg_wgpu_command_encoder()
```

**Implementation in header:** [sokol_gfx.h:30826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30826) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_gfx.h:6586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6586) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6587) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6587 (sokol: sg_wgpu_command_encoder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6587) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_b441dc324649bf94"></a>
## `sg_wgpu_compute_pass_encoder`

WebGPU: return WGPUComputePassEncoder of current pass (returns 0 when outside pass or in a render pass)

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_compute_pass_encoder ( void )
```

**Native result:** `const void *`.

**Call shape [`sg_wgpu_compute_pass_encoder`](../image.lm2#L56630):**

```lm2
image\gpu\sokol\sg_wgpu_compute_pass_encoder()
```

**Implementation in header:** [sokol_gfx.h:30842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30842) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_gfx.h:6590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6590) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6591) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6591 (sokol: sg_wgpu_compute_pass_encoder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6591) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_02db78be69e2179a"></a>
## `sg_wgpu_device`

WebGPU: return WGPUDevice object

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_device ( void )
```

**Native result:** `const void *`.

**Call shape [`sg_wgpu_device`](../image.lm2#L56636):**

```lm2
image\gpu\sokol\sg_wgpu_device()
```

**Implementation in header:** [sokol_gfx.h:30810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30810) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_gfx.h:6582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6582) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6583) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6583 (sokol: sg_wgpu_device)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6583) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_18305fb882b7ad49"></a>
## `sg_wgpu_query_buffer_info`

WebGPU: get internal buffer resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `sg_buffer` | Graphics buffer resource handle. † |

**LMX result type:** `sg_wgpu_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_buffer_info sg_wgpu_query_buffer_info ( sg_buffer buf )
```

**Native result:** `sg_wgpu_buffer_info`.

**Call shape [`sg_wgpu_query_buffer_info`](../image.lm2#L58463):**

```lm2
image\gpu\sokol\sg_wgpu_query_buffer_info(input_buf)
```

**Implementation in header:** [sokol_gfx.h:30850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30850) · [LMX adapter: image.lm2:58457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58457)

Source: [sokol_gfx.h:6592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6592) · [LMX adapter: image.lm2:58457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58457) · [sokol_gfx.h:6593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6593) · [LMX adapter: image.lm2:58457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58457)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6593 (sokol: sg_wgpu_query_buffer_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6593) · [LMX adapter: image.lm2:58457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58457)


<a id="method-capi_4b55d9ca865250f0"></a>
## `sg_wgpu_query_image_info`

WebGPU: get internal image resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `sg_image` | Graphics image resource handle. † |

**LMX result type:** `sg_wgpu_image_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_image_info sg_wgpu_query_image_info ( sg_image img )
```

**Native result:** `sg_wgpu_image_info`.

**Call shape [`sg_wgpu_query_image_info`](../image.lm2#L58916):**

```lm2
image\gpu\sokol\sg_wgpu_query_image_info(input_img)
```

**Implementation in header:** [sokol_gfx.h:30864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30864) · [LMX adapter: image.lm2:58910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58910)

Source: [sokol_gfx.h:6594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6594) · [LMX adapter: image.lm2:58910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58910) · [sokol_gfx.h:6595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6595) · [LMX adapter: image.lm2:58910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58910)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6595 (sokol: sg_wgpu_query_image_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6595) · [LMX adapter: image.lm2:58910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58910)


<a id="method-capi_c0878d80c07b28f0"></a>
## `sg_wgpu_query_pipeline_info`

WebGPU: get internal pipeline resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pip` | `sg_pipeline` | Graphics pipeline-state resource handle. † |

**LMX result type:** `sg_wgpu_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_pipeline_info sg_wgpu_query_pipeline_info ( sg_pipeline pip )
```

**Native result:** `sg_wgpu_pipeline_info`.

**Call shape [`sg_wgpu_query_pipeline_info`](../image.lm2#L59158):**

```lm2
image\gpu\sokol\sg_wgpu_query_pipeline_info(input_pip)
```

**Implementation in header:** [sokol_gfx.h:30908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30908) · [LMX adapter: image.lm2:59152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59152)

Source: [sokol_gfx.h:6600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6600) · [LMX adapter: image.lm2:59152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59152) · [sokol_gfx.h:6601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6601) · [LMX adapter: image.lm2:59152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59152)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6601 (sokol: sg_wgpu_query_pipeline_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6601) · [LMX adapter: image.lm2:59152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59152)


<a id="method-capi_3943318bf9880b17"></a>
## `sg_wgpu_query_sampler_info`

WebGPU: get internal sampler resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `smp` | `sg_sampler` | Texture-sampling state resource handle. † |

**LMX result type:** `sg_wgpu_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_sampler_info sg_wgpu_query_sampler_info ( sg_sampler smp )
```

**Native result:** `sg_wgpu_sampler_info`.

**Call shape [`sg_wgpu_query_sampler_info`](../image.lm2#L59348):**

```lm2
image\gpu\sokol\sg_wgpu_query_sampler_info(input_smp)
```

**Implementation in header:** [sokol_gfx.h:30878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30878) · [LMX adapter: image.lm2:59342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59342)

Source: [sokol_gfx.h:6596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6596) · [LMX adapter: image.lm2:59342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59342) · [sokol_gfx.h:6597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6597) · [LMX adapter: image.lm2:59342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59342)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6597 (sokol: sg_wgpu_query_sampler_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6597) · [LMX adapter: image.lm2:59342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59342)


<a id="method-capi_40f5fd03c87f1157"></a>
## `sg_wgpu_query_shader_info`

WebGPU: get internal shader resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shd` | `sg_shader` | Shader resource handle. † |

**LMX result type:** `sg_wgpu_shader_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_shader_info sg_wgpu_query_shader_info ( sg_shader shd )
```

**Native result:** `sg_wgpu_shader_info`.

**Call shape [`sg_wgpu_query_shader_info`](../image.lm2#L59475):**

```lm2
image\gpu\sokol\sg_wgpu_query_shader_info(input_shd)
```

**Implementation in header:** [sokol_gfx.h:30892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30892) · [LMX adapter: image.lm2:59469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59469)

Source: [sokol_gfx.h:6598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6598) · [LMX adapter: image.lm2:59469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59469) · [sokol_gfx.h:6599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6599) · [LMX adapter: image.lm2:59469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59469)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6599 (sokol: sg_wgpu_query_shader_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6599) · [LMX adapter: image.lm2:59469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59469)


<a id="method-capi_f0a3959dd25d13c2"></a>
## `sg_wgpu_query_view_info`

WebGPU: get internal view resource objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `sg_view` | View selecting the graphics resource used by the operation. † |

**LMX result type:** `sg_wgpu_view_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_view_info sg_wgpu_query_view_info ( sg_view view )
```

**Native result:** `sg_wgpu_view_info`.

**Call shape [`sg_wgpu_query_view_info`](../image.lm2#L59679):**

```lm2
image\gpu\sokol\sg_wgpu_query_view_info(input_view)
```

**Implementation in header:** [sokol_gfx.h:30923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30923) · [LMX adapter: image.lm2:59673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59673)

Source: [sokol_gfx.h:6602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6602) · [LMX adapter: image.lm2:59673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59673) · [sokol_gfx.h:6603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6603) · [LMX adapter: image.lm2:59673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59673)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6603 (sokol: sg_wgpu_query_view_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6603) · [LMX adapter: image.lm2:59673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59673)


<a id="method-capi_c0bac260a452ffbb"></a>
## `sg_wgpu_queue`

WebGPU: return WGPUQueue object

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_queue ( void )
```

**Native result:** `const void *`.

**Call shape [`sg_wgpu_queue`](../image.lm2#L56642):**

```lm2
image\gpu\sokol\sg_wgpu_queue()
```

<a id="worked-capi_c0bac260a452ffbb"></a>
**LMX example · `sg_wgpu_queue`**

Save the address returned by `sg_wgpu_queue` and check it before accessing the data.

```lm2
const: @: address := image\gpu\sokol\sg_wgpu_queue()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [sokol_gfx.h:30818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30818) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_gfx.h:6584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6584) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6585) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6585 (sokol: sg_wgpu_queue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6585) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_a400a586145299da"></a>
## `sg_wgpu_render_pass_encoder`

WebGPU: return WGPURenderPassEncoder of current pass (returns 0 when outside pass or in a compute pass)

### Arguments

No arguments.

**LMX result type:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_render_pass_encoder ( void )
```

**Native result:** `const void *`.

**Call shape [`sg_wgpu_render_pass_encoder`](../image.lm2#L56648):**

```lm2
image\gpu\sokol\sg_wgpu_render_pass_encoder()
```

**Implementation in header:** [sokol_gfx.h:30834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30834) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

Source: [sokol_gfx.h:6588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6588) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6589) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6589 (sokol: sg_wgpu_render_pass_encoder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6589) · [LMX adapter: image.lm2:56522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)


<a id="method-capi_e4308525245de0b6"></a>
## `sg_write_buffer_transient`

resource update functions (wip new resource update api)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_write_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_write_buffer_transient ( const sg_write_buffer_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_write_buffer_transient`](../image.lm2#L57687):**

```lm2
image\gpu\sokol\sg_write_buffer_transient(input_desc)
```

<a id="worked-capi_e4308525245de0b6"></a>
**LMX example · `sg_write_buffer_transient`**

Count calls to `sg_write_buffer_transient` while processing the next item.

```lm2
if: hasItem
    image\gpu\sokol\sg_write_buffer_transient(desc)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [sokol_gfx.h:29874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29874) · [LMX adapter: image.lm2:57681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57681)

Source: [sokol_gfx.h:6327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6327) · [LMX adapter: image.lm2:57681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57681) · [sokol_gfx.h:6328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6328) · [LMX adapter: image.lm2:57681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57681)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6328 (sokol: sg_write_buffer_transient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6328) · [LMX adapter: image.lm2:57681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57681)


<a id="method-capi_912dd8f212ea1ae3"></a>
## `sg_write_buffer_unsealed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_write_buffer_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_write_buffer_unsealed ( const sg_write_buffer_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_write_buffer_unsealed`](../image.lm2#L57693):**

```lm2
image\gpu\sokol\sg_write_buffer_unsealed(input_desc)
```

**Implementation in header:** [sokol_gfx.h:29932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29932) · [LMX adapter: image.lm2:57681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57681)

Source: [sokol_gfx.h:6330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6330) · [LMX adapter: image.lm2:57681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57681)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6330 (sokol: sg_write_buffer_unsealed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6330) · [LMX adapter: image.lm2:57681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57681)


<a id="method-capi_3697aeb466c2e525"></a>
## `sg_write_image_transient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_write_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_write_image_transient ( const sg_write_image_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_write_image_transient`](../image.lm2#L57702):**

```lm2
image\gpu\sokol\sg_write_image_transient(input_desc)
```

**Implementation in header:** [sokol_gfx.h:29903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29903) · [LMX adapter: image.lm2:57698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57698)

Source: [sokol_gfx.h:6329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6329) · [LMX adapter: image.lm2:57698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57698)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6329 (sokol: sg_write_image_transient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6329) · [LMX adapter: image.lm2:57698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57698)


<a id="method-capi_5682a9234617a733"></a>
## `sg_write_image_unsealed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_write_image_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

```c
SOKOL_GFX_API_DECL void sg_write_image_unsealed ( const sg_write_image_desc * desc )
```

**Native result:** `void`.

**Call shape [`sg_write_image_unsealed`](../image.lm2#L57707):**

```lm2
image\gpu\sokol\sg_write_image_unsealed(input_desc)
```

**Implementation in header:** [sokol_gfx.h:29952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29952) · [LMX adapter: image.lm2:57698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57698)

Source: [sokol_gfx.h:6331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6331) · [LMX adapter: image.lm2:57698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57698)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6331 (sokol: sg_write_image_unsealed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6331) · [LMX adapter: image.lm2:57698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57698)


<a id="method-capi_fb695e57fb81b6d4"></a>
## `sgl_begin_line_strip`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_line_strip ( void )
```

**Native result:** `void`.

**Call shape [`sgl_begin_line_strip`](../image.lm2#L57233):**

```lm2
image\gpu\sokol\sgl_begin_line_strip()
```

**Implementation in header:** [sokol_gl.h:4006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4006) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-909) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:909 (sokol: sgl_begin_line_strip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-909) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_98db00389677cf27"></a>
## `sgl_begin_lines`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_lines ( void )
```

**Native result:** `void`.

**Call shape [`sgl_begin_lines`](../image.lm2#L57238):**

```lm2
image\gpu\sokol\sgl_begin_lines()
```

**Implementation in header:** [sokol_gl.h:3996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3996) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-908) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:908 (sokol: sgl_begin_lines)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-908) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_204c33df1aeea532"></a>
## `sgl_begin_points`

define primitives, each begin/end is one draw command

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_points ( void )
```

**Native result:** `void`.

**Call shape [`sgl_begin_points`](../image.lm2#L57244):**

```lm2
image\gpu\sokol\sgl_begin_points()
```

**Implementation in header:** [sokol_gl.h:3986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3986) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-906) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_gl.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-907) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:907 (sokol: sgl_begin_points)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-907) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_14de6b79ade390bd"></a>
## `sgl_begin_quads`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_quads ( void )
```

**Native result:** `void`.

**Call shape [`sgl_begin_quads`](../image.lm2#L57249):**

```lm2
image\gpu\sokol\sgl_begin_quads()
```

**Implementation in header:** [sokol_gl.h:4036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4036) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-912) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:912 (sokol: sgl_begin_quads)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-912) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_6a7e834834804c21"></a>
## `sgl_begin_triangle_strip`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_triangle_strip ( void )
```

**Native result:** `void`.

**Call shape [`sgl_begin_triangle_strip`](../image.lm2#L57254):**

```lm2
image\gpu\sokol\sgl_begin_triangle_strip()
```

**Implementation in header:** [sokol_gl.h:4026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4026) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-911) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:911 (sokol: sgl_begin_triangle_strip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-911) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_4677b5059928f731"></a>
## `sgl_begin_triangles`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_begin_triangles ( void )
```

**Native result:** `void`.

**Call shape [`sgl_begin_triangles`](../image.lm2#L57259):**

```lm2
image\gpu\sokol\sgl_begin_triangles()
```

**Implementation in header:** [sokol_gl.h:4016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4016) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-910) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:910 (sokol: sgl_begin_triangles)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-910) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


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

**Call shape [`sgl_c1i`](../image.lm2#L60115):**

```lm2
image\gpu\sokol\sgl_c1i(input_rgba)
```

<a id="worked-capi_f47f52aeae8533b4"></a>
**LMX example · `sgl_c1i`**

Count calls to `sgl_c1i` while processing the next item.

```lm2
if: hasItem
    image\gpu\sokol\sgl_c1i(rgba)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [sokol_gl.h:4153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4153) · [LMX adapter: image.lm2:60106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60106)

Source: [sokol_gl.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-903) · [LMX adapter: image.lm2:60106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60106) · [sokol_gl.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-903) · [LMX adapter: image.lm2:60106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60106)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:903 (sokol: sgl_c1i)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-903) · [LMX adapter: image.lm2:60106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60106)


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

**Call shape [`sgl_c3b`](../image.lm2#L60198):**

```lm2
image\gpu\sokol\sgl_c3b(input_r input_g input_b)
```

**Implementation in header:** [sokol_gl.h:4139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4139) · [LMX adapter: image.lm2:60184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60184)

Source: [sokol_gl.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-901) · [LMX adapter: image.lm2:60184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60184)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:901 (sokol: sgl_c3b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-901) · [LMX adapter: image.lm2:60184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60184)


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

**Call shape [`sgl_c3f`](../image.lm2#L55229):**

```lm2
image\gpu\sokol\sgl_c3f(input_r input_g input_b)
```

**Implementation in header:** [sokol_gl.h:4125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4125) · [LMX adapter: image.lm2:55216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55216)

Source: [sokol_gl.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-899) · [LMX adapter: image.lm2:55216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55216)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:899 (sokol: sgl_c3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-899) · [LMX adapter: image.lm2:55216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55216)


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

**Call shape [`sgl_c4b`](../image.lm2#L60249):**

```lm2
image\gpu\sokol\sgl_c4b(input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_gl.h:4146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4146) · [LMX adapter: image.lm2:60234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60234)

Source: [sokol_gl.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-902) · [LMX adapter: image.lm2:60234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60234)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:902 (sokol: sgl_c4b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-902) · [LMX adapter: image.lm2:60234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60234)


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

**Call shape [`sgl_c4f`](../image.lm2#L55261):**

```lm2
image\gpu\sokol\sgl_c4f(input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_gl.h:4132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4132) · [LMX adapter: image.lm2:55246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55246)

Source: [sokol_gl.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-900) · [LMX adapter: image.lm2:55246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55246)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:900 (sokol: sgl_c4f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-900) · [LMX adapter: image.lm2:55246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55246)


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

**Call shape [`sgl_context_draw`](../image.lm2#L59864):**

```lm2
image\gpu\sokol\sgl_context_draw(input_ctx)
```

**Implementation in header:** [sokol_gl.h:4526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4526) · [LMX adapter: image.lm2:59860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)

Source: [sokol_gl.h:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-852) · [LMX adapter: image.lm2:59860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:852 (sokol: sgl_context_draw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-852) · [LMX adapter: image.lm2:59860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)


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

**Call shape [`sgl_context_draw_layer`](../image.lm2#L56400):**

```lm2
image\gpu\sokol\sgl_context_draw_layer(input_ctx input_layer_id)
```

**Implementation in header:** [sokol_gl.h:4534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4534) · [LMX adapter: image.lm2:56394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56394)

Source: [sokol_gl.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-854) · [LMX adapter: image.lm2:56394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56394) · [sokol_gl.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-854) · [LMX adapter: image.lm2:56394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56394)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:854 (sokol: sgl_context_draw_layer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-854) · [LMX adapter: image.lm2:56394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56394)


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

**Call shape [`sgl_context_error`](../image.lm2#L59856):**

```lm2
image\gpu\sokol\sgl_context_error(input_ctx)
```

**Implementation in header:** [sokol_gl.h:3719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3719) · [LMX adapter: image.lm2:59851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59851)

Source: [sokol_gl.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-837) · [LMX adapter: image.lm2:59851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59851)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:837 (sokol: sgl_context_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-837) · [LMX adapter: image.lm2:59851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59851)


<a id="method-capi_25fb5c8f94cf28c3"></a>
## `sgl_context_make_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `sgl_context` | Immediate-mode graphics context and its queued drawing state. † |
| `desc` | `const: @sg_pipeline_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sgl_pipeline`.

```c
SOKOL_GL_API_DECL sgl_pipeline sgl_context_make_pipeline ( sgl_context ctx , const sg_pipeline_desc * desc )
```

**Native result:** `sgl_pipeline`.

**Call shape [`sgl_context_make_pipeline`](../image.lm2#L56412):**

```lm2
image\gpu\sokol\sgl_context_make_pipeline(input_ctx input_desc)
```

**Implementation in header:** [sokol_gl.h:3806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3806) · [LMX adapter: image.lm2:56405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56405)

Source: [sokol_gl.h:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-858) · [LMX adapter: image.lm2:56405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56405)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:858 (sokol: sgl_context_make_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-858) · [LMX adapter: image.lm2:56405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56405)


<a id="method-capi_1df259ab971c3aaa"></a>
## `sgl_default_context`

### Arguments

No arguments.

**LMX result type:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_default_context ( void )
```

**Native result:** `sgl_context`.

**Call shape [`sgl_default_context`](../image.lm2#L57073):**

```lm2
image\gpu\sokol\sgl_default_context()
```

**Implementation in header:** [sokol_gl.h:3772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3772) · [LMX adapter: image.lm2:57068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57068)

Source: [sokol_gl.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-844) · [LMX adapter: image.lm2:57068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57068)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:844 (sokol: sgl_default_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-844) · [LMX adapter: image.lm2:57068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57068)


<a id="method-capi_ff35791416f95e1d"></a>
## `sgl_defaults`

render state functions

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_defaults ( void )
```

**Native result:** `void`.

**Call shape [`sgl_defaults`](../image.lm2#L57265):**

```lm2
image\gpu\sokol\sgl_defaults()
```

**Implementation in header:** [sokol_gl.h:3870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3870) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-861) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_gl.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-862) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:862 (sokol: sgl_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-862) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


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

**Call shape [`sgl_deg`](../image.lm2#L55201):**

```lm2
image\gpu\sokol\sgl_deg(input_rad)
```

<a id="worked-capi_1b1e43f67d853d6d"></a>
**LMX example · `sgl_deg`**

Convert a camera’s half-turn to degrees.

```lm2
float: radians := 3.14159265, degrees := image\gpu\sokol\sgl_deg(radians)
```

A half-turn gives 180°.

**Implementation in header:** [sokol_gl.h:3735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3735) · [LMX adapter: image.lm2:55196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55196)

Source: [sokol_gl.h:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-835) · [LMX adapter: image.lm2:55196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55196) · [sokol_gl.h:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-835) · [LMX adapter: image.lm2:55196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55196)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:835 (sokol: sgl_deg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-835) · [LMX adapter: image.lm2:55196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55196)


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

**Call shape [`sgl_destroy_context`](../image.lm2#L59869):**

```lm2
image\gpu\sokol\sgl_destroy_context(input_ctx)
```

**Implementation in header:** [sokol_gl.h:3744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3744) · [LMX adapter: image.lm2:59860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)

Source: [sokol_gl.h:841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-841) · [LMX adapter: image.lm2:59860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:841 (sokol: sgl_destroy_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-841) · [LMX adapter: image.lm2:59860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)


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

**Call shape [`sgl_destroy_pipeline`](../image.lm2#L59931):**

```lm2
image\gpu\sokol\sgl_destroy_pipeline(input_pip)
```

**Implementation in header:** [sokol_gl.h:3816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3816) · [LMX adapter: image.lm2:59927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)

Source: [sokol_gl.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-859) · [LMX adapter: image.lm2:59927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927) · [sokol_gl.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-859) · [LMX adapter: image.lm2:59927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:859 (sokol: sgl_destroy_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-859) · [LMX adapter: image.lm2:59927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)


<a id="method-capi_79db40655edb8ff9"></a>
## `sgl_disable_texture`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_disable_texture ( void )
```

**Native result:** `void`.

**Call shape [`sgl_disable_texture`](../image.lm2#L57270):**

```lm2
image\gpu\sokol\sgl_disable_texture()
```

**Implementation in header:** [sokol_gl.h:3957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3957) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-868) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:868 (sokol: sgl_disable_texture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-868) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_5048fe8a00160d67"></a>
## `sgl_draw`

draw recorded commands (call inside a sokol-gfx render pass)

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_draw ( void )
```

**Native result:** `void`.

**Call shape [`sgl_draw`](../image.lm2#L57276):**

```lm2
image\gpu\sokol\sgl_draw()
```

**Implementation in header:** [sokol_gl.h:4510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4510) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-850) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_gl.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-851) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:851 (sokol: sgl_draw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-851) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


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

**Call shape [`sgl_draw_layer`](../image.lm2#L55570):**

```lm2
image\gpu\sokol\sgl_draw_layer(input_layer_id)
```

**Implementation in header:** [sokol_gl.h:4518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4518) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)

Source: [sokol_gl.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-853) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555) · [sokol_gl.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-853) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:853 (sokol: sgl_draw_layer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-853) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)


<a id="method-capi_4c60d2dc2d5237eb"></a>
## `sgl_enable_texture`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_enable_texture ( void )
```

**Native result:** `void`.

**Call shape [`sgl_enable_texture`](../image.lm2#L57281):**

```lm2
image\gpu\sokol\sgl_enable_texture()
```

**Implementation in header:** [sokol_gl.h:3947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3947) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-867) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:867 (sokol: sgl_enable_texture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-867) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_ede828c53c755b2d"></a>
## `sgl_end`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_end ( void )
```

**Native result:** `void`.

**Call shape [`sgl_end`](../image.lm2#L57286):**

```lm2
image\gpu\sokol\sgl_end()
```

**Implementation in header:** [sokol_gl.h:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4046) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-937) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:937 (sokol: sgl_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-937) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_3153398117d01318"></a>
## `sgl_error`

### Arguments

No arguments.

**LMX result type:** `sgl_error_t`.

```c
SOKOL_GL_API_DECL sgl_error_t sgl_error ( void )
```

**Native result:** `sgl_error_t`.

**Call shape [`sgl_error`](../image.lm2#L57086):**

```lm2
image\gpu\sokol\sgl_error()
```

**Implementation in header:** [sokol_gl.h:3707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3707) · [LMX adapter: image.lm2:57081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57081)

Source: [sokol_gl.h:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-836) · [LMX adapter: image.lm2:57081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57081)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:836 (sokol: sgl_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-836) · [LMX adapter: image.lm2:57081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57081)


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

**Call shape [`sgl_frustum`](../image.lm2#L55182):**

```lm2
image\gpu\sokol\sgl_frustum(input_l input_r input_b input_t input_n input_f)
```

**Implementation in header:** [sokol_gl.h:4435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4435) · [LMX adapter: image.lm2:55173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55173)

Source: [sokol_gl.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-890) · [LMX adapter: image.lm2:55173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55173)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:890 (sokol: sgl_frustum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-890) · [LMX adapter: image.lm2:55173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55173)


<a id="method-capi_959fe8d6c4661cbd"></a>
## `sgl_get_context`

### Arguments

No arguments.

**LMX result type:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_get_context ( void )
```

**Native result:** `sgl_context`.

**Call shape [`sgl_get_context`](../image.lm2#L57078):**

```lm2
image\gpu\sokol\sgl_get_context()
```

**Implementation in header:** [sokol_gl.h:3767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3767) · [LMX adapter: image.lm2:57068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57068)

Source: [sokol_gl.h:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-843) · [LMX adapter: image.lm2:57068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57068)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:843 (sokol: sgl_get_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-843) · [LMX adapter: image.lm2:57068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57068)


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

**Call shape [`sgl_layer`](../image.lm2#L55575):**

```lm2
image\gpu\sokol\sgl_layer(input_layer_id)
```

**Implementation in header:** [sokol_gl.h:3891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3891) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)

Source: [sokol_gl.h:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-870) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555) · [sokol_gl.h:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-870) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:870 (sokol: sgl_layer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-870) · [LMX adapter: image.lm2:55555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55555)


<a id="method-capi_42c7fa91916ee927"></a>
## `sgl_load_default_pipeline`

pipeline stack functions

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_load_default_pipeline ( void )
```

**Native result:** `void`.

**Call shape [`sgl_load_default_pipeline`](../image.lm2#L57292):**

```lm2
image\gpu\sokol\sgl_load_default_pipeline()
```

**Implementation in header:** [sokol_gl.h:3831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3831) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-872) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_gl.h:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-873) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:873 (sokol: sgl_load_default_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-873) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_e6ea5810975c532d"></a>
## `sgl_load_identity`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_load_identity ( void )
```

**Native result:** `void`.

**Call shape [`sgl_load_identity`](../image.lm2#L57297):**

```lm2
image\gpu\sokol\sgl_load_identity()
```

**Implementation in header:** [sokol_gl.h:4352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4352) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-882) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:882 (sokol: sgl_load_identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-882) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_114204db07b44085"></a>
## `sgl_load_matrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const: @[]float` | Transformation matrix applied to the graphics coordinates. † |

```c
SOKOL_GL_API_DECL void sgl_load_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Call shape [`sgl_load_matrix`](../image.lm2#L55081):**

```lm2
image\gpu\sokol\sgl_load_matrix(input_m)
```

**Implementation in header:** [sokol_gl.h:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4362) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)

Source: [sokol_gl.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-883) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:883 (sokol: sgl_load_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-883) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)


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

**Call shape [`sgl_load_pipeline`](../image.lm2#L59936):**

```lm2
image\gpu\sokol\sgl_load_pipeline(input_pip)
```

**Implementation in header:** [sokol_gl.h:3821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3821) · [LMX adapter: image.lm2:59927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)

Source: [sokol_gl.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-874) · [LMX adapter: image.lm2:59927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927) · [sokol_gl.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-874) · [LMX adapter: image.lm2:59927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:874 (sokol: sgl_load_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-874) · [LMX adapter: image.lm2:59927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59927)


<a id="method-capi_52ab74fe47b08481"></a>
## `sgl_load_transpose_matrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const: @[]float` | Transformation matrix applied to the graphics coordinates. † |

```c
SOKOL_GL_API_DECL void sgl_load_transpose_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Call shape [`sgl_load_transpose_matrix`](../image.lm2#L55086):**

```lm2
image\gpu\sokol\sgl_load_transpose_matrix(input_m)
```

**Implementation in header:** [sokol_gl.h:4372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4372) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)

Source: [sokol_gl.h:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-884) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:884 (sokol: sgl_load_transpose_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-884) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)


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

**Call shape [`sgl_lookat`](../image.lm2#L55158):**

```lm2
image\gpu\sokol\sgl_lookat(input_eye_x input_eye_y input_eye_z input_center_x input_center_y input_center_z input_up_x input_up_y input_up_z)
```

**Implementation in header:** [sokol_gl.h:4465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4465) · [LMX adapter: image.lm2:55146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55146)

Source: [sokol_gl.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-893) · [LMX adapter: image.lm2:55146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55146) · [sokol_gl.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-893) · [LMX adapter: image.lm2:55146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55146)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:893 (sokol: sgl_lookat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-893) · [LMX adapter: image.lm2:55146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55146)


<a id="method-capi_2424232952d893dd"></a>
## `sgl_make_context`

context functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sgl_context_desc_t` | Immediate-mode context configuration: command/vertex capacity and framebuffer formats. † |

**LMX result type:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_make_context ( const sgl_context_desc_t * desc )
```

**Native result:** `sgl_context`.

**Call shape [`sgl_make_context`](../image.lm2#L57719):**

```lm2
image\gpu\sokol\sgl_make_context(input_desc)
```

<a id="worked-capi_2424232952d893dd"></a>
**LMX example · `sgl_make_context`**

Collect the inputs of `sgl_make_context` in one method description.

```lm2
ReadSglMakeContext:
    const: @image\gpu\sokol\sgl_context_desc_t: desc
    return: image\gpu\sokol\sgl_context
    run:
        return: image\gpu\sokol\sgl_make_context(desc)
```

Calling `run` yields a `sgl_context` value that another method of the same input type can receive.

**Implementation in header:** [sokol_gl.h:3739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3739) · [LMX adapter: image.lm2:57712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57712)

Source: [sokol_gl.h:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-839) · [LMX adapter: image.lm2:57712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57712) · [sokol_gl.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-840) · [LMX adapter: image.lm2:57712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57712) · [sokol_gl.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-840) · [LMX adapter: image.lm2:57712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57712)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:840 (sokol: sgl_make_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-840) · [LMX adapter: image.lm2:57712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57712)


<a id="method-capi_4e0c25d81ab4eef2"></a>
## `sgl_make_pipeline`

create and destroy pipeline objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sg_pipeline_desc` | Prepared Sokol graphics resource configuration supplied to this operation. † |

**LMX result type:** `sgl_pipeline`.

```c
SOKOL_GL_API_DECL sgl_pipeline sgl_make_pipeline ( const sg_pipeline_desc * desc )
```

**Native result:** `sgl_pipeline`.

**Call shape [`sgl_make_pipeline`](../image.lm2#L57609):**

```lm2
image\gpu\sokol\sgl_make_pipeline(input_desc)
```

<a id="worked-capi_4e0c25d81ab4eef2"></a>
**LMX example · `sgl_make_pipeline`**

Collect the inputs of `sgl_make_pipeline` in one method description.

```lm2
ReadSglMakePipeline:
    const: @image\gpu\sokol\sg_pipeline_desc: desc
    return: image\gpu\sokol\sgl_pipeline
    run:
        return: image\gpu\sokol\sgl_make_pipeline(desc)
```

Calling `run` yields a `sgl_pipeline` value that another method of the same input type can receive.

**Implementation in header:** [sokol_gl.h:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3796) · [LMX adapter: image.lm2:57603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57603)

Source: [sokol_gl.h:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-856) · [LMX adapter: image.lm2:57603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57603) · [sokol_gl.h:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-857) · [LMX adapter: image.lm2:57603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57603)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:857 (sokol: sgl_make_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-857) · [LMX adapter: image.lm2:57603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57603)


<a id="method-capi_f2c03cdfe2596e14"></a>
## `sgl_matrix_mode_modelview`

matrix stack functions

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_modelview ( void )
```

**Native result:** `void`.

**Call shape [`sgl_matrix_mode_modelview`](../image.lm2#L57303):**

```lm2
image\gpu\sokol\sgl_matrix_mode_modelview()
```

**Implementation in header:** [sokol_gl.h:4328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4328) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-878) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_gl.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-879) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:879 (sokol: sgl_matrix_mode_modelview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-879) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_80f250092446b22c"></a>
## `sgl_matrix_mode_projection`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_projection ( void )
```

**Native result:** `void`.

**Call shape [`sgl_matrix_mode_projection`](../image.lm2#L57308):**

```lm2
image\gpu\sokol\sgl_matrix_mode_projection()
```

**Implementation in header:** [sokol_gl.h:4336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4336) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-880) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:880 (sokol: sgl_matrix_mode_projection)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-880) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_fe1209c2f68adfdf"></a>
## `sgl_matrix_mode_texture`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_texture ( void )
```

**Native result:** `void`.

**Call shape [`sgl_matrix_mode_texture`](../image.lm2#L57313):**

```lm2
image\gpu\sokol\sgl_matrix_mode_texture()
```

<a id="worked-capi_fe1209c2f68adfdf"></a>
**LMX example · `sgl_matrix_mode_texture`**

Call `sgl_matrix_mode_texture` only after a settings change.

```lm2
if: settingsChanged
    image\gpu\sokol\sgl_matrix_mode_texture()
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**Implementation in header:** [sokol_gl.h:4344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4344) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-881) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:881 (sokol: sgl_matrix_mode_texture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-881) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_1390ad21c9340cb8"></a>
## `sgl_mult_matrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const: @[]float` | Transformation matrix applied to the graphics coordinates. † |

```c
SOKOL_GL_API_DECL void sgl_mult_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Call shape [`sgl_mult_matrix`](../image.lm2#L55091):**

```lm2
image\gpu\sokol\sgl_mult_matrix(input_m)
```

**Implementation in header:** [sokol_gl.h:4382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4382) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)

Source: [sokol_gl.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-885) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:885 (sokol: sgl_mult_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-885) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)


<a id="method-capi_e4783de7923e0a49"></a>
## `sgl_mult_transpose_matrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const: @[]float` | Transformation matrix applied to the graphics coordinates. † |

```c
SOKOL_GL_API_DECL void sgl_mult_transpose_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Call shape [`sgl_mult_transpose_matrix`](../image.lm2#L55096):**

```lm2
image\gpu\sokol\sgl_mult_transpose_matrix(input_m)
```

**Implementation in header:** [sokol_gl.h:4393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4393) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)

Source: [sokol_gl.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-886) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:886 (sokol: sgl_mult_transpose_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-886) · [LMX adapter: image.lm2:55077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55077)


<a id="method-capi_a6dc6bb289b51c75"></a>
## `sgl_num_commands`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_GL_API_DECL int sgl_num_commands ( void )
```

**Native result:** `int`.

**Call shape [`sgl_num_commands`](../image.lm2#L56746):**

```lm2
image\gpu\sokol\sgl_num_commands()
```

**Implementation in header:** [sokol_gl.h:3786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3786) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

Source: [sokol_gl.h:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-848) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:848 (sokol: sgl_num_commands)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-848) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)


<a id="method-capi_1f329286b6de9c34"></a>
## `sgl_num_vertices`

get information about recorded vertices and commands in current context

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SOKOL_GL_API_DECL int sgl_num_vertices ( void )
```

**Native result:** `int`.

**Call shape [`sgl_num_vertices`](../image.lm2#L56752):**

```lm2
image\gpu\sokol\sgl_num_vertices()
```

<a id="worked-capi_1f329286b6de9c34"></a>
**LMX example · `sgl_num_vertices`**

Compare the result of `sgl_num_vertices` with a threshold of 16, including the boundary.

```lm2
int: measured := image\gpu\sokol\sgl_num_vertices(), atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [sokol_gl.h:3776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3776) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

Source: [sokol_gl.h:846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-846) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687) · [sokol_gl.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-847) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:847 (sokol: sgl_num_vertices)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-847) · [LMX adapter: image.lm2:56687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)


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

**Call shape [`sgl_ortho`](../image.lm2#L55192):**

```lm2
image\gpu\sokol\sgl_ortho(input_l input_r input_b input_t input_n input_f)
```

**Implementation in header:** [sokol_gl.h:4445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4445) · [LMX adapter: image.lm2:55173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55173)

Source: [sokol_gl.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-891) · [LMX adapter: image.lm2:55173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55173)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:891 (sokol: sgl_ortho)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-891) · [LMX adapter: image.lm2:55173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55173)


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

**Call shape [`sgl_perspective`](../image.lm2#L55169):**

```lm2
image\gpu\sokol\sgl_perspective(input_fov_y input_aspect input_z_near input_z_far)
```

**Implementation in header:** [sokol_gl.h:4455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4455) · [LMX adapter: image.lm2:55162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55162)

Source: [sokol_gl.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-892) · [LMX adapter: image.lm2:55162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55162) · [sokol_gl.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-892) · [LMX adapter: image.lm2:55162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55162)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:892 (sokol: sgl_perspective)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-892) · [LMX adapter: image.lm2:55162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55162)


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

**Call shape [`sgl_point_size`](../image.lm2#L55269):**

```lm2
image\gpu\sokol\sgl_point_size(input_s)
```

<a id="worked-capi_ef167be65ddc6c34"></a>
**LMX example · `sgl_point_size`**

Count calls to `sgl_point_size` while processing the next item.

```lm2
if: hasItem
    image\gpu\sokol\sgl_point_size(s)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [sokol_gl.h:4110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4110) · [LMX adapter: image.lm2:55265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55265)

Source: [sokol_gl.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-904) · [LMX adapter: image.lm2:55265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55265) · [sokol_gl.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-904) · [LMX adapter: image.lm2:55265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55265)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:904 (sokol: sgl_point_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-904) · [LMX adapter: image.lm2:55265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55265)


<a id="method-capi_ab7cd9c4a2056b1a"></a>
## `sgl_pop_matrix`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_pop_matrix ( void )
```

**Native result:** `void`.

**Call shape [`sgl_pop_matrix`](../image.lm2#L57318):**

```lm2
image\gpu\sokol\sgl_pop_matrix()
```

**Implementation in header:** [sokol_gl.h:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4494) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-895) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:895 (sokol: sgl_pop_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-895) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_8529810bf5c52993"></a>
## `sgl_pop_pipeline`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_pop_pipeline ( void )
```

**Native result:** `void`.

**Call shape [`sgl_pop_pipeline`](../image.lm2#L57323):**

```lm2
image\gpu\sokol\sgl_pop_pipeline()
```

**Implementation in header:** [sokol_gl.h:3856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3856) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-876) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:876 (sokol: sgl_pop_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-876) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_5107f3af15bbc6e2"></a>
## `sgl_push_matrix`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_push_matrix ( void )
```

**Native result:** `void`.

**Call shape [`sgl_push_matrix`](../image.lm2#L57328):**

```lm2
image\gpu\sokol\sgl_push_matrix()
```

**Implementation in header:** [sokol_gl.h:4475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4475) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-894) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:894 (sokol: sgl_push_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-894) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_008136473ccbe664"></a>
## `sgl_push_pipeline`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_push_pipeline ( void )
```

**Native result:** `void`.

**Call shape [`sgl_push_pipeline`](../image.lm2#L57333):**

```lm2
image\gpu\sokol\sgl_push_pipeline()
```

**Implementation in header:** [sokol_gl.h:3841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3841) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-875) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:875 (sokol: sgl_push_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-875) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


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

**Call shape [`sgl_rad`](../image.lm2#L55117):**

```lm2
image\gpu\sokol\sgl_rad(input_deg)
```

**Implementation in header:** [sokol_gl.h:3731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3731) · [LMX adapter: image.lm2:55112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55112)

Source: [sokol_gl.h:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-834) · [LMX adapter: image.lm2:55112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55112) · [sokol_gl.h:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-834) · [LMX adapter: image.lm2:55112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55112)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:834 (sokol: sgl_rad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-834) · [LMX adapter: image.lm2:55112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55112)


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

**Call shape [`sgl_rotate`](../image.lm2#L55108):**

```lm2
image\gpu\sokol\sgl_rotate(input_angle_rad input_x input_y input_z)
```

**Implementation in header:** [sokol_gl.h:4405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4405) · [LMX adapter: image.lm2:55101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55101)

Source: [sokol_gl.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-887) · [LMX adapter: image.lm2:55101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55101) · [sokol_gl.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-887) · [LMX adapter: image.lm2:55101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55101)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:887 (sokol: sgl_rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-887) · [LMX adapter: image.lm2:55101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55101)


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

**Call shape [`sgl_scale`](../image.lm2#L55395):**

```lm2
image\gpu\sokol\sgl_scale(input_x input_y input_z)
```

**Implementation in header:** [sokol_gl.h:4415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4415) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)

Source: [sokol_gl.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-888) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389) · [sokol_gl.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-888) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:888 (sokol: sgl_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-888) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)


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

**Call shape [`sgl_scissor_rect`](../image.lm2#L55884):**

```lm2
image\gpu\sokol\sgl_scissor_rect(input_x input_y input_w input_h input_origin_top_left)
```

**Implementation in header:** [sokol_gl.h:3924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3924) · [LMX adapter: image.lm2:55875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55875)

Source: [sokol_gl.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-865) · [LMX adapter: image.lm2:55875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55875)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:865 (sokol: sgl_scissor_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-865) · [LMX adapter: image.lm2:55875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55875)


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

**Call shape [`sgl_scissor_rectf`](../image.lm2#L55694):**

```lm2
image\gpu\sokol\sgl_scissor_rectf(input_x input_y input_w input_h input_origin_top_left)
```

**Implementation in header:** [sokol_gl.h:3943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3943) · [LMX adapter: image.lm2:55685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55685)

Source: [sokol_gl.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-866) · [LMX adapter: image.lm2:55685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55685)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:866 (sokol: sgl_scissor_rectf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-866) · [LMX adapter: image.lm2:55685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55685)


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

**Call shape [`sgl_set_context`](../image.lm2#L59874):**

```lm2
image\gpu\sokol\sgl_set_context(input_ctx)
```

**Implementation in header:** [sokol_gl.h:3756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3756) · [LMX adapter: image.lm2:59860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)

Source: [sokol_gl.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-842) · [LMX adapter: image.lm2:59860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:842 (sokol: sgl_set_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-842) · [LMX adapter: image.lm2:59860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59860)


<a id="method-capi_a220f83c6ade6f9e"></a>
## `sgl_setup`

setup/shutdown/misc

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `desc` | `const: @sgl_desc_t` | Immediate-mode renderer configuration and default-context limits. † |

```c
SOKOL_GL_API_DECL void sgl_setup ( const sgl_desc_t * desc )
```

**Native result:** `void`.

**Call shape [`sgl_setup`](../image.lm2#L57729):**

```lm2
image\gpu\sokol\sgl_setup(input_desc)
```

**Implementation in header:** [sokol_gl.h:3676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3676) · [LMX adapter: image.lm2:57724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57724)

Source: [sokol_gl.h:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-831) · [LMX adapter: image.lm2:57724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57724) · [sokol_gl.h:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-832) · [LMX adapter: image.lm2:57724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57724) · [sokol_gl.h:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-832) · [LMX adapter: image.lm2:57724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57724)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:832 (sokol: sgl_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-832) · [LMX adapter: image.lm2:57724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57724)


<a id="method-capi_92e388445e1634fc"></a>
## `sgl_shutdown`

### Arguments

No arguments.

```c
SOKOL_GL_API_DECL void sgl_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`sgl_shutdown`](../image.lm2#L57338):**

```lm2
image\gpu\sokol\sgl_shutdown()
```

**Implementation in header:** [sokol_gl.h:3690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3690) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_gl.h:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-833) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:833 (sokol: sgl_shutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-833) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)


<a id="method-capi_73998d482e47d47d"></a>
## `sgl_t2f`

these functions only set the internal 'current texcoord / color / point size' (valid inside or outside begin/end)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `u` | `float` | Texture-coordinate component or vector. † |
| `v` | `float` | Texture-coordinate component or vector. † |

```c
SOKOL_GL_API_DECL void sgl_t2f ( float u , float v )
```

**Native result:** `void`.

**Call shape [`sgl_t2f`](../image.lm2#L55280):**

```lm2
image\gpu\sokol\sgl_t2f(input_u input_v)
```

<a id="worked-capi_73998d482e47d47d"></a>
**LMX example · `sgl_t2f`**

Count calls to `sgl_t2f` while processing the next item.

```lm2
if: hasItem
    image\gpu\sokol\sgl_t2f(u v)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [sokol_gl.h:4117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4117) · [LMX adapter: image.lm2:55273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55273)

Source: [sokol_gl.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-897) · [LMX adapter: image.lm2:55273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55273) · [sokol_gl.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-898) · [LMX adapter: image.lm2:55273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55273)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:898 (sokol: sgl_t2f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-898) · [LMX adapter: image.lm2:55273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55273)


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

**Call shape [`sgl_texture`](../image.lm2#L56389):**

```lm2
image\gpu\sokol\sgl_texture(input_tex_view input_smp)
```

<a id="worked-capi_63736a25f4896659"></a>
**LMX example · `sgl_texture`**

Count calls to `sgl_texture` while processing the next item.

```lm2
if: hasItem
    image\gpu\sokol\sgl_texture(tex_view smp)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [sokol_gl.h:3967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3967) · [LMX adapter: image.lm2:56383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56383)

Source: [sokol_gl.h:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-869) · [LMX adapter: image.lm2:56383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56383)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:869 (sokol: sgl_texture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-869) · [LMX adapter: image.lm2:56383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56383)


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

**Call shape [`sgl_translate`](../image.lm2#L55402):**

```lm2
image\gpu\sokol\sgl_translate(input_x input_y input_z)
```

**Implementation in header:** [sokol_gl.h:4425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4425) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)

Source: [sokol_gl.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-889) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389) · [sokol_gl.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-889) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:889 (sokol: sgl_translate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-889) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)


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

**Call shape [`sgl_v2f`](../image.lm2#L55320):**

```lm2
image\gpu\sokol\sgl_v2f(input_x input_y)
```

<a id="worked-capi_ee0973f9dfade5ca"></a>
**LMX example · `sgl_v2f`**

Count calls to `sgl_v2f` while processing the next item.

```lm2
if: hasItem
    image\gpu\sokol\sgl_v2f(x y)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [sokol_gl.h:4160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4160) · [LMX adapter: image.lm2:55302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302)

Source: [sokol_gl.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-913) · [LMX adapter: image.lm2:55302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302) · [sokol_gl.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-913) · [LMX adapter: image.lm2:55302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:913 (sokol: sgl_v2f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-913) · [LMX adapter: image.lm2:55302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55302)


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

**Call shape [`sgl_v2f_c1i`](../image.lm2#L55828):**

```lm2
image\gpu\sokol\sgl_v2f_c1i(input_x input_y input_rgba)
```

**Implementation in header:** [sokol_gl.h:4216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4216) · [LMX adapter: image.lm2:55821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55821)

Source: [sokol_gl.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-921) · [LMX adapter: image.lm2:55821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55821) · [sokol_gl.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-921) · [LMX adapter: image.lm2:55821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55821)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:921 (sokol: sgl_v2f_c1i)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-921) · [LMX adapter: image.lm2:55821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55821)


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

**Call shape [`sgl_v2f_c3b`](../image.lm2#L55842):**

```lm2
image\gpu\sokol\sgl_v2f_c3b(input_x input_y input_r input_g input_b)
```

**Implementation in header:** [sokol_gl.h:4195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4195) · [LMX adapter: image.lm2:55833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55833)

Source: [sokol_gl.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-918) · [LMX adapter: image.lm2:55833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55833) · [sokol_gl.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-918) · [LMX adapter: image.lm2:55833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55833)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:918 (sokol: sgl_v2f_c3b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-918) · [LMX adapter: image.lm2:55833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55833)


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

**Call shape [`sgl_v2f_c3f`](../image.lm2#L55332):**

```lm2
image\gpu\sokol\sgl_v2f_c3f(input_x input_y input_r input_g input_b)
```

**Implementation in header:** [sokol_gl.h:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4188) · [LMX adapter: image.lm2:55324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55324)

Source: [sokol_gl.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-917) · [LMX adapter: image.lm2:55324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55324) · [sokol_gl.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-917) · [LMX adapter: image.lm2:55324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55324)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:917 (sokol: sgl_v2f_c3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-917) · [LMX adapter: image.lm2:55324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55324)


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

**Call shape [`sgl_v2f_c4b`](../image.lm2#L55857):**

```lm2
image\gpu\sokol\sgl_v2f_c4b(input_x input_y input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_gl.h:4209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4209) · [LMX adapter: image.lm2:55847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55847)

Source: [sokol_gl.h:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-920) · [LMX adapter: image.lm2:55847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55847) · [sokol_gl.h:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-920) · [LMX adapter: image.lm2:55847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55847)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:920 (sokol: sgl_v2f_c4b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-920) · [LMX adapter: image.lm2:55847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55847)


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

**Call shape [`sgl_v2f_c4f`](../image.lm2#L55345):**

```lm2
image\gpu\sokol\sgl_v2f_c4f(input_x input_y input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_gl.h:4202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4202) · [LMX adapter: image.lm2:55336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55336)

Source: [sokol_gl.h:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-919) · [LMX adapter: image.lm2:55336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55336) · [sokol_gl.h:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-919) · [LMX adapter: image.lm2:55336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55336)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:919 (sokol: sgl_v2f_c4f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-919) · [LMX adapter: image.lm2:55336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55336)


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

**Call shape [`sgl_v2f_t2f`](../image.lm2#L55356):**

```lm2
image\gpu\sokol\sgl_v2f_t2f(input_x input_y input_u input_v)
```

**Implementation in header:** [sokol_gl.h:4174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4174) · [LMX adapter: image.lm2:55349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55349)

Source: [sokol_gl.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-915) · [LMX adapter: image.lm2:55349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55349) · [sokol_gl.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-915) · [LMX adapter: image.lm2:55349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55349)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:915 (sokol: sgl_v2f_t2f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-915) · [LMX adapter: image.lm2:55349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55349)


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

**Call shape [`sgl_v2f_t2f_c1i`](../image.lm2#L55739):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c1i(input_x input_y input_u input_v input_rgba)
```

**Implementation in header:** [sokol_gl.h:4286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4286) · [LMX adapter: image.lm2:55730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55730)

Source: [sokol_gl.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-931) · [LMX adapter: image.lm2:55730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55730) · [sokol_gl.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-931) · [LMX adapter: image.lm2:55730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55730)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:931 (sokol: sgl_v2f_t2f_c1i)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-931) · [LMX adapter: image.lm2:55730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55730)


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

**Call shape [`sgl_v2f_t2f_c3b`](../image.lm2#L55755):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c3b(input_x input_y input_u input_v input_r input_g input_b)
```

**Implementation in header:** [sokol_gl.h:4265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4265) · [LMX adapter: image.lm2:55744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55744)

Source: [sokol_gl.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-928) · [LMX adapter: image.lm2:55744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55744) · [sokol_gl.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-928) · [LMX adapter: image.lm2:55744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55744)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:928 (sokol: sgl_v2f_t2f_c3b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-928) · [LMX adapter: image.lm2:55744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55744)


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

**Call shape [`sgl_v2f_t2f_c3f`](../image.lm2#L55370):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c3f(input_x input_y input_u input_v input_r input_g input_b)
```

**Implementation in header:** [sokol_gl.h:4258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4258) · [LMX adapter: image.lm2:55360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55360)

Source: [sokol_gl.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-927) · [LMX adapter: image.lm2:55360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55360) · [sokol_gl.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-927) · [LMX adapter: image.lm2:55360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55360)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:927 (sokol: sgl_v2f_t2f_c3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-927) · [LMX adapter: image.lm2:55360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55360)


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

**Call shape [`sgl_v2f_t2f_c4b`](../image.lm2#L55772):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c4b(input_x input_y input_u input_v input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_gl.h:4279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4279) · [LMX adapter: image.lm2:55760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55760)

Source: [sokol_gl.h:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-930) · [LMX adapter: image.lm2:55760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55760) · [sokol_gl.h:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-930) · [LMX adapter: image.lm2:55760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55760)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:930 (sokol: sgl_v2f_t2f_c4b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-930) · [LMX adapter: image.lm2:55760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55760)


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

**Call shape [`sgl_v2f_t2f_c4f`](../image.lm2#L55385):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c4f(input_x input_y input_u input_v input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_gl.h:4272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4272) · [LMX adapter: image.lm2:55374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55374)

Source: [sokol_gl.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-929) · [LMX adapter: image.lm2:55374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55374) · [sokol_gl.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-929) · [LMX adapter: image.lm2:55374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55374)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:929 (sokol: sgl_v2f_t2f_c4f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-929) · [LMX adapter: image.lm2:55374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55374)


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

**Call shape [`sgl_v3f`](../image.lm2#L55409):**

```lm2
image\gpu\sokol\sgl_v3f(input_x input_y input_z)
```

**Implementation in header:** [sokol_gl.h:4167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4167) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)

Source: [sokol_gl.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-914) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389) · [sokol_gl.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-914) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:914 (sokol: sgl_v3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-914) · [LMX adapter: image.lm2:55389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55389)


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

**Call shape [`sgl_v3f_c1i`](../image.lm2#L55785):**

```lm2
image\gpu\sokol\sgl_v3f_c1i(input_x input_y input_z input_rgba)
```

**Implementation in header:** [sokol_gl.h:4251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4251) · [LMX adapter: image.lm2:55777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55777)

Source: [sokol_gl.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-926) · [LMX adapter: image.lm2:55777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55777) · [sokol_gl.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-926) · [LMX adapter: image.lm2:55777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55777)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:926 (sokol: sgl_v3f_c1i)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-926) · [LMX adapter: image.lm2:55777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55777)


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

**Call shape [`sgl_v3f_c3b`](../image.lm2#L55800):**

```lm2
image\gpu\sokol\sgl_v3f_c3b(input_x input_y input_z input_r input_g input_b)
```

**Implementation in header:** [sokol_gl.h:4230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4230) · [LMX adapter: image.lm2:55790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55790)

Source: [sokol_gl.h:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-923) · [LMX adapter: image.lm2:55790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55790) · [sokol_gl.h:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-923) · [LMX adapter: image.lm2:55790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55790)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:923 (sokol: sgl_v3f_c3b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-923) · [LMX adapter: image.lm2:55790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55790)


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

**Call shape [`sgl_v3f_c3f`](../image.lm2#L55422):**

```lm2
image\gpu\sokol\sgl_v3f_c3f(input_x input_y input_z input_r input_g input_b)
```

**Implementation in header:** [sokol_gl.h:4223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4223) · [LMX adapter: image.lm2:55413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55413)

Source: [sokol_gl.h:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-922) · [LMX adapter: image.lm2:55413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55413) · [sokol_gl.h:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-922) · [LMX adapter: image.lm2:55413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55413)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:922 (sokol: sgl_v3f_c3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-922) · [LMX adapter: image.lm2:55413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55413)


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

**Call shape [`sgl_v3f_c4b`](../image.lm2#L55816):**

```lm2
image\gpu\sokol\sgl_v3f_c4b(input_x input_y input_z input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_gl.h:4244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4244) · [LMX adapter: image.lm2:55805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55805)

Source: [sokol_gl.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-925) · [LMX adapter: image.lm2:55805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55805) · [sokol_gl.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-925) · [LMX adapter: image.lm2:55805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55805)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:925 (sokol: sgl_v3f_c4b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-925) · [LMX adapter: image.lm2:55805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55805)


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

**Call shape [`sgl_v3f_c4f`](../image.lm2#L55436):**

```lm2
image\gpu\sokol\sgl_v3f_c4f(input_x input_y input_z input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_gl.h:4237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4237) · [LMX adapter: image.lm2:55426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55426)

Source: [sokol_gl.h:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-924) · [LMX adapter: image.lm2:55426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55426) · [sokol_gl.h:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-924) · [LMX adapter: image.lm2:55426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55426)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:924 (sokol: sgl_v3f_c4f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-924) · [LMX adapter: image.lm2:55426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55426)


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

**Call shape [`sgl_v3f_t2f`](../image.lm2#L55448):**

```lm2
image\gpu\sokol\sgl_v3f_t2f(input_x input_y input_z input_u input_v)
```

**Implementation in header:** [sokol_gl.h:4181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4181) · [LMX adapter: image.lm2:55440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55440)

Source: [sokol_gl.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-916) · [LMX adapter: image.lm2:55440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55440) · [sokol_gl.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-916) · [LMX adapter: image.lm2:55440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55440)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:916 (sokol: sgl_v3f_t2f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-916) · [LMX adapter: image.lm2:55440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55440)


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

**Call shape [`sgl_v3f_t2f_c1i`](../image.lm2#L55645):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c1i(input_x input_y input_z input_u input_v input_rgba)
```

**Implementation in header:** [sokol_gl.h:4321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4321) · [LMX adapter: image.lm2:55635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55635)

Source: [sokol_gl.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-936) · [LMX adapter: image.lm2:55635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55635) · [sokol_gl.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-936) · [LMX adapter: image.lm2:55635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55635)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:936 (sokol: sgl_v3f_t2f_c1i)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-936) · [LMX adapter: image.lm2:55635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55635)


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

**Call shape [`sgl_v3f_t2f_c3b`](../image.lm2#L55662):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c3b(input_x input_y input_z input_u input_v input_r input_g input_b)
```

**Implementation in header:** [sokol_gl.h:4300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4300) · [LMX adapter: image.lm2:55650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55650)

Source: [sokol_gl.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-933) · [LMX adapter: image.lm2:55650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55650) · [sokol_gl.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-933) · [LMX adapter: image.lm2:55650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55650)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:933 (sokol: sgl_v3f_t2f_c3b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-933) · [LMX adapter: image.lm2:55650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55650)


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

**Call shape [`sgl_v3f_t2f_c3f`](../image.lm2#L55463):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c3f(input_x input_y input_z input_u input_v input_r input_g input_b)
```

**Implementation in header:** [sokol_gl.h:4293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4293) · [LMX adapter: image.lm2:55452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55452)

Source: [sokol_gl.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-932) · [LMX adapter: image.lm2:55452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55452) · [sokol_gl.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-932) · [LMX adapter: image.lm2:55452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55452)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:932 (sokol: sgl_v3f_t2f_c3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-932) · [LMX adapter: image.lm2:55452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55452)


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

**Call shape [`sgl_v3f_t2f_c4b`](../image.lm2#L55680):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c4b(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_gl.h:4314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4314) · [LMX adapter: image.lm2:55667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55667)

Source: [sokol_gl.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-935) · [LMX adapter: image.lm2:55667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55667) · [sokol_gl.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-935) · [LMX adapter: image.lm2:55667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55667)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:935 (sokol: sgl_v3f_t2f_c4b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-935) · [LMX adapter: image.lm2:55667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55667)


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

**Call shape [`sgl_v3f_t2f_c4f`](../image.lm2#L55479):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c4f(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_gl.h:4307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4307) · [LMX adapter: image.lm2:55467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55467)

Source: [sokol_gl.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-934) · [LMX adapter: image.lm2:55467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55467) · [sokol_gl.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-934) · [LMX adapter: image.lm2:55467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55467)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:934 (sokol: sgl_v3f_t2f_c4f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-934) · [LMX adapter: image.lm2:55467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55467)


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

**Call shape [`sgl_viewport`](../image.lm2#L55893):**

```lm2
image\gpu\sokol\sgl_viewport(input_x input_y input_w input_h input_origin_top_left)
```

**Implementation in header:** [sokol_gl.h:3901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3901) · [LMX adapter: image.lm2:55875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55875)

Source: [sokol_gl.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-863) · [LMX adapter: image.lm2:55875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55875)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:863 (sokol: sgl_viewport)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-863) · [LMX adapter: image.lm2:55875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55875)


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

**Call shape [`sgl_viewportf`](../image.lm2#L55703):**

```lm2
image\gpu\sokol\sgl_viewportf(input_x input_y input_w input_h input_origin_top_left)
```

**Implementation in header:** [sokol_gl.h:3920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3920) · [LMX adapter: image.lm2:55685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55685)

Source: [sokol_gl.h:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-864) · [LMX adapter: image.lm2:55685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55685)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:864 (sokol: sgl_viewportf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-864) · [LMX adapter: image.lm2:55685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55685)


<a id="method-capi_9220661c6864dfa0"></a>
## `sglue_environment`

### Arguments

No arguments.

**LMX result type:** `sg_environment`.

```c
SOKOL_GLUE_API_DECL sg_environment sglue_environment ( void )
```

**Native result:** `sg_environment`.

**Call shape [`sglue_environment`](../image.lm2#L56985):**

```lm2
image\gpu\sokol\sglue_environment()
```

**Implementation in header:** [sokol_glue.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-159) · [LMX adapter: image.lm2:56980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56980)

Source: [sokol_glue.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-106) · [LMX adapter: image.lm2:56980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56980)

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

**Call shape [`sglue_swapchain`](../image.lm2#L57057):**

```lm2
image\gpu\sokol\sglue_swapchain()
```

**Implementation in header:** [sokol_glue.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-178) · [LMX adapter: image.lm2:57052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57052)

Source: [sokol_glue.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-107) · [LMX adapter: image.lm2:57052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57052)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ae8f8b92a0a336f2"></a>
## `slbx_letterbox`

compute viewport for 'letterboxing' fixed-aspect content in a variable-aspect framebuffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `width` | `int` | Available destination width for letterboxed content. † |
| `height` | `int` | Available destination height for letterboxed content. † |
| `desc` | `const: @slbx_letterbox_desc` | Letterboxing policy: content aspect, anchors, safe borders and scaling options. † |

**LMX result type:** `slbx_viewport`.

```c
SOKOL_LETTERBOX_API_DECL slbx_viewport slbx_letterbox ( int width , int height , const slbx_letterbox_desc * desc )
```

**Native result:** `slbx_viewport`.

**Call shape [`slbx_letterbox`](../image.lm2#L55930):**

```lm2
image\gpu\sokol\slbx_letterbox(input_width input_height input_desc)
```

**Implementation in header:** [sokol_letterbox.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=en#line-198) · [LMX adapter: image.lm2:55920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55920)

Source: [sokol_letterbox.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=en#line-173) · [LMX adapter: image.lm2:55920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55920) · [sokol_letterbox.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=en#line-174) · [LMX adapter: image.lm2:55920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55920) · [sokol_letterbox.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=en#line-174) · [LMX adapter: image.lm2:55920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55920)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ccf8395681f46c77"></a>
## `slog_func`

Plug this function into the 'logger.func' struct item when initializing any of the sokol headers. For instance for sokol_audio.h it would look like this:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `const: @char` | Subsystem tag attached to the log message. † |
| `log_level` | `uint32_t` | Severity level of the log message. † |
| `log_item` | `uint32_t` | Subsystem-specific log item identifier. † |
| `message` | `const: @char` | Text of the log message. † |
| `line_nr` | `uint32_t` | Source-code line number associated with the log event. † |
| `filename` | `const: @char` | Source-file name attached to the diagnostic log message. † |
| `user_data` | `@` | User-context slot retained by the callback signature and unused by this logger. † |

```c
SOKOL_LOG_API_DECL void slog_func ( const char * tag , uint32_t log_level , uint32_t log_item , const char * message , uint32_t line_nr , const char * filename , void * user_data )
```

**Native result:** `void`.

**Call shape [`slog_func`](../image.lm2#L55618):**

```lm2
image\gpu\sokol\slog_func(input_tag input_log_level input_log_item input_message input_line_nr input_filename input_user_data)
```

<details>
<summary>Details from the library documentation</summary>

saudio_setup(&(saudio_desc){
.logger = {
.func = slog_func
}
});

</details>

**Implementation in header:** [sokol_log.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=en#line-252) · [LMX adapter: image.lm2:55601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55601)

Source: [sokol_log.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=en#line-124) · [LMX adapter: image.lm2:55601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55601) · [sokol_log.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=en#line-134) · [LMX adapter: image.lm2:55601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55601) · [sokol_log.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=en#line-134) · [LMX adapter: image.lm2:55601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55601) · [sokol_log.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=en#line-252) · [LMX adapter: image.lm2:55601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55601)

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

**Call shape [`smemtrack_alloc`](../image.lm2#L56424):**

```lm2
image\gpu\sokol\smemtrack_alloc(input_size input_user_data)
```

**Implementation in header:** [sokol_memtrack.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-136) · [LMX adapter: image.lm2:56417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56417)

Source: [sokol_memtrack.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-99) · [LMX adapter: image.lm2:56417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56417) · [sokol_memtrack.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-99) · [LMX adapter: image.lm2:56417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56417) · [sokol_memtrack.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-136) · [LMX adapter: image.lm2:56417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56417)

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

**Call shape [`smemtrack_free`](../image.lm2#L57353):**

```lm2
image\gpu\sokol\smemtrack_free(input_ptr input_user_data)
```

**Implementation in header:** [sokol_memtrack.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-152) · [LMX adapter: image.lm2:57348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57348)

Source: [sokol_memtrack.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-100) · [LMX adapter: image.lm2:57348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57348) · [sokol_memtrack.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-100) · [LMX adapter: image.lm2:57348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57348) · [sokol_memtrack.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-136) · [LMX adapter: image.lm2:57348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57348)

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

**Call shape [`smemtrack_info`](../image.lm2#L57094):**

```lm2
image\gpu\sokol\smemtrack_info()
```

<a id="worked-capi_10e912279224607b"></a>
**LMX example · `smemtrack_info`**

Collect the inputs of `smemtrack_info` in one method description.

```lm2
ReadSmemtrackInfo:
    return: image\gpu\sokol\smemtrack_info_t
    run:
        return: image\gpu\sokol\smemtrack_info()
```

Calling `run` yields a `smemtrack_info_t` value that another method of the same input type can receive.

**Implementation in header:** [sokol_memtrack.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-163) · [LMX adapter: image.lm2:57089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57089)

Source: [sokol_memtrack.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=en#line-98) · [LMX adapter: image.lm2:57089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57089)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_88f4db49a709e7eb"></a>
## `sokol_main`

this is just a stub so the linker doesn't complain

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argc` | `int` | Number of command-line arguments supplied to the application. † |
| `argv` | `@[]@char` | Array of command-line argument strings supplied to the application. † |

**LMX result type:** `sapp_desc`.

```c
extern sapp_desc sokol_main ( int argc , char * argv [ ] )
```

**Native result:** `sapp_desc`.

**Call shape [`sokol_main`](../image.lm2#L55870):**

```lm2
image\gpu\sokol\sokol_main(input_argc input_argv)
```

<a id="worked-capi_88f4db49a709e7eb"></a>
**LMX example · `sokol_main`**

Collect the inputs of `sokol_main` in one method description.

```lm2
ReadSokolMain:
    int: argc
    @[]@char: argv
    return: image\gpu\sokol\sapp_desc
    run:
        return: image\gpu\sokol\sokol_main(argc argv)
```

Calling `run` yields a `sapp_desc` value that another method of the same input type can receive.

**Implementation in header:** [sokol_app.h:14566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14566) · [LMX adapter: image.lm2:55862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55862)

Source: [sokol_app.h:14565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14565) · [LMX adapter: image.lm2:55862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55862) · [sokol_app.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2196) · [LMX adapter: image.lm2:55862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55862) · [sokol_app.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2196) · [LMX adapter: image.lm2:55862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55862)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2196 (sokol: sokol_main)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2196) · [LMX adapter: image.lm2:55862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55862)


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

**Call shape [`sshape_box_sizes`](../image.lm2#L56436):**

```lm2
image\gpu\sokol\sshape_box_sizes(input_tiles input_vertex_size)
```

**Implementation in header:** [sokol_shape.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-961) · [LMX adapter: image.lm2:56429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56429)

Source: [sokol_shape.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-541) · [LMX adapter: image.lm2:56429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56429) · [sokol_shape.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-541) · [LMX adapter: image.lm2:56429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56429)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bb138bfb06eac307"></a>
## `sshape_build_box`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@sshape_state_t` | Shape-generation state describing generated vertices and indices. † |
| `params` | `const: @sshape_box_t` | Shape configuration specifying box dimensions and tiling, colors and transformation. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_box ( sshape_state_t * state , const sshape_box_t * params )
```

**Native result:** `void`.

**Call shape [`sshape_build_box`](../image.lm2#L55985):**

```lm2
image\gpu\sokol\sshape_build_box(input_state input_params)
```

**Implementation in header:** [sokol_shape.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1068) · [LMX adapter: image.lm2:55978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55978)

Source: [sokol_shape.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-531) · [LMX adapter: image.lm2:55978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55978) · [sokol_shape.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-531) · [LMX adapter: image.lm2:55978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55978)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2f3dfa252e28cfa1"></a>
## `sshape_build_cylinder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@sshape_state_t` | Shape-generation state describing generated vertices and indices. † |
| `params` | `const: @sshape_cylinder_t` | Shape configuration specifying cylinder radius, height and tessellation, colors and transformation. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_cylinder ( sshape_state_t * state , const sshape_cylinder_t * params )
```

**Native result:** `void`.

**Call shape [`sshape_build_cylinder`](../image.lm2#L55997):**

```lm2
image\gpu\sokol\sshape_build_cylinder(input_state input_params)
```

**Implementation in header:** [sokol_shape.h:1297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1297) · [LMX adapter: image.lm2:55990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55990)

Source: [sokol_shape.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-533) · [LMX adapter: image.lm2:55990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55990) · [sokol_shape.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-533) · [LMX adapter: image.lm2:55990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55990)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_88f769846cb783ff"></a>
## `sshape_build_plane`

shape builder functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@sshape_state_t` | Shape-generation state describing generated vertices and indices. † |
| `params` | `const: @sshape_plane_t` | Shape configuration specifying plane dimensions and tiling, colors and transformation. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_plane ( sshape_state_t * state , const sshape_plane_t * params )
```

**Native result:** `void`.

**Call shape [`sshape_build_plane`](../image.lm2#L56010):**

```lm2
image\gpu\sokol\sshape_build_plane(input_state input_params)
```

**Implementation in header:** [sokol_shape.h:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1021) · [LMX adapter: image.lm2:56002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56002)

Source: [sokol_shape.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-529) · [LMX adapter: image.lm2:56002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56002) · [sokol_shape.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-530) · [LMX adapter: image.lm2:56002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56002) · [sokol_shape.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-530) · [LMX adapter: image.lm2:56002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56002)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d7ef51bc1e0c4333"></a>
## `sshape_build_sphere`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@sshape_state_t` | Shape-generation state describing generated vertices and indices. † |
| `params` | `const: @sshape_sphere_t` | Shape configuration specifying sphere radius and tessellation, colors and transformation. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_sphere ( sshape_state_t * state , const sshape_sphere_t * params )
```

**Native result:** `void`.

**Call shape [`sshape_build_sphere`](../image.lm2#L56022):**

```lm2
image\gpu\sokol\sshape_build_sphere(input_state input_params)
```

**Implementation in header:** [sokol_shape.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1182) · [LMX adapter: image.lm2:56015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56015)

Source: [sokol_shape.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-532) · [LMX adapter: image.lm2:56015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56015) · [sokol_shape.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-532) · [LMX adapter: image.lm2:56015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56015)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b5ece30fe812487b"></a>
## `sshape_build_torus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@sshape_state_t` | Shape-generation state describing generated vertices and indices. † |
| `params` | `const: @sshape_torus_t` | Shape configuration specifying torus radii and tessellation, colors and transformation. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_torus ( sshape_state_t * state , const sshape_torus_t * params )
```

**Native result:** `void`.

**Call shape [`sshape_build_torus`](../image.lm2#L56034):**

```lm2
image\gpu\sokol\sshape_build_torus(input_state input_params)
```

**Implementation in header:** [sokol_shape.h:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1388) · [LMX adapter: image.lm2:56027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56027)

Source: [sokol_shape.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-534) · [LMX adapter: image.lm2:56027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56027) · [sokol_shape.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-534) · [LMX adapter: image.lm2:56027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56027)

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

**Call shape [`sshape_color_3b`](../image.lm2#L60180):**

```lm2
image\gpu\sokol\sshape_color_3b(input_r input_g input_b)
```

**Implementation in header:** [sokol_shape.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-925) · [LMX adapter: image.lm2:60173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60173)

Source: [sokol_shape.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-560) · [LMX adapter: image.lm2:60173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60173)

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

**Call shape [`sshape_color_3f`](../image.lm2#L55212):**

```lm2
image\gpu\sokol\sshape_color_3f(input_r input_g input_b)
```

**Implementation in header:** [sokol_shape.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-917) · [LMX adapter: image.lm2:55205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55205)

Source: [sokol_shape.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-558) · [LMX adapter: image.lm2:55205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55205)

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

**Call shape [`sshape_color_4b`](../image.lm2#L60230):**

```lm2
image\gpu\sokol\sshape_color_4b(input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_shape.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-921) · [LMX adapter: image.lm2:60222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60222)

Source: [sokol_shape.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-559) · [LMX adapter: image.lm2:60222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60222)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e44a5a10b236f44b"></a>
## `sshape_color_4f`

helper functions to build packed color value from floats or bytes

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

**Native result:** `uint32_t`.

**Call shape [`sshape_color_4f`](../image.lm2#L55242):**

```lm2
image\gpu\sokol\sshape_color_4f(input_r input_g input_b input_a)
```

**Implementation in header:** [sokol_shape.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-913) · [LMX adapter: image.lm2:55233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55233)

Source: [sokol_shape.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-556) · [LMX adapter: image.lm2:55233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55233) · [sokol_shape.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-557) · [LMX adapter: image.lm2:55233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55233)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_20d4510bb5648212"></a>
## `sshape_color_vertex_attr_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `const: @sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_color_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Call shape [`sshape_color_vertex_attr_state`](../image.lm2#L57765):**

```lm2
image\gpu\sokol\sshape_color_vertex_attr_state(input_state)
```

**Implementation in header:** [sokol_shape.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1520) · [LMX adapter: image.lm2:57760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57760)

Source: [sokol_shape.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-554) · [LMX adapter: image.lm2:57760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57760)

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

**Call shape [`sshape_cylinder_sizes`](../image.lm2#L56468):**

```lm2
image\gpu\sokol\sshape_cylinder_sizes(input_slices input_stacks input_vertex_size)
```

**Implementation in header:** [sokol_shape.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-983) · [LMX adapter: image.lm2:56460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56460)

Source: [sokol_shape.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-543) · [LMX adapter: image.lm2:56460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56460) · [sokol_shape.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-543) · [LMX adapter: image.lm2:56460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56460)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e8fe70b4048cad60"></a>
## `sshape_element_range`

extract sokol-gfx desc structs and primitive ranges from build state

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `const: @sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sshape_element_range_t`.

```c
SOKOL_SHAPE_API_DECL sshape_element_range_t sshape_element_range ( const sshape_state_t * state )
```

**Native result:** `sshape_element_range_t`.

**Call shape [`sshape_element_range`](../image.lm2#L57799):**

```lm2
image\gpu\sokol\sshape_element_range(input_state)
```

**Implementation in header:** [sokol_shape.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1472) · [LMX adapter: image.lm2:57793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57793)

Source: [sokol_shape.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-546) · [LMX adapter: image.lm2:57793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57793) · [sokol_shape.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-547) · [LMX adapter: image.lm2:57793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57793)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_10ddf5641d41d16f"></a>
## `sshape_index_buffer_desc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `const: @sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_buffer_desc`.

```c
SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_index_buffer_desc ( const sshape_state_t * state )
```

**Native result:** `sg_buffer_desc`.

**Call shape [`sshape_index_buffer_desc`](../image.lm2#L57751):**

```lm2
image\gpu\sokol\sshape_index_buffer_desc(input_state)
```

**Implementation in header:** [sokol_shape.h:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1461) · [LMX adapter: image.lm2:57746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57746)

Source: [sokol_shape.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-549) · [LMX adapter: image.lm2:57746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57746)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_33b57831e88b8c83"></a>
## `sshape_mat4`

adapter function for filling matrix struct from generic float[16] array

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const: @[]float` | Sixteen matrix elements converted to the shape-library matrix representation. † |

**LMX result type:** `sshape_mat4_t`.

```c
SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4 ( const float m [ 16 ] )
```

**Native result:** `sshape_mat4_t`.

**Call shape [`sshape_mat4`](../image.lm2#L55068):**

```lm2
image\gpu\sokol\sshape_mat4(input_m)
```

**Implementation in header:** [sokol_shape.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-929) · [LMX adapter: image.lm2:55062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55062)

Source: [sokol_shape.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-562) · [LMX adapter: image.lm2:55062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55062) · [sokol_shape.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-563) · [LMX adapter: image.lm2:55062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55062) · [sokol_shape.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-563) · [LMX adapter: image.lm2:55062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55062)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_06a982e736453aa7"></a>
## `sshape_mat4_transpose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const: @[]float` | Sixteen matrix elements converted to the shape-library matrix representation. † |

**LMX result type:** `sshape_mat4_t`.

```c
SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4_transpose ( const float m [ 16 ] )
```

**Native result:** `sshape_mat4_t`.

**Call shape [`sshape_mat4_transpose`](../image.lm2#L55073):**

```lm2
image\gpu\sokol\sshape_mat4_transpose(input_m)
```

**Implementation in header:** [sokol_shape.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-935) · [LMX adapter: image.lm2:55062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55062)

Source: [sokol_shape.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-564) · [LMX adapter: image.lm2:55062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55062) · [sokol_shape.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-564) · [LMX adapter: image.lm2:55062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55062)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_407b8db760dc964e"></a>
## `sshape_normal_vertex_attr_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `const: @sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_normal_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Call shape [`sshape_normal_vertex_attr_state`](../image.lm2#L57770):**

```lm2
image\gpu\sokol\sshape_normal_vertex_attr_state(input_state)
```

**Implementation in header:** [sokol_shape.h:1500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1500) · [LMX adapter: image.lm2:57760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57760)

Source: [sokol_shape.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-552) · [LMX adapter: image.lm2:57760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57760)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_54817bff2d3a6f29"></a>
## `sshape_plane_sizes`

query required vertex- and index-buffer sizes in bytes

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tiles` | `uint32_t` | Subdivision count along a plane or box face. † |
| `vertex_size` | `size_t` | Size of one output vertex record in bytes. † |

**LMX result type:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_plane_sizes ( uint32_t tiles , size_t vertex_size )
```

**Native result:** `sshape_sizes_t`.

**Call shape [`sshape_plane_sizes`](../image.lm2#L56443):**

```lm2
image\gpu\sokol\sshape_plane_sizes(input_tiles input_vertex_size)
```

**Implementation in header:** [sokol_shape.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-950) · [LMX adapter: image.lm2:56429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56429)

Source: [sokol_shape.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-539) · [LMX adapter: image.lm2:56429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56429) · [sokol_shape.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-540) · [LMX adapter: image.lm2:56429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56429) · [sokol_shape.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-540) · [LMX adapter: image.lm2:56429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56429)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_861820bd17512a5b"></a>
## `sshape_position_vertex_attr_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `const: @sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_position_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Call shape [`sshape_position_vertex_attr_state`](../image.lm2#L57775):**

```lm2
image\gpu\sokol\sshape_position_vertex_attr_state(input_state)
```

**Implementation in header:** [sokol_shape.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1492) · [LMX adapter: image.lm2:57760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57760)

Source: [sokol_shape.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-551) · [LMX adapter: image.lm2:57760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57760)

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

**Call shape [`sshape_sphere_sizes`](../image.lm2#L56475):**

```lm2
image\gpu\sokol\sshape_sphere_sizes(input_slices input_stacks input_vertex_size)
```

**Implementation in header:** [sokol_shape.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-972) · [LMX adapter: image.lm2:56460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56460)

Source: [sokol_shape.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-542) · [LMX adapter: image.lm2:56460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56460) · [sokol_shape.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-542) · [LMX adapter: image.lm2:56460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56460)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_02bef11f0222fa28"></a>
## `sshape_texcoord_vertex_attr_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `const: @sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_texcoord_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Call shape [`sshape_texcoord_vertex_attr_state`](../image.lm2#L57780):**

```lm2
image\gpu\sokol\sshape_texcoord_vertex_attr_state(input_state)
```

**Implementation in header:** [sokol_shape.h:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1510) · [LMX adapter: image.lm2:57760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57760)

Source: [sokol_shape.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-553) · [LMX adapter: image.lm2:57760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57760)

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

**Call shape [`sshape_torus_sizes`](../image.lm2#L56456):**

```lm2
image\gpu\sokol\sshape_torus_sizes(input_sides input_rings input_vertex_size)
```

**Implementation in header:** [sokol_shape.h:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-994) · [LMX adapter: image.lm2:56448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56448)

Source: [sokol_shape.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-544) · [LMX adapter: image.lm2:56448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56448) · [sokol_shape.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-544) · [LMX adapter: image.lm2:56448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56448)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a106733f86649417"></a>
## `sshape_vertex_buffer_desc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `const: @sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_buffer_desc`.

```c
SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_vertex_buffer_desc ( const sshape_state_t * state )
```

**Native result:** `sg_buffer_desc`.

**Call shape [`sshape_vertex_buffer_desc`](../image.lm2#L57756):**

```lm2
image\gpu\sokol\sshape_vertex_buffer_desc(input_state)
```

**Implementation in header:** [sokol_shape.h:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1450) · [LMX adapter: image.lm2:57746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57746)

Source: [sokol_shape.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-548) · [LMX adapter: image.lm2:57746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57746)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_021e4618d078fe8c"></a>
## `sshape_vertex_buffer_layout_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `const: @sshape_state_t` | Shape-generation state describing generated vertices and indices. † |

**LMX result type:** `sg_vertex_buffer_layout_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_buffer_layout_state sshape_vertex_buffer_layout_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_buffer_layout_state`.

**Call shape [`sshape_vertex_buffer_layout_state`](../image.lm2#L57789):**

```lm2
image\gpu\sokol\sshape_vertex_buffer_layout_state(input_state)
```

**Implementation in header:** [sokol_shape.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-1485) · [LMX adapter: image.lm2:57784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57784)

Source: [sokol_shape.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-550) · [LMX adapter: image.lm2:57784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57784)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a85b158b48f1748e"></a>
## `sshape_vertex_size`

compute size of vertex given optional components

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `components` | `const: @sshape_optional_components_t` | Optional vertex components to include in each generated vertex record. † |

**LMX result type:** `size_t`.

```c
SOKOL_SHAPE_API_DECL size_t sshape_vertex_size ( const sshape_optional_components_t * components )
```

**Native result:** `size_t`.

**Call shape [`sshape_vertex_size`](../image.lm2#L57741):**

```lm2
image\gpu\sokol\sshape_vertex_size(input_components)
```

<a id="worked-capi_a85b158b48f1748e"></a>
**LMX example · `sshape_vertex_size`**

Compare the result of `sshape_vertex_size` with a threshold of 16, including the boundary.

```lm2
size_t: measured := image\gpu\sokol\sshape_vertex_size(components)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [sokol_shape.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-945) · [LMX adapter: image.lm2:57734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57734)

Source: [sokol_shape.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-536) · [LMX adapter: image.lm2:57734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57734) · [sokol_shape.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-537) · [LMX adapter: image.lm2:57734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57734) · [sokol_shape.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=en#line-537) · [LMX adapter: image.lm2:57734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57734)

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

**Call shape [`stm_diff`](../image.lm2#L60135):**

```lm2
image\gpu\sokol\stm_diff(input_new_ticks input_old_ticks)
```

**Implementation in header:** [sokol_time.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-250) · [LMX adapter: image.lm2:60129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60129)

Source: [sokol_time.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-130) · [LMX adapter: image.lm2:60129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60129) · [sokol_time.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-130) · [LMX adapter: image.lm2:60129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60129)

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

**Call shape [`stm_laptime`](../image.lm2#L57809):**

```lm2
image\gpu\sokol\stm_laptime(input_last_time)
```

**Implementation in header:** [sokol_time.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-263) · [LMX adapter: image.lm2:57804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57804)

Source: [sokol_time.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-132) · [LMX adapter: image.lm2:57804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57804) · [sokol_time.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-132) · [LMX adapter: image.lm2:57804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57804)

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

**Call shape [`stm_ms`](../image.lm2#L60153):**

```lm2
image\gpu\sokol\stm_ms(input_ticks)
```

**Implementation in header:** [sokol_time.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-307) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148)

Source: [sokol_time.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-135) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148) · [sokol_time.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-135) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148)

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

**Call shape [`stm_now`](../image.lm2#L57108):**

```lm2
image\gpu\sokol\stm_now()
```

**Implementation in header:** [sokol_time.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-229) · [LMX adapter: image.lm2:57097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57097)

Source: [sokol_time.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-129) · [LMX adapter: image.lm2:57097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57097)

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

**Call shape [`stm_ns`](../image.lm2#L60158):**

```lm2
image\gpu\sokol\stm_ns(input_ticks)
```

**Implementation in header:** [sokol_time.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-315) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148)

Source: [sokol_time.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-137) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148) · [sokol_time.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-137) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148)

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

**Call shape [`stm_round_to_common_refresh_rate`](../image.lm2#L60125):**

```lm2
image\gpu\sokol\stm_round_to_common_refresh_rate(input_frame_ticks)
```

<a id="worked-capi_9f09852af8c33a50"></a>
**LMX example · `stm_round_to_common_refresh_rate`**

Compare the result of `stm_round_to_common_refresh_rate` with a threshold of 16, including the boundary.

```lm2
uint64_t: measured := image\gpu\sokol\stm_round_to_common_refresh_rate(frame_ticks)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [sokol_time.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-289) · [LMX adapter: image.lm2:60120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60120)

Source: [sokol_time.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-133) · [LMX adapter: image.lm2:60120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60120) · [sokol_time.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-133) · [LMX adapter: image.lm2:60120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60120)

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

**Call shape [`stm_sec`](../image.lm2#L60163):**

```lm2
image\gpu\sokol\stm_sec(input_ticks)
```

**Implementation in header:** [sokol_time.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-303) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148)

Source: [sokol_time.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-134) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148) · [sokol_time.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-134) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b78c514d2e08d6aa"></a>
## `stm_setup`

### Arguments

No arguments.

```c
SOKOL_TIME_API_DECL void stm_setup ( void )
```

**Native result:** `void`.

**Call shape [`stm_setup`](../image.lm2#L57343):**

```lm2
image\gpu\sokol\stm_setup()
```

**Implementation in header:** [sokol_time.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-211) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

Source: [sokol_time.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-128) · [LMX adapter: image.lm2:57111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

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

**Call shape [`stm_since`](../image.lm2#L60144):**

```lm2
image\gpu\sokol\stm_since(input_start_ticks)
```

**Implementation in header:** [sokol_time.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-259) · [LMX adapter: image.lm2:60139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60139)

Source: [sokol_time.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-131) · [LMX adapter: image.lm2:60139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60139) · [sokol_time.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-131) · [LMX adapter: image.lm2:60139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60139)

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

**Call shape [`stm_us`](../image.lm2#L60168):**

```lm2
image\gpu\sokol\stm_us(input_ticks)
```

**Implementation in header:** [sokol_time.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-311) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148)

Source: [sokol_time.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-136) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148) · [sokol_time.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=en#line-136) · [LMX adapter: image.lm2:60148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-60148)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)
