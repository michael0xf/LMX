# Graphics and GPU

Graphics and GPU — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70158) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `desc`, `request` | Resource or request description: source, destination and loading options. |
| `h`, `buffer` | Request handle and buffer supplied to the loader. Keep the buffer alive until the request completes. |

- [`image\gpu\sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L81624)
- [`image\gpu\sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L81625)
- [`image\gpu\sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L81626)
- [`image\gpu\sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L81627)
- [`image\gpu\sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L81628)
- [`image\gpu\sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L81629)
- [`image\gpu\sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L81630)
- [`image\gpu\sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L81631)
- [`image\gpu\sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L81632)
- [`image\gpu\sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L81633)
- [`image\gpu\sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L81634)
- [`image\gpu\sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L81635)
- [`image\gpu\sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L81636)
- [`image\gpu\sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L81637)

<a id="purpose-geometry"></a>
## Geometric primitives

Primitive generators fill vertex and index arrays. Determine the required sizes, then provide storage for the selected plane, box, sphere, cylinder or torus.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `state`, `params` | Mesh-builder state and shape parameters. |
| `rings`, `sides`, `slices`, `stacks`, `tiles` | Circumferential, vertical or grid subdivisions controlling shape detail. |
| `r`, `g`, `b`, `a` | Geometry color components. |
| `m`, `components`, `vertex_size` | Transform matrix, vertex-component selection and size of one vertex record. |

- [`image\gpu\sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L81897)
- [`image\gpu\sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L81898)
- [`image\gpu\sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L81899)
- [`image\gpu\sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L81900)
- [`image\gpu\sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L81901)
- [`image\gpu\sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L81902)
- [`image\gpu\sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L81903)
- [`image\gpu\sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L81904)
- [`image\gpu\sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L81905)
- [`image\gpu\sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L81906)
- [`image\gpu\sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L81907)
- [`image\gpu\sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L81908)
- [`image\gpu\sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L81909)
- [`image\gpu\sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L81910)
- [`image\gpu\sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L81911)
- [`image\gpu\sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L81912)
- [`image\gpu\sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L81913)
- [`image\gpu\sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L81914)
- [`image\gpu\sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L81915)
- [`image\gpu\sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L81916)
- [`image\gpu\sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L81917)
- [`image\gpu\sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L81918)
- [`image\gpu\sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L81919)
- [`image\gpu\sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L81920)
- [`image\gpu\sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L81921)

<a id="purpose-feedback"></a>
## Transform feedback

Transform feedback records vertex-processing outputs in buffers. Select the outputs and destination buffers, delimit capture and use the captured data in subsequent commands.

<a id="family-feedback-primitive-feedback"></a>
### Processed-primitive feedback buffer

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `size`, `n` | Feedback output array and capacity in elements. Prepare it before enabling feedback mode. |
| `type` | Feedback record layout: coordinates, color and other returned components. |

- [`image\gpu\glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L78949)
- [`image\gpu\glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L78950)

<a id="family-feedback-capture"></a>
### Controlling vertex-output capture

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `primitiveMode` | Primitive category captured by BeginTransformFeedback: points, lines or triangles. End/Pause/Resume operate on the current capture without arguments. |

- [`image\gpu\glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L78323)
- [`image\gpu\glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L78324)
- [`image\gpu\glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L78325)
- [`image\gpu\glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L78911)
- [`image\gpu\glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L78912)
- [`image\gpu\glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L78913)
- [`image\gpu\glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L80120)
- [`image\gpu\glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L80121)
- [`image\gpu\glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L80485)
- [`image\gpu\glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L80486)

<a id="family-feedback-outputs"></a>
### Selecting outputs and destination buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `size`, `length` | For Get*Varying, size returns the variable’s element count and length its name length. For TransformFeedbackBufferRange, size is the bound range’s byte length. |
| `program`, `xfb` | Program providing vertex-stage outputs, or transform-feedback object. |
| `varyings`, `name`, `attribs`, `locations`, `location`, `bufstreams`, `count` | Names or indices of outputs to capture and their count. locations/attribs select outputs; bufstreams assigns streams. |
| `buffer`, `bufferMode`, `index`, `nbuffers` | Destination buffer, interleaved/separate storage mode and binding index. nbuffers counts buffer descriptions. |
| `offset` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `bufSize`, `type` | Name-buffer capacity, actual name length and queried variable type. |

- [`image\gpu\glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L78290)
- [`image\gpu\glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L79102)
- [`image\gpu\glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L79469)
- [`image\gpu\glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L79470)
- [`image\gpu\glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L79471)
- [`image\gpu\glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L79502)
- [`image\gpu\glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L80868)
- [`image\gpu\glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L80869)
- [`image\gpu\glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L80870)
- [`image\gpu\glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L80871)
- [`image\gpu\glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L80872)
- [`image\gpu\glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L80873)
- [`image\gpu\glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L80874)

