# Graphics and GPU

Graphics and GPU — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md)

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Devices, contexts and surfaces — 1](image-gpu--context-01.en.md) | 300 |
| [Devices, contexts and surfaces — 2](image-gpu--context-02.en.md) | 20 |
| [Buffers and data transfer](image-gpu--buffers.en.md) | 160 |
| [Textures, images and samplers — 1](image-gpu--textures-01.en.md) | 300 |
| [Textures, images and samplers — 2](image-gpu--textures-02.en.md) | 301 |
| [Textures, images and samplers — 3](image-gpu--textures-03.en.md) | 63 |
| [Shaders, programs and uniforms — 1](image-gpu--shaders-01.en.md) | 301 |
| [Shaders, programs and uniforms — 2](image-gpu--shaders-02.en.md) | 259 |
| [Vertices and attributes — 1](image-gpu--vertices-01.en.md) | 324 |
| [Vertices and attributes — 2](image-gpu--vertices-02.en.md) | 284 |
| [Framebuffers and render targets](image-gpu--framebuffers.en.md) | 157 |
| [Coordinates and transformations](image-gpu--transforms.en.md) | 150 |
| [Color, depth and raster state — 1](image-gpu--raster-state-01.en.md) | 283 |
| [Color, depth and raster state — 2](image-gpu--raster-state-02.en.md) | 62 |
| [Drawing and dispatch — 1](image-gpu--drawing-01.en.md) | 249 |
| [Drawing and dispatch — 2](image-gpu--drawing-02.en.md) | 37 |
| [Commands and graphics pipelines](image-gpu--commands.en.md) | 114 |
| [Pixel processing and convolution](image-gpu--image-processing.en.md) | 113 |
| [GPU synchronization](image-gpu--synchronization.en.md) | 87 |
| [State and result queries](image-gpu--queries.en.md) | 164 |
| [Diagnostics and implementation information](image-gpu--diagnostics.en.md) | 61 |

## Contents

