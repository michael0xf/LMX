# Графика и GPU

Графика и GPU — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_sokol.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Устройства, контексты и поверхности — 1](image-gpu--context-01.ru.md) | 300 |
| [Устройства, контексты и поверхности — 2](image-gpu--context-02.ru.md) | 20 |
| [Буферы и передача данных](image-gpu--buffers.ru.md) | 176 |
| [Текстуры, изображения и sampler — 1](image-gpu--textures-01.ru.md) | 300 |
| [Текстуры, изображения и sampler — 2](image-gpu--textures-02.ru.md) | 300 |
| [Текстуры, изображения и sampler — 3](image-gpu--textures-03.ru.md) | 63 |
| [Шейдеры, программы и uniform — 1](image-gpu--shaders-01.ru.md) | 300 |
| [Шейдеры, программы и uniform — 2](image-gpu--shaders-02.ru.md) | 259 |
| [Вершины и атрибуты — 1](image-gpu--vertices-01.ru.md) | 300 |
| [Вершины и атрибуты — 2](image-gpu--vertices-02.ru.md) | 284 |
| [Кадровые буферы и render targets](image-gpu--framebuffers.ru.md) | 146 |
| [Координаты и преобразования](image-gpu--transforms.ru.md) | 114 |
| [Цвет, глубина и raster state — 1](image-gpu--raster-state-01.ru.md) | 300 |
| [Цвет, глубина и raster state — 2](image-gpu--raster-state-02.ru.md) | 60 |
| [Рисование и dispatch — 1](image-gpu--drawing-01.ru.md) | 300 |
| [Рисование и dispatch — 2](image-gpu--drawing-02.ru.md) | 37 |
| [Команды и графические pipeline](image-gpu--commands.ru.md) | 148 |
| [Обработка пикселей и свёртки](image-gpu--image-processing.ru.md) | 78 |
| [Синхронизация GPU](image-gpu--synchronization.ru.md) | 87 |
| [Запросы состояния и результатов](image-gpu--queries.ru.md) | 162 |
| [Диагностика и сведения о реализации](image-gpu--diagnostics.ru.md) | 60 |

## Содержание

