# Sokol — lmx_sokol_backend.h … sokol/sokol_log.h

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

<a id="library-graphics-sokol"></a>
## Sokol

Sokol is a collection of independent single-header utilities; this example selects sokol_args without creating a graphics context.

[Library help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) · [Operation catalog](../../docs/core_catalog/catalog/graphics_sokol.lmx)

### Example

Count the two supplied key/value arguments alpha=1 and beta=2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_sokol\capi_e48bd3f1f2923583(request := activeRequest)
```

Conditions of this example:

- Build and admit SOKOL\_ARGS\_IMPL, initialize one isolated sargs instance with argc=3 and argv=\["lmx-test","alpha=1","beta=2"\], then shut it down after the call.
- For this exact count use a native host, or a web fixture with an empty URL query; additional URL arguments change the result.

The example check expects: `2`.

[Example, result check and source references](../../docs/core_catalog/bindings/graphics_sokol.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `lmx_sokol_backend.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\gpu\lmx_sokol_compiled_backend`](../../third_party/lmx_c99_compact/extensions/graphics/include/lmx_sokol_backend.h#L9) | `sg_backend lmx_sokol_compiled_backend ( void )` |

#### `sokol/sokol_app.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\gpu\sapp_acquire_swapchain`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2201) | `SOKOL_APP_API_DECL sapp_swapchain sapp_acquire_swapchain ( void )` |
| [`image\gpu\sapp_android_get_native_activity`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2317) | `SOKOL_APP_API_DECL const void * sapp_android_get_native_activity ( void )` |
| [`image\gpu\sapp_android_get_native_window`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2319) | `SOKOL_APP_API_DECL const void * sapp_android_get_native_window ( void )` |
| [`image\gpu\sapp_bind_mouse_cursor_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2244) | `SOKOL_APP_API_DECL sapp_mouse_cursor sapp_bind_mouse_cursor_image ( sapp_mouse_cursor cursor , const sapp_image_desc * desc )` |
| [`image\gpu\sapp_cancel_quit`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2254) | `SOKOL_APP_API_DECL void sapp_cancel_quit ( void )` |
| [`image\gpu\sapp_color_format`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2214) | `SOKOL_APP_API_DECL sapp_pixel_format sapp_color_format ( void )` |
| [`image\gpu\sapp_consume_event`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2258) | `SOKOL_APP_API_DECL void sapp_consume_event ( void )` |
| [`image\gpu\sapp_d3d11_get_swap_chain`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2299) | `SOKOL_APP_API_DECL const void * sapp_d3d11_get_swap_chain ( void )` |
| [`image\gpu\sapp_depth_format`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2216) | `SOKOL_APP_API_DECL sapp_pixel_format sapp_depth_format ( void )` |
| [`image\gpu\sapp_dpi_scale`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2222) | `SOKOL_APP_API_DECL float sapp_dpi_scale ( void )` |
| [`image\gpu\sapp_egl_get_context`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2284) | `SOKOL_APP_API_DECL const void * sapp_egl_get_context ( void )` |
| [`image\gpu\sapp_egl_get_display`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2282) | `SOKOL_APP_API_DECL const void * sapp_egl_get_display ( void )` |
| [`image\gpu\sapp_frame_count`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2260) | `SOKOL_APP_API_DECL uint64_t sapp_frame_count ( void )` |
| [`image\gpu\sapp_frame_duration`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2262) | `SOKOL_APP_API_DECL double sapp_frame_duration ( void )` |
| [`image\gpu\sapp_frame_duration_unfiltered`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2264) | `SOKOL_APP_API_DECL double sapp_frame_duration_unfiltered ( void )` |
| [`image\gpu\sapp_get_clipboard_string`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2268) | `SOKOL_APP_API_DECL const char * sapp_get_clipboard_string ( void )` |
| [`image\gpu\sapp_get_dropped_file_path`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2276) | `SOKOL_APP_API_DECL const char * sapp_get_dropped_file_path ( int index )` |
| [`image\gpu\sapp_get_environment`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2199) | `SOKOL_APP_API_DECL sapp_environment sapp_get_environment ( void )` |
| [`image\gpu\sapp_get_mouse_cursor`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2242) | `SOKOL_APP_API_DECL sapp_mouse_cursor sapp_get_mouse_cursor ( void )` |
| [`image\gpu\sapp_get_num_dropped_files`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2274) | `SOKOL_APP_API_DECL int sapp_get_num_dropped_files ( void )` |
| [`image\gpu\sapp_gl_get_major_version`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2305) | `SOKOL_APP_API_DECL int sapp_gl_get_major_version ( void )` |
| [`image\gpu\sapp_gl_get_minor_version`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2307) | `SOKOL_APP_API_DECL int sapp_gl_get_minor_version ( void )` |
| [`image\gpu\sapp_gl_is_gles`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2309) | `SOKOL_APP_API_DECL bool sapp_gl_is_gles ( void )` |
| [`image\gpu\sapp_height`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2210) | `SOKOL_APP_API_DECL int sapp_height ( void )` |
| [`image\gpu\sapp_heightf`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2212) | `SOKOL_APP_API_DECL float sapp_heightf ( void )` |
| [`image\gpu\sapp_high_dpi`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2220) | `SOKOL_APP_API_DECL bool sapp_high_dpi ( void )` |
| [`image\gpu\sapp_html5_ask_leave_site`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2287) | `SOKOL_APP_API_DECL void sapp_html5_ask_leave_site ( bool ask )` |
| [`image\gpu\sapp_html5_fetch_dropped_file`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2291) | `SOKOL_APP_API_DECL void sapp_html5_fetch_dropped_file ( const sapp_html5_fetch_request * request )` |
| [`image\gpu\sapp_html5_get_dropped_file_size`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2289) | `SOKOL_APP_API_DECL uint32_t sapp_html5_get_dropped_file_size ( int index )` |
| [`image\gpu\sapp_ios_get_window`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2296) | `SOKOL_APP_API_DECL const void * sapp_ios_get_window ( void )` |
| [`image\gpu\sapp_is_fullscreen`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2228) | `SOKOL_APP_API_DECL bool sapp_is_fullscreen ( void )` |
| [`image\gpu\sapp_isvalid`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2204) | `SOKOL_APP_API_DECL bool sapp_isvalid ( void )` |
| [`image\gpu\sapp_keyboard_shown`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2226) | `SOKOL_APP_API_DECL bool sapp_keyboard_shown ( void )` |
| [`image\gpu\sapp_lock_mouse`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2236) | `SOKOL_APP_API_DECL void sapp_lock_mouse ( bool lock )` |
| [`image\gpu\sapp_macos_get_window`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2294) | `SOKOL_APP_API_DECL const void * sapp_macos_get_window ( void )` |
| [`image\gpu\sapp_mouse_locked`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2238) | `SOKOL_APP_API_DECL bool sapp_mouse_locked ( void )` |
| [`image\gpu\sapp_mouse_shown`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2234) | `SOKOL_APP_API_DECL bool sapp_mouse_shown ( void )` |
| [`image\gpu\sapp_query_desc`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2250) | `SOKOL_APP_API_DECL sapp_desc sapp_query_desc ( void )` |
| [`image\gpu\sapp_quit`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2256) | `SOKOL_APP_API_DECL void sapp_quit ( void )` |
| [`image\gpu\sapp_request_quit`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2252) | `SOKOL_APP_API_DECL void sapp_request_quit ( void )` |
| [`image\gpu\sapp_run`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2279) | `SOKOL_APP_API_DECL void sapp_run ( const sapp_desc * desc )` |
| [`image\gpu\sapp_sample_count`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2218) | `SOKOL_APP_API_DECL int sapp_sample_count ( void )` |
| [`image\gpu\sapp_set_clipboard_string`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2266) | `SOKOL_APP_API_DECL void sapp_set_clipboard_string ( const char * str )` |
| [`image\gpu\sapp_set_icon`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2272) | `SOKOL_APP_API_DECL void sapp_set_icon ( const sapp_icon_desc * icon_desc )` |
| [`image\gpu\sapp_set_mouse_cursor`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2240) | `SOKOL_APP_API_DECL void sapp_set_mouse_cursor ( sapp_mouse_cursor cursor )` |
| [`image\gpu\sapp_set_window_title`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2270) | `SOKOL_APP_API_DECL void sapp_set_window_title ( const char * str )` |
| [`image\gpu\sapp_show_keyboard`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2224) | `SOKOL_APP_API_DECL void sapp_show_keyboard ( bool show )` |
| [`image\gpu\sapp_show_mouse`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2232) | `SOKOL_APP_API_DECL void sapp_show_mouse ( bool show )` |
| [`image\gpu\sapp_toggle_fullscreen`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2230) | `SOKOL_APP_API_DECL void sapp_toggle_fullscreen ( void )` |
| [`image\gpu\sapp_unbind_mouse_cursor_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2246) | `SOKOL_APP_API_DECL void sapp_unbind_mouse_cursor_image ( sapp_mouse_cursor cursor )` |
| [`image\gpu\sapp_userdata`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2248) | `SOKOL_APP_API_DECL void * sapp_userdata ( void )` |
| [`image\gpu\sapp_width`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2206) | `SOKOL_APP_API_DECL int sapp_width ( void )` |
| [`image\gpu\sapp_widthf`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2208) | `SOKOL_APP_API_DECL float sapp_widthf ( void )` |
| [`image\gpu\sapp_win32_get_hwnd`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2302) | `SOKOL_APP_API_DECL const void * sapp_win32_get_hwnd ( void )` |
| [`image\gpu\sapp_x11_get_display`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2314) | `SOKOL_APP_API_DECL const void * sapp_x11_get_display ( void )` |
| [`image\gpu\sapp_x11_get_window`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2312) | `SOKOL_APP_API_DECL const void * sapp_x11_get_window ( void )` |
| [`image\gpu\sokol_main`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2196) | `extern sapp_desc sokol_main ( int argc , char * argv [ ] )` |

#### `sokol/sokol_args.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\gpu\sargs_boolean`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L351) | `SOKOL_ARGS_API_DECL bool sargs_boolean ( const char * key )` |
| [`image\gpu\sargs_equals`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L349) | `SOKOL_ARGS_API_DECL bool sargs_equals ( const char * key , const char * val )` |
| [`image\gpu\sargs_exists`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L343) | `SOKOL_ARGS_API_DECL bool sargs_exists ( const char * key )` |
| [`image\gpu\sargs_find`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L353) | `SOKOL_ARGS_API_DECL int sargs_find ( const char * key )` |
| [`image\gpu\sargs_isvalid`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L341) | `SOKOL_ARGS_API_DECL bool sargs_isvalid ( void )` |
| [`image\gpu\sargs_key_at`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L357) | `SOKOL_ARGS_API_DECL const char * sargs_key_at ( int index )` |
| [`image\gpu\sargs_num_args`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L355) | `SOKOL_ARGS_API_DECL int sargs_num_args ( void )` |
| [`image\gpu\sargs_setup`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L337) | `SOKOL_ARGS_API_DECL void sargs_setup ( const sargs_desc * desc )` |
| [`image\gpu\sargs_shutdown`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L339) | `SOKOL_ARGS_API_DECL void sargs_shutdown ( void )` |
| [`image\gpu\sargs_value`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L345) | `SOKOL_ARGS_API_DECL const char * sargs_value ( const char * key )` |
| [`image\gpu\sargs_value_at`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L359) | `SOKOL_ARGS_API_DECL const char * sargs_value_at ( int index )` |
| [`image\gpu\sargs_value_def`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L347) | `SOKOL_ARGS_API_DECL const char * sargs_value_def ( const char * key , const char * def )` |

#### `sokol/sokol_fetch.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\gpu\sfetch_bind_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1106) | `SOKOL_FETCH_API_DECL void sfetch_bind_buffer ( sfetch_handle_t h , sfetch_range_t buffer )` |
| [`image\gpu\sfetch_cancel`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1110) | `SOKOL_FETCH_API_DECL void sfetch_cancel ( sfetch_handle_t h )` |
| [`image\gpu\sfetch_continue`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1114) | `SOKOL_FETCH_API_DECL void sfetch_continue ( sfetch_handle_t h )` |
| [`image\gpu\sfetch_desc`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1092) | `SOKOL_FETCH_API_DECL sfetch_desc_t sfetch_desc ( void )` |
| [`image\gpu\sfetch_dowork`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1103) | `SOKOL_FETCH_API_DECL void sfetch_dowork ( void )` |
| [`image\gpu\sfetch_handle_valid`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1101) | `SOKOL_FETCH_API_DECL bool sfetch_handle_valid ( sfetch_handle_t h )` |
| [`image\gpu\sfetch_max_path`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1096) | `SOKOL_FETCH_API_DECL int sfetch_max_path ( void )` |
| [`image\gpu\sfetch_max_userdata_bytes`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1094) | `SOKOL_FETCH_API_DECL int sfetch_max_userdata_bytes ( void )` |
| [`image\gpu\sfetch_pause`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1112) | `SOKOL_FETCH_API_DECL void sfetch_pause ( sfetch_handle_t h )` |
| [`image\gpu\sfetch_send`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1099) | `SOKOL_FETCH_API_DECL sfetch_handle_t sfetch_send ( const sfetch_request_t * request )` |
| [`image\gpu\sfetch_setup`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1086) | `SOKOL_FETCH_API_DECL void sfetch_setup ( const sfetch_desc_t * desc )` |
| [`image\gpu\sfetch_shutdown`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1088) | `SOKOL_FETCH_API_DECL void sfetch_shutdown ( void )` |
| [`image\gpu\sfetch_unbind_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1108) | `SOKOL_FETCH_API_DECL void * sfetch_unbind_buffer ( sfetch_handle_t h )` |
| [`image\gpu\sfetch_valid`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1090) | `SOKOL_FETCH_API_DECL bool sfetch_valid ( void )` |

#### `sokol/sokol_gfx.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\gpu\sg_add_commit_listener`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6293) | `SOKOL_GFX_API_DECL bool sg_add_commit_listener ( sg_commit_listener listener )` |
| [`image\gpu\sg_alloc_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6391) | `SOKOL_GFX_API_DECL sg_buffer sg_alloc_buffer ( void )` |
| [`image\gpu\sg_alloc_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6392) | `SOKOL_GFX_API_DECL sg_image sg_alloc_image ( void )` |
| [`image\gpu\sg_alloc_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6395) | `SOKOL_GFX_API_DECL sg_pipeline sg_alloc_pipeline ( void )` |
| [`image\gpu\sg_alloc_sampler`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6393) | `SOKOL_GFX_API_DECL sg_sampler sg_alloc_sampler ( void )` |
| [`image\gpu\sg_alloc_shader`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6394) | `SOKOL_GFX_API_DECL sg_shader sg_alloc_shader ( void )` |
| [`image\gpu\sg_alloc_view`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6396) | `SOKOL_GFX_API_DECL sg_view sg_alloc_view ( void )` |
| [`image\gpu\sg_apply_bindings`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6317) | `SOKOL_GFX_API_DECL void sg_apply_bindings ( const sg_bindings * bindings )` |
| [`image\gpu\sg_apply_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6316) | `SOKOL_GFX_API_DECL void sg_apply_pipeline ( sg_pipeline pip )` |
| [`image\gpu\sg_apply_scissor_rect`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6314) | `SOKOL_GFX_API_DECL void sg_apply_scissor_rect ( int x , int y , int width , int height , bool origin_top_left )` |
| [`image\gpu\sg_apply_scissor_rectf`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6315) | `SOKOL_GFX_API_DECL void sg_apply_scissor_rectf ( float x , float y , float width , float height , bool origin_top_left )` |
| [`image\gpu\sg_apply_uniforms`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6318) | `SOKOL_GFX_API_DECL void sg_apply_uniforms ( int ub_slot , const sg_range * data )` |
| [`image\gpu\sg_apply_viewport`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6312) | `SOKOL_GFX_API_DECL void sg_apply_viewport ( int x , int y , int width , int height , bool origin_top_left )` |
| [`image\gpu\sg_apply_viewportf`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6313) | `SOKOL_GFX_API_DECL void sg_apply_viewportf ( float x , float y , float width , float height , bool origin_top_left )` |
| [`image\gpu\sg_begin_pass`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6311) | `SOKOL_GFX_API_DECL void sg_begin_pass ( const sg_pass * pass )` |
| [`image\gpu\sg_commit`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6325) | `SOKOL_GFX_API_DECL void sg_commit ( void )` |
| [`image\gpu\sg_copy_buffer_to_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6334) | `SOKOL_GFX_API_DECL void sg_copy_buffer_to_buffer ( const sg_copy_buffer_to_buffer_desc * desc )` |
| [`image\gpu\sg_copy_buffer_to_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6335) | `SOKOL_GFX_API_DECL void sg_copy_buffer_to_image ( const sg_copy_buffer_to_image_desc * desc )` |
| [`image\gpu\sg_copy_image_to_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6336) | `SOKOL_GFX_API_DECL void sg_copy_image_to_image ( const sg_copy_image_to_image_desc * desc )` |
| [`image\gpu\sg_d3d11_device`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6547) | `SOKOL_GFX_API_DECL const void * sg_d3d11_device ( void )` |
| [`image\gpu\sg_d3d11_device_context`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6549) | `SOKOL_GFX_API_DECL const void * sg_d3d11_device_context ( void )` |
| [`image\gpu\sg_d3d11_query_buffer_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6551) | `SOKOL_GFX_API_DECL sg_d3d11_buffer_info sg_d3d11_query_buffer_info ( sg_buffer buf )` |
| [`image\gpu\sg_d3d11_query_image_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6553) | `SOKOL_GFX_API_DECL sg_d3d11_image_info sg_d3d11_query_image_info ( sg_image img )` |
| [`image\gpu\sg_d3d11_query_pipeline_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6559) | `SOKOL_GFX_API_DECL sg_d3d11_pipeline_info sg_d3d11_query_pipeline_info ( sg_pipeline pip )` |
| [`image\gpu\sg_d3d11_query_sampler_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6555) | `SOKOL_GFX_API_DECL sg_d3d11_sampler_info sg_d3d11_query_sampler_info ( sg_sampler smp )` |
| [`image\gpu\sg_d3d11_query_shader_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6557) | `SOKOL_GFX_API_DECL sg_d3d11_shader_info sg_d3d11_query_shader_info ( sg_shader shd )` |
| [`image\gpu\sg_d3d11_query_view_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6561) | `SOKOL_GFX_API_DECL sg_d3d11_view_info sg_d3d11_query_view_info ( sg_view view )` |
| [`image\gpu\sg_dealloc_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6397) | `SOKOL_GFX_API_DECL void sg_dealloc_buffer ( sg_buffer buf )` |
| [`image\gpu\sg_dealloc_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6398) | `SOKOL_GFX_API_DECL void sg_dealloc_image ( sg_image img )` |
| [`image\gpu\sg_dealloc_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6401) | `SOKOL_GFX_API_DECL void sg_dealloc_pipeline ( sg_pipeline pip )` |
| [`image\gpu\sg_dealloc_sampler`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6399) | `SOKOL_GFX_API_DECL void sg_dealloc_sampler ( sg_sampler smp )` |
| [`image\gpu\sg_dealloc_shader`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6400) | `SOKOL_GFX_API_DECL void sg_dealloc_shader ( sg_shader shd )` |
| [`image\gpu\sg_dealloc_view`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6402) | `SOKOL_GFX_API_DECL void sg_dealloc_view ( sg_view view )` |
| [`image\gpu\sg_destroy_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6303) | `SOKOL_GFX_API_DECL void sg_destroy_buffer ( sg_buffer buf )` |
| [`image\gpu\sg_destroy_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6304) | `SOKOL_GFX_API_DECL void sg_destroy_image ( sg_image img )` |
| [`image\gpu\sg_destroy_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6307) | `SOKOL_GFX_API_DECL void sg_destroy_pipeline ( sg_pipeline pip )` |
| [`image\gpu\sg_destroy_sampler`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6305) | `SOKOL_GFX_API_DECL void sg_destroy_sampler ( sg_sampler smp )` |
| [`image\gpu\sg_destroy_shader`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6306) | `SOKOL_GFX_API_DECL void sg_destroy_shader ( sg_shader shd )` |
| [`image\gpu\sg_destroy_view`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6308) | `SOKOL_GFX_API_DECL void sg_destroy_view ( sg_view view )` |
| [`image\gpu\sg_disable_stats`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6424) | `SOKOL_GFX_API_DECL void sg_disable_stats ( void )` |
| [`image\gpu\sg_dispatch`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6322) | `SOKOL_GFX_API_DECL void sg_dispatch ( int num_groups_x , int num_groups_y , int num_groups_z )` |
| [`image\gpu\sg_dispatch_indirect`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6323) | `SOKOL_GFX_API_DECL void sg_dispatch_indirect ( sg_buffer buf , int offset )` |
| [`image\gpu\sg_draw`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6319) | `SOKOL_GFX_API_DECL void sg_draw ( int base_element , int num_elements , int num_instances )` |
| [`image\gpu\sg_draw_ex`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6320) | `SOKOL_GFX_API_DECL void sg_draw_ex ( int base_element , int num_elements , int num_instances , int base_vertex , int base_instance )` |
| [`image\gpu\sg_draw_indirect`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6321) | `SOKOL_GFX_API_DECL void sg_draw_indirect ( sg_buffer buf , int offset )` |
| [`image\gpu\sg_enable_stats`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6423) | `SOKOL_GFX_API_DECL void sg_enable_stats ( void )` |
| [`image\gpu\sg_end_pass`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6324) | `SOKOL_GFX_API_DECL void sg_end_pass ( void )` |
| [`image\gpu\sg_fail_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6415) | `SOKOL_GFX_API_DECL void sg_fail_buffer ( sg_buffer buf )` |
| [`image\gpu\sg_fail_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6416) | `SOKOL_GFX_API_DECL void sg_fail_image ( sg_image img )` |
| [`image\gpu\sg_fail_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6419) | `SOKOL_GFX_API_DECL void sg_fail_pipeline ( sg_pipeline pip )` |
| [`image\gpu\sg_fail_sampler`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6417) | `SOKOL_GFX_API_DECL void sg_fail_sampler ( sg_sampler smp )` |
| [`image\gpu\sg_fail_shader`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6418) | `SOKOL_GFX_API_DECL void sg_fail_shader ( sg_shader shd )` |
| [`image\gpu\sg_fail_view`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6420) | `SOKOL_GFX_API_DECL void sg_fail_view ( sg_view view )` |
| [`image\gpu\sg_gl_query_buffer_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6606) | `SOKOL_GFX_API_DECL sg_gl_buffer_info sg_gl_query_buffer_info ( sg_buffer buf )` |
| [`image\gpu\sg_gl_query_image_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6608) | `SOKOL_GFX_API_DECL sg_gl_image_info sg_gl_query_image_info ( sg_image img )` |
| [`image\gpu\sg_gl_query_sampler_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6610) | `SOKOL_GFX_API_DECL sg_gl_sampler_info sg_gl_query_sampler_info ( sg_sampler smp )` |
| [`image\gpu\sg_gl_query_shader_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6612) | `SOKOL_GFX_API_DECL sg_gl_shader_info sg_gl_query_shader_info ( sg_shader shd )` |
| [`image\gpu\sg_gl_query_view_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6614) | `SOKOL_GFX_API_DECL sg_gl_view_info sg_gl_query_view_info ( sg_view view )` |
| [`image\gpu\sg_init_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6403) | `SOKOL_GFX_API_DECL void sg_init_buffer ( sg_buffer buf , const sg_buffer_desc * desc )` |
| [`image\gpu\sg_init_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6404) | `SOKOL_GFX_API_DECL void sg_init_image ( sg_image img , const sg_image_desc * desc )` |
| [`image\gpu\sg_init_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6407) | `SOKOL_GFX_API_DECL void sg_init_pipeline ( sg_pipeline pip , const sg_pipeline_desc * desc )` |
| [`image\gpu\sg_init_sampler`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6405) | `SOKOL_GFX_API_DECL void sg_init_sampler ( sg_sampler smg , const sg_sampler_desc * desc )` |
| [`image\gpu\sg_init_shader`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6406) | `SOKOL_GFX_API_DECL void sg_init_shader ( sg_shader shd , const sg_shader_desc * desc )` |
| [`image\gpu\sg_init_view`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6408) | `SOKOL_GFX_API_DECL void sg_init_view ( sg_view view , const sg_view_desc * desc )` |
| [`image\gpu\sg_install_trace_hooks`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6290) | `SOKOL_GFX_API_DECL sg_trace_hooks sg_install_trace_hooks ( const sg_trace_hooks * trace_hooks )` |
| [`image\gpu\sg_isvalid`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6288) | `SOKOL_GFX_API_DECL bool sg_isvalid ( void )` |
| [`image\gpu\sg_make_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6297) | `SOKOL_GFX_API_DECL sg_buffer sg_make_buffer ( const sg_buffer_desc * desc )` |
| [`image\gpu\sg_make_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6298) | `SOKOL_GFX_API_DECL sg_image sg_make_image ( const sg_image_desc * desc )` |
| [`image\gpu\sg_make_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6301) | `SOKOL_GFX_API_DECL sg_pipeline sg_make_pipeline ( const sg_pipeline_desc * desc )` |
| [`image\gpu\sg_make_sampler`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6299) | `SOKOL_GFX_API_DECL sg_sampler sg_make_sampler ( const sg_sampler_desc * desc )` |
| [`image\gpu\sg_make_shader`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6300) | `SOKOL_GFX_API_DECL sg_shader sg_make_shader ( const sg_shader_desc * desc )` |
| [`image\gpu\sg_make_view`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6302) | `SOKOL_GFX_API_DECL sg_view sg_make_view ( const sg_view_desc * desc )` |
| [`image\gpu\sg_mtl_command_queue`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6570) | `SOKOL_GFX_API_DECL const void * sg_mtl_command_queue ( void )` |
| [`image\gpu\sg_mtl_compute_command_encoder`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6568) | `SOKOL_GFX_API_DECL const void * sg_mtl_compute_command_encoder ( void )` |
| [`image\gpu\sg_mtl_device`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6564) | `SOKOL_GFX_API_DECL const void * sg_mtl_device ( void )` |
| [`image\gpu\sg_mtl_query_buffer_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6572) | `SOKOL_GFX_API_DECL sg_mtl_buffer_info sg_mtl_query_buffer_info ( sg_buffer buf )` |
| [`image\gpu\sg_mtl_query_image_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6574) | `SOKOL_GFX_API_DECL sg_mtl_image_info sg_mtl_query_image_info ( sg_image img )` |
| [`image\gpu\sg_mtl_query_pipeline_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6580) | `SOKOL_GFX_API_DECL sg_mtl_pipeline_info sg_mtl_query_pipeline_info ( sg_pipeline pip )` |
| [`image\gpu\sg_mtl_query_sampler_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6576) | `SOKOL_GFX_API_DECL sg_mtl_sampler_info sg_mtl_query_sampler_info ( sg_sampler smp )` |
| [`image\gpu\sg_mtl_query_shader_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6578) | `SOKOL_GFX_API_DECL sg_mtl_shader_info sg_mtl_query_shader_info ( sg_shader shd )` |
| [`image\gpu\sg_mtl_render_command_encoder`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6566) | `SOKOL_GFX_API_DECL const void * sg_mtl_render_command_encoder ( void )` |
| [`image\gpu\sg_pop_debug_group`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6292) | `SOKOL_GFX_API_DECL void sg_pop_debug_group ( void )` |
| [`image\gpu\sg_push_debug_group`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6291) | `SOKOL_GFX_API_DECL void sg_push_debug_group ( const char * name )` |
| [`image\gpu\sg_query_backend`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6340) | `SOKOL_GFX_API_DECL sg_backend sg_query_backend ( void )` |
| [`image\gpu\sg_query_buffer_defaults`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6369) | `SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_defaults ( const sg_buffer_desc * desc )` |
| [`image\gpu\sg_query_buffer_desc`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6362) | `SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_desc ( sg_buffer buf )` |
| [`image\gpu\sg_query_buffer_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6355) | `SOKOL_GFX_API_DECL sg_buffer_info sg_query_buffer_info ( sg_buffer buf )` |
| [`image\gpu\sg_query_buffer_size`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6376) | `SOKOL_GFX_API_DECL size_t sg_query_buffer_size ( sg_buffer buf )` |
| [`image\gpu\sg_query_buffer_state`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6348) | `SOKOL_GFX_API_DECL sg_resource_state sg_query_buffer_state ( sg_buffer buf )` |
| [`image\gpu\sg_query_buffer_usage`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6377) | `SOKOL_GFX_API_DECL sg_buffer_usage sg_query_buffer_usage ( sg_buffer buf )` |
| [`image\gpu\sg_query_desc`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6339) | `SOKOL_GFX_API_DECL sg_desc sg_query_desc ( void )` |
| [`image\gpu\sg_query_features`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6341) | `SOKOL_GFX_API_DECL sg_features sg_query_features ( void )` |
| [`image\gpu\sg_query_image_defaults`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6370) | `SOKOL_GFX_API_DECL sg_image_desc sg_query_image_defaults ( const sg_image_desc * desc )` |
| [`image\gpu\sg_query_image_desc`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6363) | `SOKOL_GFX_API_DECL sg_image_desc sg_query_image_desc ( sg_image img )` |
| [`image\gpu\sg_query_image_height`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6380) | `SOKOL_GFX_API_DECL int sg_query_image_height ( sg_image img )` |
| [`image\gpu\sg_query_image_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6356) | `SOKOL_GFX_API_DECL sg_image_info sg_query_image_info ( sg_image img )` |
| [`image\gpu\sg_query_image_num_mipmaps`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6382) | `SOKOL_GFX_API_DECL int sg_query_image_num_mipmaps ( sg_image img )` |
| [`image\gpu\sg_query_image_num_slices`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6381) | `SOKOL_GFX_API_DECL int sg_query_image_num_slices ( sg_image img )` |
| [`image\gpu\sg_query_image_pixelformat`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6383) | `SOKOL_GFX_API_DECL sg_pixel_format sg_query_image_pixelformat ( sg_image img )` |
| [`image\gpu\sg_query_image_sample_count`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6385) | `SOKOL_GFX_API_DECL int sg_query_image_sample_count ( sg_image img )` |
| [`image\gpu\sg_query_image_state`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6349) | `SOKOL_GFX_API_DECL sg_resource_state sg_query_image_state ( sg_image img )` |
| [`image\gpu\sg_query_image_type`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6378) | `SOKOL_GFX_API_DECL sg_image_type sg_query_image_type ( sg_image img )` |
| [`image\gpu\sg_query_image_usage`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6384) | `SOKOL_GFX_API_DECL sg_image_usage sg_query_image_usage ( sg_image img )` |
| [`image\gpu\sg_query_image_width`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6379) | `SOKOL_GFX_API_DECL int sg_query_image_width ( sg_image img )` |
| [`image\gpu\sg_query_limits`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6342) | `SOKOL_GFX_API_DECL sg_limits sg_query_limits ( void )` |
| [`image\gpu\sg_query_pass_state`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6346) | `SOKOL_GFX_API_DECL sg_pass_state sg_query_pass_state ( void )` |
| [`image\gpu\sg_query_pipeline_defaults`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6373) | `SOKOL_GFX_API_DECL sg_pipeline_desc sg_query_pipeline_defaults ( const sg_pipeline_desc * desc )` |
| [`image\gpu\sg_query_pipeline_desc`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6366) | `SOKOL_GFX_API_DECL sg_pipeline_desc sg_query_pipeline_desc ( sg_pipeline pip )` |
| [`image\gpu\sg_query_pipeline_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6359) | `SOKOL_GFX_API_DECL sg_pipeline_info sg_query_pipeline_info ( sg_pipeline pip )` |
| [`image\gpu\sg_query_pipeline_state`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6352) | `SOKOL_GFX_API_DECL sg_resource_state sg_query_pipeline_state ( sg_pipeline pip )` |
| [`image\gpu\sg_query_pixelformat`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6343) | `SOKOL_GFX_API_DECL sg_pixelformat_info sg_query_pixelformat ( sg_pixel_format fmt )` |
| [`image\gpu\sg_query_row_pitch`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6344) | `SOKOL_GFX_API_DECL int sg_query_row_pitch ( sg_pixel_format fmt , int width , int row_align_bytes )` |
| [`image\gpu\sg_query_sampler_defaults`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6371) | `SOKOL_GFX_API_DECL sg_sampler_desc sg_query_sampler_defaults ( const sg_sampler_desc * desc )` |
| [`image\gpu\sg_query_sampler_desc`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6364) | `SOKOL_GFX_API_DECL sg_sampler_desc sg_query_sampler_desc ( sg_sampler smp )` |
| [`image\gpu\sg_query_sampler_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6357) | `SOKOL_GFX_API_DECL sg_sampler_info sg_query_sampler_info ( sg_sampler smp )` |
| [`image\gpu\sg_query_sampler_state`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6350) | `SOKOL_GFX_API_DECL sg_resource_state sg_query_sampler_state ( sg_sampler smp )` |
| [`image\gpu\sg_query_shader_defaults`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6372) | `SOKOL_GFX_API_DECL sg_shader_desc sg_query_shader_defaults ( const sg_shader_desc * desc )` |
| [`image\gpu\sg_query_shader_desc`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6365) | `SOKOL_GFX_API_DECL sg_shader_desc sg_query_shader_desc ( sg_shader shd )` |
| [`image\gpu\sg_query_shader_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6358) | `SOKOL_GFX_API_DECL sg_shader_info sg_query_shader_info ( sg_shader shd )` |
| [`image\gpu\sg_query_shader_state`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6351) | `SOKOL_GFX_API_DECL sg_resource_state sg_query_shader_state ( sg_shader shd )` |
| [`image\gpu\sg_query_stats`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6426) | `SOKOL_GFX_API_DECL sg_stats sg_query_stats ( void )` |
| [`image\gpu\sg_query_surface_pitch`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6345) | `SOKOL_GFX_API_DECL int sg_query_surface_pitch ( sg_pixel_format fmt , int width , int height , int row_align_bytes )` |
| [`image\gpu\sg_query_view_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6388) | `SOKOL_GFX_API_DECL sg_buffer sg_query_view_buffer ( sg_view view )` |
| [`image\gpu\sg_query_view_defaults`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6374) | `SOKOL_GFX_API_DECL sg_view_desc sg_query_view_defaults ( const sg_view_desc * desc )` |
| [`image\gpu\sg_query_view_desc`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6367) | `SOKOL_GFX_API_DECL sg_view_desc sg_query_view_desc ( sg_view view )` |
| [`image\gpu\sg_query_view_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6387) | `SOKOL_GFX_API_DECL sg_image sg_query_view_image ( sg_view view )` |
| [`image\gpu\sg_query_view_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6360) | `SOKOL_GFX_API_DECL sg_view_info sg_query_view_info ( sg_view view )` |
| [`image\gpu\sg_query_view_state`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6353) | `SOKOL_GFX_API_DECL sg_resource_state sg_query_view_state ( sg_view view )` |
| [`image\gpu\sg_query_view_type`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6386) | `SOKOL_GFX_API_DECL sg_view_type sg_query_view_type ( sg_view view )` |
| [`image\gpu\sg_remove_commit_listener`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6294) | `SOKOL_GFX_API_DECL bool sg_remove_commit_listener ( sg_commit_listener listener )` |
| [`image\gpu\sg_reset_state_cache`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6289) | `SOKOL_GFX_API_DECL void sg_reset_state_cache ( void )` |
| [`image\gpu\sg_seal_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6332) | `SOKOL_GFX_API_DECL void sg_seal_buffer ( sg_buffer buf )` |
| [`image\gpu\sg_seal_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6333) | `SOKOL_GFX_API_DECL void sg_seal_image ( sg_image img )` |
| [`image\gpu\sg_setup`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6286) | `SOKOL_GFX_API_DECL void sg_setup ( const sg_desc * desc )` |
| [`image\gpu\sg_shutdown`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6287) | `SOKOL_GFX_API_DECL void sg_shutdown ( void )` |
| [`image\gpu\sg_stats_enabled`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6425) | `SOKOL_GFX_API_DECL bool sg_stats_enabled ( void )` |
| [`image\gpu\sg_uninit_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6409) | `SOKOL_GFX_API_DECL void sg_uninit_buffer ( sg_buffer buf )` |
| [`image\gpu\sg_uninit_image`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6410) | `SOKOL_GFX_API_DECL void sg_uninit_image ( sg_image img )` |
| [`image\gpu\sg_uninit_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6413) | `SOKOL_GFX_API_DECL void sg_uninit_pipeline ( sg_pipeline pip )` |
| [`image\gpu\sg_uninit_sampler`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6411) | `SOKOL_GFX_API_DECL void sg_uninit_sampler ( sg_sampler smp )` |
| [`image\gpu\sg_uninit_shader`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6412) | `SOKOL_GFX_API_DECL void sg_uninit_shader ( sg_shader shd )` |
| [`image\gpu\sg_uninit_view`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6414) | `SOKOL_GFX_API_DECL void sg_uninit_view ( sg_view view )` |
| [`image\gpu\sg_wgpu_command_encoder`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6587) | `SOKOL_GFX_API_DECL const void * sg_wgpu_command_encoder ( void )` |
| [`image\gpu\sg_wgpu_compute_pass_encoder`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6591) | `SOKOL_GFX_API_DECL const void * sg_wgpu_compute_pass_encoder ( void )` |
| [`image\gpu\sg_wgpu_device`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6583) | `SOKOL_GFX_API_DECL const void * sg_wgpu_device ( void )` |
| [`image\gpu\sg_wgpu_query_buffer_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6593) | `SOKOL_GFX_API_DECL sg_wgpu_buffer_info sg_wgpu_query_buffer_info ( sg_buffer buf )` |
| [`image\gpu\sg_wgpu_query_image_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6595) | `SOKOL_GFX_API_DECL sg_wgpu_image_info sg_wgpu_query_image_info ( sg_image img )` |
| [`image\gpu\sg_wgpu_query_pipeline_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6601) | `SOKOL_GFX_API_DECL sg_wgpu_pipeline_info sg_wgpu_query_pipeline_info ( sg_pipeline pip )` |
| [`image\gpu\sg_wgpu_query_sampler_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6597) | `SOKOL_GFX_API_DECL sg_wgpu_sampler_info sg_wgpu_query_sampler_info ( sg_sampler smp )` |
| [`image\gpu\sg_wgpu_query_shader_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6599) | `SOKOL_GFX_API_DECL sg_wgpu_shader_info sg_wgpu_query_shader_info ( sg_shader shd )` |
| [`image\gpu\sg_wgpu_query_view_info`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6603) | `SOKOL_GFX_API_DECL sg_wgpu_view_info sg_wgpu_query_view_info ( sg_view view )` |
| [`image\gpu\sg_wgpu_queue`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6585) | `SOKOL_GFX_API_DECL const void * sg_wgpu_queue ( void )` |
| [`image\gpu\sg_wgpu_render_pass_encoder`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6589) | `SOKOL_GFX_API_DECL const void * sg_wgpu_render_pass_encoder ( void )` |
| [`image\gpu\sg_write_buffer_transient`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6328) | `SOKOL_GFX_API_DECL void sg_write_buffer_transient ( const sg_write_buffer_desc * desc )` |
| [`image\gpu\sg_write_buffer_unsealed`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6330) | `SOKOL_GFX_API_DECL void sg_write_buffer_unsealed ( const sg_write_buffer_desc * desc )` |
| [`image\gpu\sg_write_image_transient`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6329) | `SOKOL_GFX_API_DECL void sg_write_image_transient ( const sg_write_image_desc * desc )` |
| [`image\gpu\sg_write_image_unsealed`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6331) | `SOKOL_GFX_API_DECL void sg_write_image_unsealed ( const sg_write_image_desc * desc )` |

#### `sokol/sokol_glue.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\gpu\sglue_environment`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_glue.h#L106) | `SOKOL_GLUE_API_DECL sg_environment sglue_environment ( void )` |
| [`image\gpu\sglue_swapchain`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_glue.h#L107) | `SOKOL_GLUE_API_DECL sg_swapchain sglue_swapchain ( void )` |

#### `sokol/sokol_log.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\gpu\slog_func`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_log.h#L134) | `SOKOL_LOG_API_DECL void slog_func ( const char * tag , uint32_t log_level , uint32_t log_item , const char * message , uint32_t line_nr , const char * filename , void * user_data )` |

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
