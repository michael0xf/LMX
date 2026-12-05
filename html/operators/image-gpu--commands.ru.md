# Команды и графические pipeline

Команды и графические pipeline — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-commands"></a>
## Команды и графические pipeline

Pipeline объединяет настройки прохода, а командный буфер сохраняет последовательность действий для GPU. Подготовьте ресурсы, запишите команды в нужном порядке и отправьте их на выполнение.

<a id="family-commands-record"></a>
### Запись и отправка команд

- `image\gpu\glCreateStatesNV`
- `image\gpu\glDeleteStatesNV`
- `image\gpu\glGetCommandHeaderNV`
- `image\gpu\glIsStateNV`
- `image\gpu\glStateCaptureNV`
- `image\gpu\scb_destroy_cmdbuf`
- `image\gpu\scb_make_cmdbuf`
- `image\gpu\sg_commit`
- `image\gpu\sg_mtl_command_queue`
- `image\gpu\sg_mtl_compute_command_encoder`
- `image\gpu\sg_reset_state_cache`
- `image\gpu\sg_wgpu_command_encoder`
- `image\gpu\sgl_end`
- `image\gpu\sgl_num_commands`
- `image\gpu\SDL_AcquireGPUCommandBuffer` — Получить командный буфер.
- `image\gpu\SDL_CancelGPUCommandBuffer` — Отменить командный буфер.
- `image\gpu\SDL_SubmitGPUCommandBuffer` — Передать буфер команд на выполнение GPU.

<a id="family-commands-bindings"></a>
### Выбор ресурсов и состояния

- `image\gpu\glGetGraphicsResetStatus`
- `image\gpu\glGetGraphicsResetStatusARB`
- `image\gpu\glGetGraphicsResetStatusEXT`
- `image\gpu\glGetGraphicsResetStatusKHR`
- `image\gpu\scb_apply_bindings`
- `image\gpu\scb_reset`
- `image\gpu\sg_apply_bindings`

<a id="family-commands-query"></a>
### Чтение текущих параметров

- `image\gpu\glGetBooleanIndexedvEXT`
- `image\gpu\glGetBooleani_v`
- `image\gpu\glGetBooleanv`
- `image\gpu\glGetDoubleIndexedvEXT`
- `image\gpu\glGetDoublei_v`
- `image\gpu\glGetDoublei_vEXT`
- `image\gpu\glGetDoublev`
- `image\gpu\glGetFixedvOES`
- `image\gpu\glGetFloatIndexedvEXT`
- `image\gpu\glGetFloati_v`
- `image\gpu\glGetFloati_vEXT`
- `image\gpu\glGetFloati_vNV`
- `image\gpu\glGetFloati_vOES`
- `image\gpu\glGetFloatv`
- `image\gpu\glGetFragDataIndex`
- `image\gpu\glGetFragDataIndexEXT`
- `image\gpu\glGetHandleARB`
- `image\gpu\glGetInfoLogARB`
- `image\gpu\glGetInteger64i_v`
- `image\gpu\glGetInteger64v`
- `image\gpu\glGetInteger64vAPPLE`
- `image\gpu\glGetInteger64vEXT`
- `image\gpu\glGetIntegerIndexedvEXT`
- `image\gpu\glGetIntegeri_v`
- `image\gpu\glGetIntegeri_vEXT`
- `image\gpu\glGetIntegerui64i_vNV`
- `image\gpu\glGetIntegerui64vNV`
- `image\gpu\glGetIntegerv`
- `image\gpu\glGetInternalformati64v`
- `image\gpu\glGetInternalformativ`
- `image\gpu\glGetMapParameterfvNV`
- `image\gpu\glGetMapParameterivNV`
- `image\gpu\glGetMapdv`
- `image\gpu\glGetMapfv`
- `image\gpu\glGetMapiv`
- `image\gpu\glGetMapxvOES`
- `image\gpu\glGetMinmax`
- `image\gpu\glGetMinmaxEXT`
- `image\gpu\glGetMinmaxParameterfv`
- `image\gpu\glGetMinmaxParameterfvEXT`
- `image\gpu\glGetMinmaxParameteriv`
- `image\gpu\glGetMinmaxParameterivEXT`
- `image\gpu\glGetObjectParameterfvARB`
- `image\gpu\glGetObjectParameterivAPPLE`
- `image\gpu\glGetObjectParameterivARB`
- `image\gpu\glGetPerfCounterInfoINTEL`
- `image\gpu\glGetStageIndexNV`
- `image\gpu\glGetUnsignedBytei_vEXT`
- `image\gpu\glGetUnsignedBytevEXT`
- `image\gpu\glGetVideoi64vNV`
- `image\gpu\glGetVideoivNV`
- `image\gpu\glGetVideoui64vNV`
- `image\gpu\glGetVideouivNV`
- `image\gpu\glGetVkProcAddrNV`
- `image\gpu\glGetnMapdv`
- `image\gpu\glGetnMapdvARB`
- `image\gpu\glGetnMapfv`
- `image\gpu\glGetnMapfvARB`
- `image\gpu\glGetnMapiv`
- `image\gpu\glGetnMapivARB`
- `image\gpu\glGetnMinmax`
- `image\gpu\glGetnMinmaxARB`
- `image\gpu\glIsNameAMD`
- `image\gpu\sgl_get_context`

<a id="family-commands-lifetime"></a>
### Подготовка и завершение контекста

- `image\gpu\scb_setup`
- `image\gpu\scb_shutdown`
- `image\gpu\sg_alloc_view`
- `image\gpu\sg_dealloc_view`
- `image\gpu\sg_destroy_view`
- `image\gpu\sg_fail_view`
- `image\gpu\sg_init_view`
- `image\gpu\sg_make_view`
- `image\gpu\sg_setup`
- `image\gpu\sg_shutdown`
- `image\gpu\sg_uninit_view`
- `image\gpu\sgl_destroy_context`
- `image\gpu\sgl_make_context`
- `image\gpu\sgl_setup`
- `image\gpu\sgl_shutdown`

<a id="family-commands-storage"></a>
### Разрешение освобождения памяти объектов

- `image\gpu\glObjectPurgeableAPPLE`
- `image\gpu\glObjectUnpurgeableAPPLE`

<a id="family-commands-submit"></a>
### Отправка записанных команд

- `image\gpu\scb_submit`

<a id="family-commands-trace"></a>
### Наблюдение за вызовами

- `image\gpu\sg_install_trace_hooks`

<a id="family-commands-native"></a>
### Нативная очередь и кодировщик команд

- `image\gpu\sg_wgpu_compute_pass_encoder`
- `image\gpu\sg_wgpu_queue`

<a id="family-commands-context"></a>
### Контекст, слой и размер очереди

- `image\gpu\sgl_default_context`
- `image\gpu\sgl_defaults`
- `image\gpu\sgl_layer`
- `image\gpu\sgl_num_vertices`
- `image\gpu\sgl_set_context`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