- [Загрузка ресурсов](#purpose-loading)
- [Геометрические примитивы](#purpose-geometry)
- [Запись результатов обработки вершин](#purpose-feedback)
- [Вычисление поверхностей и tessellation](#purpose-surfaces)
- [Совместное использование видеоресурсов](#purpose-interop)
- [Выбор объектов и идентификаторы](#purpose-selection)
- [Отладочный текст](#purpose-debug-text)
- [Время и счётчики кадров](#purpose-timing)
- [Параметры приложения](#purpose-arguments)

<a id="purpose-loading"></a>
## Загрузка ресурсов

- [`image\gpu\sfetch_bind_buffer`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2204)
- [`image\gpu\sfetch_cancel`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2205)
- [`image\gpu\sfetch_continue`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2206)
- [`image\gpu\sfetch_desc`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2207)
- [`image\gpu\sfetch_dowork`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2208)
- [`image\gpu\sfetch_handle_valid`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2209)
- [`image\gpu\sfetch_max_path`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2210)
- [`image\gpu\sfetch_max_userdata_bytes`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2211)
- [`image\gpu\sfetch_pause`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2212)
- [`image\gpu\sfetch_send`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2213)
- [`image\gpu\sfetch_setup`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2214)
- [`image\gpu\sfetch_shutdown`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2215)
- [`image\gpu\sfetch_unbind_buffer`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2216)
- [`image\gpu\sfetch_valid`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2217)

<a id="purpose-geometry"></a>
## Геометрические примитивы

- [`image\gpu\sshape_box_sizes`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2477)
- [`image\gpu\sshape_build_box`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2478)
- [`image\gpu\sshape_build_cylinder`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2479)
- [`image\gpu\sshape_build_plane`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2480)
- [`image\gpu\sshape_build_sphere`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2481)
- [`image\gpu\sshape_build_torus`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2482)
- [`image\gpu\sshape_color_3b`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2483)
- [`image\gpu\sshape_color_3f`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2484)
- [`image\gpu\sshape_color_4b`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2485)
- [`image\gpu\sshape_color_4f`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2486)
- [`image\gpu\sshape_color_vertex_attr_state`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2487)
- [`image\gpu\sshape_cylinder_sizes`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2488)
- [`image\gpu\sshape_element_range`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2489)
- [`image\gpu\sshape_index_buffer_desc`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2490)
- [`image\gpu\sshape_mat4`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2491)
- [`image\gpu\sshape_mat4_transpose`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2492)
- [`image\gpu\sshape_normal_vertex_attr_state`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2493)
- [`image\gpu\sshape_plane_sizes`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2494)
- [`image\gpu\sshape_position_vertex_attr_state`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2495)
- [`image\gpu\sshape_sphere_sizes`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2496)
- [`image\gpu\sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2497)
- [`image\gpu\sshape_torus_sizes`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2498)
- [`image\gpu\sshape_vertex_buffer_desc`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2499)
- [`image\gpu\sshape_vertex_buffer_layout_state`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2500)
- [`image\gpu\sshape_vertex_size`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2501)

<a id="purpose-feedback"></a>
## Запись результатов обработки вершин

- [`image\gpu\glActiveVaryingNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6599)
- [`image\gpu\glBeginTransformFeedback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6632)
- [`image\gpu\glBeginTransformFeedbackEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6633)
- [`image\gpu\glBeginTransformFeedbackNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6634)
- [`image\gpu\glBindTransformFeedback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6680)
- [`image\gpu\glBindTransformFeedbackNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6681)
- [`image\gpu\glCreateTransformFeedbacks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7012)
- [`image\gpu\glDeleteTransformFeedbacks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7070)
- [`image\gpu\glDeleteTransformFeedbacksNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7071)
- [`image\gpu\glDrawTransformFeedback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7169)
- [`image\gpu\glDrawTransformFeedbackEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7170)
- [`image\gpu\glDrawTransformFeedbackInstanced`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7171)
- [`image\gpu\glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7172)
- [`image\gpu\glDrawTransformFeedbackNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7173)
- [`image\gpu\glDrawTransformFeedbackStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7174)
- [`image\gpu\glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7175)
- [`image\gpu\glEndTransformFeedback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7220)
- [`image\gpu\glEndTransformFeedbackEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7221)
- [`image\gpu\glEndTransformFeedbackNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7222)
- [`image\gpu\glGenTransformFeedbacks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7388)
- [`image\gpu\glGenTransformFeedbacksNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7389)
- [`image\gpu\glGetActiveVaryingNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7411)
- [`image\gpu\glGetTransformFeedbackVarying`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7778)
- [`image\gpu\glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7779)
- [`image\gpu\glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7780)
- [`image\gpu\glGetTransformFeedbacki64_v`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7781)
- [`image\gpu\glGetTransformFeedbacki_v`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7782)
- [`image\gpu\glGetTransformFeedbackiv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7783)
- [`image\gpu\glGetVaryingLocationNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7811)
- [`image\gpu\glIsTransformFeedback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7998)
- [`image\gpu\glIsTransformFeedbackNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7999)
- [`image\gpu\glPauseTransformFeedback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8429)
- [`image\gpu\glPauseTransformFeedbackNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8430)
- [`image\gpu\glResumeTransformFeedback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8794)
- [`image\gpu\glResumeTransformFeedbackNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8795)
- [`image\gpu\glTransformFeedbackAttribsNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9177)
- [`image\gpu\glTransformFeedbackBufferBase`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9178)
- [`image\gpu\glTransformFeedbackBufferRange`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9179)
- [`image\gpu\glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9180)
- [`image\gpu\glTransformFeedbackVaryings`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9181)
- [`image\gpu\glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9182)
- [`image\gpu\glTransformFeedbackVaryingsNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9183)

<a id="purpose-surfaces"></a>
## Вычисление поверхностей и tessellation

- [`image\gpu\glDeformSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7030)
- [`image\gpu\glDeformationMap3dSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7031)
- [`image\gpu\glDeformationMap3fSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7032)
- [`image\gpu\glEvalCoord1d`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7225)
- [`image\gpu\glEvalCoord1dv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7226)
- [`image\gpu\glEvalCoord1f`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7227)
- [`image\gpu\glEvalCoord1fv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7228)
- [`image\gpu\glEvalCoord1xOES`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7229)
- [`image\gpu\glEvalCoord1xvOES`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7230)
- [`image\gpu\glEvalCoord2d`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7231)
- [`image\gpu\glEvalCoord2dv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7232)
- [`image\gpu\glEvalCoord2f`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7233)
- [`image\gpu\glEvalCoord2fv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7234)
- [`image\gpu\glEvalCoord2xOES`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7235)
- [`image\gpu\glEvalCoord2xvOES`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7236)
- [`image\gpu\glEvalMapsNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7237)
- [`image\gpu\glEvalMesh1`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7238)
- [`image\gpu\glEvalMesh2`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7239)
- [`image\gpu\glEvalPoint1`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7240)
- [`image\gpu\glEvalPoint2`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7241)
- [`image\gpu\glEvaluateDepthValuesARB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7242)
- [`image\gpu\glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8034)
- [`image\gpu\glMap1d`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8059)
- [`image\gpu\glMap1f`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8060)
- [`image\gpu\glMap1xOES`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8061)
- [`image\gpu\glMap2d`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8062)
- [`image\gpu\glMap2f`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8063)
- [`image\gpu\glMap2xOES`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8064)
- [`image\gpu\glMapGrid1d`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8071)
- [`image\gpu\glMapGrid1f`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8072)
- [`image\gpu\glMapGrid1xOES`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8073)
- [`image\gpu\glMapGrid2d`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8074)
- [`image\gpu\glMapGrid2f`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8075)
- [`image\gpu\glMapGrid2xOES`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8076)
- [`image\gpu\glMapParameterfvNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8082)
- [`image\gpu\glMapParameterivNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8083)
- [`image\gpu\glPatchParameterfv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8404)
- [`image\gpu\glPatchParameteri`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8405)
- [`image\gpu\glPatchParameteriEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8406)
- [`image\gpu\glPatchParameteriOES`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8407)
- [`image\gpu\glReferencePlaneSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8747)
- [`image\gpu\glTessellationFactorAMD`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8950)
- [`image\gpu\glTessellationModeAMD`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8951)

<a id="purpose-interop"></a>
## Совместное использование видеоресурсов

- [`image\gpu\SDL_GDKResumeGPU`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4941) — Возобновить работу GPU на Xbox после события SDL_EVENT_WILL_ENTER_FOREGROUND.
- [`image\gpu\glBeginVideoCaptureNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6636)
- [`image\gpu\glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6688)
- [`image\gpu\glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6689)
- [`image\gpu\glEndVideoCaptureNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7224)
- [`image\gpu\glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7842)
- [`image\gpu\glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7843)
- [`image\gpu\glGetVideoCaptureStreamivNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7844)
- [`image\gpu\glGetVideoCaptureivNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7845)
- [`image\gpu\glLGPUInterlockNVX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8006)
- [`image\gpu\glPresentFrameDualFillNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8486)
- [`image\gpu\glPresentFrameKeyedNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8487)
- [`image\gpu\glVDPAUFiniNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9329)
- [`image\gpu\glVDPAUGetSurfaceivNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9330)
- [`image\gpu\glVDPAUInitNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9331)
- [`image\gpu\glVDPAUIsSurfaceNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9332)
- [`image\gpu\glVDPAUMapSurfacesNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9333)
- [`image\gpu\glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9334)
- [`image\gpu\glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9335)
- [`image\gpu\glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9336)
- [`image\gpu\glVDPAUSurfaceAccessNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9337)
- [`image\gpu\glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9338)
- [`image\gpu\glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9339)
- [`image\gpu\glVideoCaptureNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9704)
- [`image\gpu\glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9705)
- [`image\gpu\glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9706)
- [`image\gpu\glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9707)

<a id="purpose-selection"></a>
## Выбор объектов и идентификаторы

- [`image\gpu\glDeleteNamesAMD`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7045)
- [`image\gpu\glGenNamesAMD`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7369)
- [`image\gpu\glGenSymbolsEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7385)
- [`image\gpu\glInitNames`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7937)
- [`image\gpu\glLoadName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8038)
- [`image\gpu\glPassThrough`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8402)
- [`image\gpu\glPassThroughxOES`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8403)
- [`image\gpu\glPopName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8485)
- [`image\gpu\glPushName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8690)
- [`image\gpu\glRenderMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8751)
- [`image\gpu\glSelectBuffer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8873)

<a id="purpose-debug-text"></a>
## Отладочный текст

- [`image\gpu\sdtx_canvas`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2151)
- [`image\gpu\sdtx_color1i`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2152)
- [`image\gpu\sdtx_color3b`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2153)
- [`image\gpu\sdtx_color3f`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2154)
- [`image\gpu\sdtx_color4b`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2155)
- [`image\gpu\sdtx_color4f`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2156)
- [`image\gpu\sdtx_context_draw`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2157)
- [`image\gpu\sdtx_context_draw_layer`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2158)
- [`image\gpu\sdtx_crlf`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2159)
- [`image\gpu\sdtx_default_context`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2160)
- [`image\gpu\sdtx_destroy_context`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2161)
- [`image\gpu\sdtx_draw`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2162)
- [`image\gpu\sdtx_draw_layer`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2163)
- [`image\gpu\sdtx_font`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2164)
- [`image\gpu\sdtx_font_c64`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2165)
- [`image\gpu\sdtx_font_cpc`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2166)
- [`image\gpu\sdtx_font_kc853`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2167)
- [`image\gpu\sdtx_font_kc854`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2168)
- [`image\gpu\sdtx_font_oric`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2169)
- [`image\gpu\sdtx_font_z1013`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2170)
- [`image\gpu\sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2171)
- [`image\gpu\sdtx_get_context`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2172)
- [`image\gpu\sdtx_home`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2173)
- [`image\gpu\sdtx_layer`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2174)
- [`image\gpu\sdtx_make_context`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2175)
- [`image\gpu\sdtx_move`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2176)
- [`image\gpu\sdtx_move_x`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2177)
- [`image\gpu\sdtx_move_y`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2178)
- [`image\gpu\sdtx_origin`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2179)
- [`image\gpu\sdtx_pos`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2180)
- [`image\gpu\sdtx_pos_x`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2181)
- [`image\gpu\sdtx_pos_y`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2182)
- [`image\gpu\sdtx_printf`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2183)
- [`image\gpu\sdtx_putc`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2184)
- [`image\gpu\sdtx_putr`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2185)
- [`image\gpu\sdtx_puts`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2186)
- [`image\gpu\sdtx_set_context`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2187)
- [`image\gpu\sdtx_setup`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2188)
- [`image\gpu\sdtx_shutdown`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2189)
- [`image\gpu\sdtx_vprintf`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2190)

<a id="purpose-timing"></a>
## Время и счётчики кадров

- [`image\gpu\stm_diff`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2502)
- [`image\gpu\stm_laptime`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2503)
- [`image\gpu\stm_ms`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2504)
- [`image\gpu\stm_now`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2505)
- [`image\gpu\stm_ns`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2506)
- [`image\gpu\stm_round_to_common_refresh_rate`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2507)
- [`image\gpu\stm_sec`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2508)
- [`image\gpu\stm_setup`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2509)
- [`image\gpu\stm_since`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2510)
- [`image\gpu\stm_us`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2511)

<a id="purpose-arguments"></a>
## Параметры приложения

- [`image\gpu\sargs_boolean`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2119)
- [`image\gpu\sargs_equals`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2120)
- [`image\gpu\sargs_exists`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2121)
- [`image\gpu\sargs_find`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2122)
- [`image\gpu\sargs_isvalid`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2123)
- [`image\gpu\sargs_key_at`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2124)
- [`image\gpu\sargs_num_args`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2125)
- [`image\gpu\sargs_setup`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2126)
- [`image\gpu\sargs_shutdown`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2127)
- [`image\gpu\sargs_value`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2128)
- [`image\gpu\sargs_value_at`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2129)
- [`image\gpu\sargs_value_def`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2130)

<a id="example-capi_e48bd3f1f2923583"></a>
### Пример: `image\gpu\sargs_num_args`

Подсчёт двух переданных пар ключ/значение: alpha=1 и beta=2.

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

Условия примера:

- Соберите и подключите `SOKOL_ARGS_IMPL`, инициализируйте один изолированный экземпляр `sargs` с `argc = 3` и `argv = ["lmx-test","alpha=1","beta=2"]`, затем завершите его после вызова.
- Для этого точного количества используйте нативную платформу либо веб-пример с пустой строкой запроса URL: дополнительные аргументы URL меняют результат.

В проверке примера ожидается: `2`.

[Пример и проверка результата](../../docs/core_catalog/bindings/graphics_sokol.help.lmx)

[Все группы операторов](../operators.ru.md)