<a id="family-feedback-reuse"></a>
### Drawing captured results

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id` | Transform-feedback object containing previously captured vertices. |
| `mode`, `stream`, `instancecount` | Primitive mode, selected stream and draw instance count. |

- [`image\gpu\glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L78860)
- [`image\gpu\glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L78861)
- [`image\gpu\glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L78862)
- [`image\gpu\glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L78863)
- [`image\gpu\glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L78864)
- [`image\gpu\glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L78865)
- [`image\gpu\glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L78866)

<a id="family-feedback-objects"></a>
### Transform-feedback objects and state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `ids`, `xfb`, `n` | Transform-feedback object, or object array and count. Creation fills the ID array; deletion reads it. |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `pname`, `param` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `index` | Buffer-binding index to query. |

- [`image\gpu\glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L78371)
- [`image\gpu\glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L78372)
- [`image\gpu\glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L78703)
- [`image\gpu\glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L78761)
- [`image\gpu\glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L78762)
- [`image\gpu\glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L79079)
- [`image\gpu\glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L79080)
- [`image\gpu\glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L79472)
- [`image\gpu\glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L79473)
- [`image\gpu\glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L79474)
- [`image\gpu\glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L79689)
- [`image\gpu\glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L79690)

<a id="purpose-surfaces"></a>
## Surface evaluation and tessellation