- [Resource loading](#purpose-loading)
- [Geometric primitives](#purpose-geometry)
- [Transform feedback](#purpose-feedback)
- [Surface evaluation and tessellation](#purpose-surfaces)
- [Video resource interoperability](#purpose-interop)
- [Object selection and identifiers](#purpose-selection)
- [Debug text](#purpose-debug-text)
- [Time and frame counters](#purpose-timing)
- [Application arguments](#purpose-arguments)

<a id="purpose-loading"></a>
## Resource loading

Resource loading separates submitting a request from handling arriving data. Initialize the loader, send a request, advance its work regularly and retain the destination buffer until the request completes.

- `image\gpu\sfetch_bind_buffer`
- `image\gpu\sfetch_cancel`
- `image\gpu\sfetch_continue`
- `image\gpu\sfetch_desc`
- `image\gpu\sfetch_dowork`
- `image\gpu\sfetch_handle_valid`
- `image\gpu\sfetch_max_path`
- `image\gpu\sfetch_max_userdata_bytes`
- `image\gpu\sfetch_pause`
- `image\gpu\sfetch_send`
- `image\gpu\sfetch_setup`
- `image\gpu\sfetch_shutdown`
- `image\gpu\sfetch_unbind_buffer`
- `image\gpu\sfetch_valid`

<a id="purpose-geometry"></a>
## Geometric primitives

Primitive generators fill vertex and index arrays. Determine the required sizes, then provide storage for the selected plane, box, sphere, cylinder or torus.

- `image\gpu\sshape_box_sizes`
- `image\gpu\sshape_build_box`
- `image\gpu\sshape_build_cylinder`
- `image\gpu\sshape_build_plane`
- `image\gpu\sshape_build_sphere`
- `image\gpu\sshape_build_torus`
- `image\gpu\sshape_color_3b`
- `image\gpu\sshape_color_3f`
- `image\gpu\sshape_color_4b`
- `image\gpu\sshape_color_4f`
- `image\gpu\sshape_color_vertex_attr_state`
- `image\gpu\sshape_cylinder_sizes`
- `image\gpu\sshape_element_range`
- `image\gpu\sshape_index_buffer_desc`
- `image\gpu\sshape_mat4`
- `image\gpu\sshape_mat4_transpose`
- `image\gpu\sshape_normal_vertex_attr_state`
- `image\gpu\sshape_plane_sizes`
- `image\gpu\sshape_position_vertex_attr_state`
- `image\gpu\sshape_sphere_sizes`
- `image\gpu\sshape_texcoord_vertex_attr_state`
- `image\gpu\sshape_torus_sizes`
- `image\gpu\sshape_vertex_buffer_desc`
- `image\gpu\sshape_vertex_buffer_layout_state`
- `image\gpu\sshape_vertex_size`

<a id="purpose-feedback"></a>
## Transform feedback

Transform feedback records vertex-processing outputs in buffers. Select the outputs and destination buffers, delimit capture and use the captured data in subsequent commands.

<a id="family-feedback-primitive-feedback"></a>
### Processed-primitive feedback buffer

- `image\gpu\glFeedbackBuffer`
- `image\gpu\glFeedbackBufferxOES`

<a id="family-feedback-capture"></a>
### Controlling vertex-output capture

- `image\gpu\glBeginTransformFeedback`
- `image\gpu\glBeginTransformFeedbackEXT`
- `image\gpu\glBeginTransformFeedbackNV`
- `image\gpu\glEndTransformFeedback`
- `image\gpu\glEndTransformFeedbackEXT`
- `image\gpu\glEndTransformFeedbackNV`
- `image\gpu\glPauseTransformFeedback`
- `image\gpu\glPauseTransformFeedbackNV`
- `image\gpu\glResumeTransformFeedback`
- `image\gpu\glResumeTransformFeedbackNV`

<a id="family-feedback-outputs"></a>
### Selecting outputs and destination buffers

- `image\gpu\glActiveVaryingNV`
- `image\gpu\glGetActiveVaryingNV`
- `image\gpu\glGetTransformFeedbackVarying`
- `image\gpu\glGetTransformFeedbackVaryingEXT`
- `image\gpu\glGetTransformFeedbackVaryingNV`
- `image\gpu\glGetVaryingLocationNV`
- `image\gpu\glTransformFeedbackAttribsNV`
- `image\gpu\glTransformFeedbackBufferBase`
- `image\gpu\glTransformFeedbackBufferRange`
- `image\gpu\glTransformFeedbackStreamAttribsNV`
- `image\gpu\glTransformFeedbackVaryings`
- `image\gpu\glTransformFeedbackVaryingsEXT`
- `image\gpu\glTransformFeedbackVaryingsNV`

<a id="family-feedback-reuse"></a>
### Drawing captured results

- `image\gpu\glDrawTransformFeedback`
- `image\gpu\glDrawTransformFeedbackEXT`
- `image\gpu\glDrawTransformFeedbackInstanced`
- `image\gpu\glDrawTransformFeedbackInstancedEXT`
- `image\gpu\glDrawTransformFeedbackNV`
- `image\gpu\glDrawTransformFeedbackStream`
- `image\gpu\glDrawTransformFeedbackStreamInstanced`

<a id="family-feedback-objects"></a>
### Transform-feedback objects and state

- `image\gpu\glBindTransformFeedback`
- `image\gpu\glBindTransformFeedbackNV`
- `image\gpu\glCreateTransformFeedbacks`
- `image\gpu\glDeleteTransformFeedbacks`
- `image\gpu\glDeleteTransformFeedbacksNV`
- `image\gpu\glGenTransformFeedbacks`
- `image\gpu\glGenTransformFeedbacksNV`
- `image\gpu\glGetTransformFeedbacki64_v`
- `image\gpu\glGetTransformFeedbacki_v`
- `image\gpu\glGetTransformFeedbackiv`
- `image\gpu\glIsTransformFeedback`
- `image\gpu\glIsTransformFeedbackNV`

<a id="purpose-surfaces"></a>
## Surface evaluation and tessellation

These operations describe parametric surfaces and subdivision settings. Control points define the shape; the selected evaluation mode determines the resulting drawing primitives.

- `image\gpu\glDeformSGIX`
- `image\gpu\glDeformationMap3dSGIX`
- `image\gpu\glDeformationMap3fSGIX`
- `image\gpu\glEvalCoord1d`
- `image\gpu\glEvalCoord1dv`
- `image\gpu\glEvalCoord1f`
- `image\gpu\glEvalCoord1fv`
- `image\gpu\glEvalCoord1xOES`
- `image\gpu\glEvalCoord1xvOES`
- `image\gpu\glEvalCoord2d`
- `image\gpu\glEvalCoord2dv`
- `image\gpu\glEvalCoord2f`
- `image\gpu\glEvalCoord2fv`
- `image\gpu\glEvalCoord2xOES`
- `image\gpu\glEvalCoord2xvOES`
- `image\gpu\glEvalMapsNV`
- `image\gpu\glEvalMesh1`
- `image\gpu\glEvalMesh2`
- `image\gpu\glEvalPoint1`
- `image\gpu\glEvalPoint2`
- `image\gpu\glEvaluateDepthValuesARB`
- `image\gpu\glLoadIdentityDeformationMapSGIX`
- `image\gpu\glMap1d`
- `image\gpu\glMap1f`
- `image\gpu\glMap1xOES`
- `image\gpu\glMap2d`
- `image\gpu\glMap2f`
- `image\gpu\glMap2xOES`
- `image\gpu\glMapGrid1d`
- `image\gpu\glMapGrid1f`
- `image\gpu\glMapGrid1xOES`
- `image\gpu\glMapGrid2d`
- `image\gpu\glMapGrid2f`
- `image\gpu\glMapGrid2xOES`
- `image\gpu\glMapParameterfvNV`
- `image\gpu\glMapParameterivNV`
- `image\gpu\glPatchParameterfv`
- `image\gpu\glPatchParameteri`
- `image\gpu\glPatchParameteriEXT`
- `image\gpu\glPatchParameteriOES`
- `image\gpu\glReferencePlaneSGIX`
- `image\gpu\glTessellationFactorAMD`
- `image\gpu\glTessellationModeAMD`
- `image\gpu\glMapControlPointsNV`
- `image\gpu\glPNTrianglesfATI`
- `image\gpu\glPNTrianglesiATI`

<a id="purpose-interop"></a>
## Video resource interoperability

Resource interoperation connects a graphics object to memory or an image owned by another subsystem. Ownership, format and synchronization remain part of that boundary.

- `image\gpu\SDL_GDKResumeGPU` — Call this to resume GPU operation on Xbox when you receive the SDL_EVENT_WILL_ENTER_FOREGROUND event.
- `image\gpu\glBeginVideoCaptureNV`
- `image\gpu\glBindVideoCaptureStreamBufferNV`
- `image\gpu\glBindVideoCaptureStreamTextureNV`
- `image\gpu\glEndVideoCaptureNV`
- `image\gpu\glGetVideoCaptureStreamdvNV`
- `image\gpu\glGetVideoCaptureStreamfvNV`
- `image\gpu\glGetVideoCaptureStreamivNV`
- `image\gpu\glGetVideoCaptureivNV`
- `image\gpu\glLGPUInterlockNVX`
- `image\gpu\glPresentFrameDualFillNV`
- `image\gpu\glPresentFrameKeyedNV`
- `image\gpu\glVDPAUFiniNV`
- `image\gpu\glVDPAUGetSurfaceivNV`
- `image\gpu\glVDPAUInitNV`
- `image\gpu\glVDPAUIsSurfaceNV`
- `image\gpu\glVDPAUMapSurfacesNV`
- `image\gpu\glVDPAURegisterOutputSurfaceNV`
- `image\gpu\glVDPAURegisterVideoSurfaceNV`
- `image\gpu\glVDPAURegisterVideoSurfaceWithPictureStructureNV`
- `image\gpu\glVDPAUSurfaceAccessNV`
- `image\gpu\glVDPAUUnmapSurfacesNV`
- `image\gpu\glVDPAUUnregisterSurfaceNV`
- `image\gpu\glVideoCaptureNV`
- `image\gpu\glVideoCaptureStreamParameterdvNV`
- `image\gpu\glVideoCaptureStreamParameterfvNV`
- `image\gpu\glVideoCaptureStreamParameterivNV`

<a id="purpose-selection"></a>
## Object selection and identifiers

Selection operations associate rendered objects with numeric names. Those names and the selection result identify objects that intersect the region of interest.

- `image\gpu\glDeleteNamesAMD`
- `image\gpu\glGenNamesAMD`
- `image\gpu\glGenSymbolsEXT`
- `image\gpu\glInitNames`
- `image\gpu\glLoadName`
- `image\gpu\glPassThrough`
- `image\gpu\glPassThroughxOES`
- `image\gpu\glPopName`
- `image\gpu\glPushName`
- `image\gpu\glRenderMode`
- `image\gpu\glSelectBuffer`

<a id="purpose-debug-text"></a>
## Debug text

Debug text is assembled from glyphs in the selected font and submitted for drawing. Color, cursor position and text-canvas size are configured separately.

- `image\gpu\sdtx_canvas`
- `image\gpu\sdtx_color1i`
- `image\gpu\sdtx_color3b`
- `image\gpu\sdtx_color3f`
- `image\gpu\sdtx_color4b`
- `image\gpu\sdtx_color4f`
- `image\gpu\sdtx_context_draw`
- `image\gpu\sdtx_context_draw_layer`
- `image\gpu\sdtx_crlf`
- `image\gpu\sdtx_default_context`
- `image\gpu\sdtx_destroy_context`
- `image\gpu\sdtx_draw`
- `image\gpu\sdtx_draw_layer`
- `image\gpu\sdtx_font`
- `image\gpu\sdtx_font_c64`
- `image\gpu\sdtx_font_cpc`
- `image\gpu\sdtx_font_kc853`
- `image\gpu\sdtx_font_kc854`
- `image\gpu\sdtx_font_oric`
- `image\gpu\sdtx_font_z1013`
- `image\gpu\sdtx_get_cleared_fmt_buffer`
- `image\gpu\sdtx_get_context`
- `image\gpu\sdtx_home`
- `image\gpu\sdtx_layer`
- `image\gpu\sdtx_make_context`
- `image\gpu\sdtx_move`
- `image\gpu\sdtx_move_x`
- `image\gpu\sdtx_move_y`
- `image\gpu\sdtx_origin`
- `image\gpu\sdtx_pos`
- `image\gpu\sdtx_pos_x`
- `image\gpu\sdtx_pos_y`
- `image\gpu\sdtx_printf`
- `image\gpu\sdtx_putc`
- `image\gpu\sdtx_putr`
- `image\gpu\sdtx_puts`
- `image\gpu\sdtx_set_context`
- `image\gpu\sdtx_setup`
- `image\gpu\sdtx_shutdown`
- `image\gpu\sdtx_vprintf`

<a id="purpose-timing"></a>
## Time and frame counters

Time counters measure intervals, while frame information relates them to the application loop. Capture two values from the same clock and convert their difference to the required time unit.

- `image\gpu\stm_diff`
- `image\gpu\stm_laptime`
- `image\gpu\stm_ms`
- `image\gpu\stm_now`
- `image\gpu\stm_ns`
- `image\gpu\stm_round_to_common_refresh_rate`
- `image\gpu\stm_sec`
- `image\gpu\stm_setup`
- `image\gpu\stm_since`
- `image\gpu\stm_us`

<a id="purpose-arguments"></a>
## Application arguments

Application arguments are exposed as key–value pairs. After parser setup, enumerate pairs, check whether a key exists and retrieve its value.

- `image\gpu\sargs_boolean`
- `image\gpu\sargs_equals`
- `image\gpu\sargs_exists`
- `image\gpu\sargs_find`
- `image\gpu\sargs_isvalid`
- `image\gpu\sargs_key_at`
- `image\gpu\sargs_num_args`
- `image\gpu\sargs_setup`
- `image\gpu\sargs_shutdown`
- `image\gpu\sargs_value`
- `image\gpu\sargs_value_at`
- `image\gpu\sargs_value_def`

<a id="example-capi_e48bd3f1f2923583"></a>
### Example: `image\gpu\sargs_num_args`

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

- Build and admit SOKOL_ARGS_IMPL, initialize one isolated sargs instance with argc=3 and argv=["lmx-test","alpha=1","beta=2"], then shut it down after the call.
- For this exact count use a native host, or a web fixture with an empty URL query; additional URL arguments change the result.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/graphics_sokol.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/graphics_sokol.help.lmx#L60)

[All operator groups](../operators.en.md)
