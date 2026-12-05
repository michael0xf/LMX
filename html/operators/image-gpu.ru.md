# Графика и GPU

Графика и GPU — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Устройства, контексты и поверхности — 1](image-gpu--context-01.ru.md) | 300 |
| [Устройства, контексты и поверхности — 2](image-gpu--context-02.ru.md) | 20 |
| [Буферы и передача данных](image-gpu--buffers.ru.md) | 160 |
| [Текстуры, изображения и sampler — 1](image-gpu--textures-01.ru.md) | 300 |
| [Текстуры, изображения и sampler — 2](image-gpu--textures-02.ru.md) | 301 |
| [Текстуры, изображения и sampler — 3](image-gpu--textures-03.ru.md) | 63 |
| [Шейдеры, программы и uniform — 1](image-gpu--shaders-01.ru.md) | 301 |
| [Шейдеры, программы и uniform — 2](image-gpu--shaders-02.ru.md) | 259 |
| [Вершины и атрибуты — 1](image-gpu--vertices-01.ru.md) | 324 |
| [Вершины и атрибуты — 2](image-gpu--vertices-02.ru.md) | 284 |
| [Кадровые буферы и render targets](image-gpu--framebuffers.ru.md) | 157 |
| [Координаты и преобразования](image-gpu--transforms.ru.md) | 150 |
| [Цвет, глубина и raster state — 1](image-gpu--raster-state-01.ru.md) | 283 |
| [Цвет, глубина и raster state — 2](image-gpu--raster-state-02.ru.md) | 62 |
| [Рисование и dispatch — 1](image-gpu--drawing-01.ru.md) | 249 |
| [Рисование и dispatch — 2](image-gpu--drawing-02.ru.md) | 37 |
| [Команды и графические pipeline](image-gpu--commands.ru.md) | 114 |
| [Обработка пикселей и свёртки](image-gpu--image-processing.ru.md) | 113 |
| [Синхронизация GPU](image-gpu--synchronization.ru.md) | 87 |
| [Запросы состояния и результатов](image-gpu--queries.ru.md) | 164 |
| [Диагностика и сведения о реализации](image-gpu--diagnostics.ru.md) | 61 |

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

Загрузка отделяет запрос ресурса от обработки поступивших данных. Настройте загрузчик, отправьте запрос, регулярно продвигайте его работу и сохраняйте принимающий буфер до завершения запроса.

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
## Геометрические примитивы

Генераторы примитивов заполняют массивы вершин и индексов. Сначала определите необходимые размеры, затем передайте память для выбранной формы: плоскости, куба, сферы, цилиндра или тора.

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
## Запись результатов обработки вершин

Transform feedback записывает выходы обработки вершин в буферы. Выберите сохраняемые значения и целевые буферы, задайте границы записи и используйте полученные данные в последующих командах.

<a id="family-feedback-primitive-feedback"></a>
### Буфер описания обработанных примитивов

- `image\gpu\glFeedbackBuffer`
- `image\gpu\glFeedbackBufferxOES`

<a id="family-feedback-capture"></a>
### Управление записью результатов вершин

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
### Выбор выходов и целевых буферов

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
### Рисование записанных результатов

- `image\gpu\glDrawTransformFeedback`
- `image\gpu\glDrawTransformFeedbackEXT`
- `image\gpu\glDrawTransformFeedbackInstanced`
- `image\gpu\glDrawTransformFeedbackInstancedEXT`
- `image\gpu\glDrawTransformFeedbackNV`
- `image\gpu\glDrawTransformFeedbackStream`
- `image\gpu\glDrawTransformFeedbackStreamInstanced`

<a id="family-feedback-objects"></a>
### Объекты transform feedback и их состояние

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
## Вычисление поверхностей и tessellation

Эти операции задают параметрические поверхности и параметры их разбиения. Контрольные точки описывают форму, а выбранный режим определяет получение примитивов для рисования.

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
## Совместное использование видеоресурсов

Совместное использование ресурсов связывает графический объект с памятью или изображением другой подсистемы. Владение, формат и синхронизация сохраняются на границе такого обмена.

- `image\gpu\SDL_GDKResumeGPU` — Возобновить работу GPU на Xbox после события SDL_EVENT_WILL_ENTER_FOREGROUND.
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
## Выбор объектов и идентификаторы

Операции выбора связывают нарисованные объекты с числовыми именами. Имена и результат выбора позволяют определить, какие объекты попали в интересующую область.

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
## Отладочный текст

Отладочный текст строится из символов выбранного шрифта и отправляется на рисование вместе с остальными командами. Можно отдельно задать цвет, положение курсора и размер текстового холста.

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
## Время и счётчики кадров

Счётчики времени измеряют интервалы, а сведения о кадрах помогают связать их с циклом приложения. Сохраните два отсчёта одной шкалы и преобразуйте их разность в нужную единицу времени.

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
## Параметры приложения

Аргументы приложения доступны как пары ключ–значение. После настройки разбора можно перечислять пары, проверять наличие ключа и получать его значение.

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

[Пример на LMX](../../docs/core_catalog/bindings/graphics_sokol.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_sokol.help.lmx#L60)

[Все группы операторов](../operators.ru.md)