These operations describe parametric surfaces and subdivision settings. Control points define the shape; the selected evaluation mode determines the resulting drawing primitives.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ustride`, `vstride`, `packed` | Map1/Map2 strides use array elements. MapControlPointsNV ustride/vstride uses bytes, and packed selects densely ordered control points. |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `points`, `coords`, `values` | Control points for a parametric curve/surface, or patch parameter values. |
| `u`, `v`, `u1`, `u2`, `v1`, `v2`, `w1`, `w2` | Parametric coordinates and per-axis domain bounds. |
| `stride`, `wstride`, `order`, `uorder`, `vorder`, `worder` | Control-point spacing in array elements and control-point count along each axis. |
| `i`, `j`, `i1`, `i2`, `j1`, `j2`, `un`, `vn`, `n`, `factor` | Grid indices/bounds and subdivisions. factor specifies tessellation density. |
| `mode`, `type`, `equation`, `mask`, `index`, `pname`, `param`, `params`, `value` | Evaluation mode, selected surface/patch parameter and its value. equation supplies clipping-plane coefficients; packed is a packed value. |

- [`image\gpu\glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L78721)
- [`image\gpu\glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L78722)
- [`image\gpu\glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L78723)
- [`image\gpu\glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L78916)
- [`image\gpu\glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L78917)
- [`image\gpu\glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L78918)
- [`image\gpu\glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L78919)
- [`image\gpu\glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L78920)
- [`image\gpu\glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L78921)
- [`image\gpu\glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L78922)
- [`image\gpu\glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L78923)
- [`image\gpu\glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L78924)
- [`image\gpu\glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L78925)
- [`image\gpu\glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L78926)
- [`image\gpu\glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L78927)
- [`image\gpu\glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L78928)
- [`image\gpu\glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L78929)
- [`image\gpu\glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L78930)
- [`image\gpu\glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L78931)
- [`image\gpu\glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L78932)
- [`image\gpu\glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L78933)
- [`image\gpu\glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L79725)
- [`image\gpu\glMap1d`](../../docs/core_catalog/bindings/image.lm2#L79750)
- [`image\gpu\glMap1f`](../../docs/core_catalog/bindings/image.lm2#L79751)
- [`image\gpu\glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L79752)
- [`image\gpu\glMap2d`](../../docs/core_catalog/bindings/image.lm2#L79753)
- [`image\gpu\glMap2f`](../../docs/core_catalog/bindings/image.lm2#L79754)
- [`image\gpu\glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L79755)
- [`image\gpu\glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L79762)
- [`image\gpu\glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L79763)
- [`image\gpu\glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L79764)
- [`image\gpu\glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L79765)
- [`image\gpu\glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L79766)
- [`image\gpu\glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L79767)
- [`image\gpu\glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79773)
- [`image\gpu\glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L79774)
- [`image\gpu\glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L80095)
- [`image\gpu\glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L80096)
- [`image\gpu\glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L80097)
- [`image\gpu\glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L80098)
- [`image\gpu\glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L80438)
- [`image\gpu\glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L80641)
- [`image\gpu\glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L80642)
- [`image\gpu\glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L79761)
- [`image\gpu\glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L80090)
- [`image\gpu\glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L80091)

<a id="purpose-interop"></a>
## Video resource interoperability

Resource interoperation connects a graphics object to memory or an image owned by another subsystem. Ownership, format and synchronization remain part of that boundary.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `type`, `target0`, `target1`, `target2`, `target3`, `fill0`, `fill1`, `fill2`, `fill3`, `key0`, `key1` | type selects a complete frame or field pair. target0…target3 specifies a texture/renderbuffer kind; fill supplies color images, key supplies key-channel images. |
| `minPresentTime`, `beginPresentTimeId`, `presentDurationId` | Earliest presentation time in nanoseconds and queries for actual presentation start/frame presentation count. |
| `vdpDevice`, `device`, `getProcAddress` | Native video device and its procedure lookup function. |
| `vdpSurface`, `surface`, `surfaces`, `numSurface`, `numSurfaces`, `access` | Video surfaces, their count and allowed access for GPU sharing. |
| `target`, `texture`, `textureNames`, `numTextureNames` | Texture kind and texture IDs associated with the video surface. |
| `video_slot`, `video_capture_slot`, `stream` | Presentation/capture slot and stream index within the slot. |
| `capture_time`, `sequence_num` | Earliest presentation time, queries for presentation start/duration and output capture time/frame number. |
| `pname`, `params`, `values`, `count`, `length`, `offset`, `frame_region`, `isFrameStructure` | Selected video-stream property, value array and length; offset locates data, frame_region selects the frame region, and isFrameStructure specifies frame structure. |

- [`image\gpu\GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L77975) — Call this to resume GPU operation on Xbox when you receive the SDL_EVENT_WILL_ENTER_FOREGROUND event.
- [`image\gpu\glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L78327)
- [`image\gpu\glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L78379)
- [`image\gpu\glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L78380)
- [`image\gpu\glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L78915)
- [`image\gpu\glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L79533)
- [`image\gpu\glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L79534)
- [`image\gpu\glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L79535)
- [`image\gpu\glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L79536)
- [`image\gpu\glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L79697)
- [`image\gpu\glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L80177)
- [`image\gpu\glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L80178)
- [`image\gpu\glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L81020)
- [`image\gpu\glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L81021)
- [`image\gpu\glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L81022)
- [`image\gpu\glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L81023)
- [`image\gpu\glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L81024)
- [`image\gpu\glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L81025)
- [`image\gpu\glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L81026)
- [`image\gpu\glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L81027)
- [`image\gpu\glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L81028)
- [`image\gpu\glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L81029)
- [`image\gpu\glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L81030)
- [`image\gpu\glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L81395)
- [`image\gpu\glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L81396)
- [`image\gpu\glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L81397)
- [`image\gpu\glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L81398)

<a id="purpose-selection"></a>
## Object selection and identifiers

Selection operations associate rendered objects with numeric names. Those names and the selection result identify objects that intersect the region of interest.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `size` | Selection output buffer and capacity in elements. |
| `name`, `names`, `identifier`, `num`, `range` | Selected object name or generated-name range. |
| `mode`, `token`, `datatype`, `storagetype`, `components` | Selection/render mode, or generated-symbol description: data type, storage class and component count. |

- [`image\gpu\glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L78736)
- [`image\gpu\glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L79060)
- [`image\gpu\glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L79076)
- [`image\gpu\glInitNames`](../../docs/core_catalog/bindings/image.lm2#L79628)
- [`image\gpu\glLoadName`](../../docs/core_catalog/bindings/image.lm2#L79729)
- [`image\gpu\glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L80093)
- [`image\gpu\glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L80094)
- [`image\gpu\glPopName`](../../docs/core_catalog/bindings/image.lm2#L80176)
- [`image\gpu\glPushName`](../../docs/core_catalog/bindings/image.lm2#L80381)
- [`image\gpu\glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L80442)
- [`image\gpu\glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L80564)

<a id="purpose-debug-text"></a>
## Debug text

Debug text is assembled from glyphs in the selected font and submitted for drawing. Color, cursor position and text-canvas size are configured separately.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `desc`, `font_index`, `layer_id` | Text-rendering context, configuration, font index and output layer. |
| `str`, `len`, `fmt`, `args`, `varargs`, `c` | String and length, a format with arguments, or an individual character. |
| `x`, `y`, `dx`, `dy`, `w`, `h` | Text position, cursor movement and text-canvas dimensions. |
| `r`, `g`, `b`, `a`, `rgba` | Text color as separate components or packed RGBA. |

- [`image\gpu\sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L81573)
- [`image\gpu\sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L81574)
- [`image\gpu\sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L81575)
- [`image\gpu\sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L81576)
- [`image\gpu\sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L81577)
- [`image\gpu\sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L81578)
- [`image\gpu\sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L81579)
- [`image\gpu\sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L81580)
- [`image\gpu\sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L81581)
- [`image\gpu\sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L81582)
- [`image\gpu\sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L81583)
- [`image\gpu\sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L81584)
- [`image\gpu\sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L81585)
- [`image\gpu\sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L81586)
- [`image\gpu\sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L81587)
- [`image\gpu\sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L81588)
- [`image\gpu\sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L81589)
- [`image\gpu\sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L81590)
- [`image\gpu\sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L81591)
- [`image\gpu\sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L81592)
- [`image\gpu\sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L81593)
- [`image\gpu\sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L81594)
- [`image\gpu\sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L81595)
- [`image\gpu\sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L81596)
- [`image\gpu\sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L81597)
- [`image\gpu\sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L81598)
- [`image\gpu\sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L81599)
- [`image\gpu\sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L81600)
- [`image\gpu\sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L81601)
- [`image\gpu\sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L81602)
- [`image\gpu\sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L81603)
- [`image\gpu\sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L81604)
- [`image\gpu\sdtx_printf`](../../docs/core_catalog/bindings/image.lm2#L81605)
- [`image\gpu\sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L81606)
- [`image\gpu\sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L81607)
- [`image\gpu\sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L81608)
- [`image\gpu\sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L81609)
- [`image\gpu\sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L81610)
- [`image\gpu\sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L81611)
- [`image\gpu\sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L81612)

<a id="purpose-timing"></a>
## Time and frame counters

Time counters measure intervals, while frame information relates them to the application loop. Capture two values from the same clock and convert their difference to the required time unit.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ticks`, `start_ticks`, `old_ticks`, `new_ticks`, `frame_ticks`, `last_time` | Timer values: interval endpoints, frame duration or saved previous time. Conversion methods translate a tick difference to the requested units. |

- [`image\gpu\stm_diff`](../../docs/core_catalog/bindings/image.lm2#L81922)
- [`image\gpu\stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L81923)
- [`image\gpu\stm_ms`](../../docs/core_catalog/bindings/image.lm2#L81924)
- [`image\gpu\stm_now`](../../docs/core_catalog/bindings/image.lm2#L81925)
- [`image\gpu\stm_ns`](../../docs/core_catalog/bindings/image.lm2#L81926)
- [`image\gpu\stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L81927)
- [`image\gpu\stm_sec`](../../docs/core_catalog/bindings/image.lm2#L81928)
- [`image\gpu\stm_setup`](../../docs/core_catalog/bindings/image.lm2#L81929)
- [`image\gpu\stm_since`](../../docs/core_catalog/bindings/image.lm2#L81930)
- [`image\gpu\stm_us`](../../docs/core_catalog/bindings/image.lm2#L81931)

<a id="purpose-arguments"></a>
## Application arguments

Application arguments are exposed as key–value pairs. After parser setup, enumerate pairs, check whether a key exists and retrieve its value.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `desc` | Application-startup parameter description. |
| `key`, `val`, `def`, `index` | Parameter key, tested value, default value and entry index for enumeration. |

- [`image\gpu\sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L81541)
- [`image\gpu\sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L81542)
- [`image\gpu\sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L81543)
- [`image\gpu\sargs_find`](../../docs/core_catalog/bindings/image.lm2#L81544)
- [`image\gpu\sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L81545)
- [`image\gpu\sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L81546)
- [`image\gpu\sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L81547)
- [`image\gpu\sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L81548)
- [`image\gpu\sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L81549)
- [`image\gpu\sargs_value`](../../docs/core_catalog/bindings/image.lm2#L81550)
- [`image\gpu\sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L81551)
- [`image\gpu\sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L81552)

<a id="example-capi_e48bd3f1f2923583"></a>
### Example: `image\gpu\sargs_num_args`

Count the two supplied key/value arguments alpha=1 and beta=2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\gpu\sokol\prepared\sargs_num_args(request := activeRequest)
```

Conditions of this example:

- Build and admit SOKOL_ARGS_IMPL, initialize one isolated sargs instance with argc=3 and argv=["lmx-test","alpha=1","beta=2"], then shut it down after the call.
- For this exact count use a native host, or a web fixture with an empty URL query; additional URL arguments change the result.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/graphics_sokol.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/graphics_sokol.help.lmx#L61)

[All operator groups](../operators.en.md)
