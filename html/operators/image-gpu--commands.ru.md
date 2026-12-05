# Команды и графические pipeline

Команды и графические pipeline — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `cb`, `command_buffer`, `desc` | Командный буфер либо описание его создания/отправки. |
| `state`, `states`, `n`, `size`, `tokenID`, `mode` | Объект/массив состояний, количество записей, размер команды и код её вида. |

- [`image\gpu\glCreateStatesNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67320)
- [`image\gpu\glDeleteStatesNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68097)
- [`image\gpu\glGetCommandHeaderNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73376)
- [`image\gpu\glIsStateNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81101)
- [`image\gpu\glStateCaptureNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94361)
- [`image\gpu\scb_destroy_cmdbuf`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4923)
- [`image\gpu\scb_make_cmdbuf`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5010)
- [`image\gpu\sg_commit`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6063)
- [`image\gpu\sg_mtl_command_queue`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6798)
- [`image\gpu\sg_mtl_compute_command_encoder`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6809)
- [`image\gpu\sg_reset_state_cache`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7488)
- [`image\gpu\sg_wgpu_command_encoder`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7629)
- [`image\gpu\sgl_end`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8093)
- [`image\gpu\sgl_num_commands`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8314)
- [`image\gpu\SDL_AcquireGPUCommandBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43360) — Получить командный буфер.
- [`image\gpu\SDL_CancelGPUCommandBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44050) — Отменить командный буфер.
- [`image\gpu\SDL_SubmitGPUCommandBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56137) — Передать буфер команд на выполнение GPU.

<a id="family-commands-bindings"></a>
### Выбор ресурсов и состояния

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cb`, `bindings` | Командный буфер и описание подключаемых vertex/index-буферов, изображений и sampler. |

- [`image\gpu\glGetGraphicsResetStatus`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74165)
- [`image\gpu\glGetGraphicsResetStatusARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74176)
- [`image\gpu\glGetGraphicsResetStatusEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74187)
- [`image\gpu\glGetGraphicsResetStatusKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74198)
- [`image\gpu\scb_apply_bindings`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4815)
- [`image\gpu\scb_reset`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5046)
- [`image\gpu\sg_apply_bindings`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5909)

<a id="family-commands-query"></a>
### Чтение текущих параметров

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target`, `pname`, `index`, `name`, `identifier`, `objectType`, `obj`, `program`, `query`, `queryId`, `counterId`, `video_slot`, `shadertype` | Объект/счётчик, его индекс и выбранное свойство. |
| `params`, `v`, `value`, `values`, `result`, `data`, `type`, `types`, `format`, `internalformat` | Выходное значение или массив; type/format задаёт представление результата. |
| `bufSize`, `maxLength`, `length`, `count`, `infoLog`, `counterName`, `counterNameLength`, `counterDesc`, `counterDescLength` | Буферы строк/журнала, их ёмкости и фактические длины/количества. |
| `counterOffset`, `counterDataSize`, `counterTypeEnum`, `counterDataTypeEnum`, `rawCounterMaxValue` | Выходное описание счётчика: положение/размер в записи, вид, тип данных и максимальное исходное значение. |
| `reset` | Разрешение обнулить накопленные данные после чтения. |

- [`image\gpu\glGetBooleanIndexedvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72963)
- [`image\gpu\glGetBooleani_v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72977)
- [`image\gpu\glGetBooleanv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72991)
- [`image\gpu\glGetDoubleIndexedvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73684)
- [`image\gpu\glGetDoublei_v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73698)
- [`image\gpu\glGetDoublei_vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73712)
- [`image\gpu\glGetDoublev`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73726)
- [`image\gpu\glGetFixedvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73833)
- [`image\gpu\glGetFloatIndexedvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73846)
- [`image\gpu\glGetFloati_v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73860)
- [`image\gpu\glGetFloati_vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73874)
- [`image\gpu\glGetFloati_vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73888)
- [`image\gpu\glGetFloati_vOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73902)
- [`image\gpu\glGetFloatv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73916)
- [`image\gpu\glGetFragDataIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73941)
- [`image\gpu\glGetFragDataIndexEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73954)
- [`image\gpu\glGetHandleARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74209)
- [`image\gpu\glGetInfoLogARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74383)
- [`image\gpu\glGetInteger64i_v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74409)
- [`image\gpu\glGetInteger64v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74423)
- [`image\gpu\glGetInteger64vAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74436)
- [`image\gpu\glGetInteger64vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74449)
- [`image\gpu\glGetIntegerIndexedvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74462)
- [`image\gpu\glGetIntegeri_v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74476)
- [`image\gpu\glGetIntegeri_vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74490)
- [`image\gpu\glGetIntegerui64i_vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74504)
- [`image\gpu\glGetIntegerui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74518)
- [`image\gpu\glGetIntegerv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74531)
- [`image\gpu\glGetInternalformati64v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74561)
- [`image\gpu\glGetInternalformativ`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74577)
- [`image\gpu\glGetMapParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74795)
- [`image\gpu\glGetMapParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74809)
- [`image\gpu\glGetMapdv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74823)
- [`image\gpu\glGetMapfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74837)
- [`image\gpu\glGetMapiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74851)
- [`image\gpu\glGetMapxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74865)
- [`image\gpu\glGetMinmax`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74951)
- [`image\gpu\glGetMinmaxEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74967)
- [`image\gpu\glGetMinmaxParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74983)
- [`image\gpu\glGetMinmaxParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74997)
- [`image\gpu\glGetMinmaxParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75011)
- [`image\gpu\glGetMinmaxParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75025)
- [`image\gpu\glGetObjectParameterfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75678)
- [`image\gpu\glGetObjectParameterivAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75692)
- [`image\gpu\glGetObjectParameterivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75707)
- [`image\gpu\glGetPerfCounterInfoINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75970)
- [`image\gpu\glGetStageIndexNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77394)
- [`image\gpu\glGetUnsignedBytei_vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78512)
- [`image\gpu\glGetUnsignedBytevEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78526)
- [`image\gpu\glGetVideoi64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79119)
- [`image\gpu\glGetVideoivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79133)
- [`image\gpu\glGetVideoui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79147)
- [`image\gpu\glGetVideouivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79161)
- [`image\gpu\glGetVkProcAddrNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79175)
- [`image\gpu\glGetnMapdv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79315)
- [`image\gpu\glGetnMapdvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79330)
- [`image\gpu\glGetnMapfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79345)
- [`image\gpu\glGetnMapfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79360)
- [`image\gpu\glGetnMapiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79375)
- [`image\gpu\glGetnMapivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79390)
- [`image\gpu\glGetnMinmax`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79405)
- [`image\gpu\glGetnMinmaxARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79422)
- [`image\gpu\glIsNameAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80842)
- [`image\gpu\sgl_get_context`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8132)

<a id="family-commands-lifetime"></a>
### Подготовка и завершение контекста

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `desc`, `view` | Контекст графической подсистемы, его настройки или представление ресурса. Setup/Make получает описание; Destroy/Shutdown завершает соответствующее состояние. |

- [`image\gpu\scb_setup`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5058)
- [`image\gpu\scb_shutdown`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5070)
- [`image\gpu\sg_alloc_view`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5898)
- [`image\gpu\sg_dealloc_view`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6264)
- [`image\gpu\sg_destroy_view`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6336)
- [`image\gpu\sg_fail_view`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6511)
- [`image\gpu\sg_init_view`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6648)
- [`image\gpu\sg_make_view`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6786)
- [`image\gpu\sg_setup`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7523)
- [`image\gpu\sg_shutdown`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7535)
- [`image\gpu\sg_uninit_view`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7617)
- [`image\gpu\sgl_destroy_context`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8024)
- [`image\gpu\sgl_make_context`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8233)
- [`image\gpu\sgl_setup`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8509)
- [`image\gpu\sgl_shutdown`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8521)

<a id="family-commands-storage"></a>
### Разрешение освобождения памяти объектов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `objectType`, `name` | Вид объекта и его идентификатор. |
| `option` | Режим, разрешающий освобождение backing storage либо задающий требование восстановления его содержимого. Возвращаемое состояние сообщает, сохранились ли данные. |

- [`image\gpu\glObjectPurgeableAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86888)
- [`image\gpu\glObjectUnpurgeableAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86902)

<a id="family-commands-submit"></a>
### Отправка записанных команд

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cb` | Командный буфер с ранее записанными командами для отправки GPU. |

- [`image\gpu\scb_submit`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5081)

<a id="family-commands-trace"></a>
### Наблюдение за вызовами

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `trace_hooks` | Структура обработчиков трассировки вызовов Sokol. Установка возвращает предыдущий набор обработчиков. |

- [`image\gpu\sg_install_trace_hooks`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6661)

<a id="family-commands-native"></a>
### Нативная очередь и кодировщик команд

**Аргументы**

Аргументов нет: методы возвращают очередь WebGPU или кодировщик текущего compute-pass из активного контекста Sokol.

- [`image\gpu\sg_wgpu_compute_pass_encoder`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7640)
- [`image\gpu\sg_wgpu_queue`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7734)

<a id="family-commands-context"></a>
### Контекст, слой и размер очереди

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `layer_id` | Контекст или номер слоя, для которого запрашивается состояние очереди либо выполняется рисование. |

- [`image\gpu\sgl_default_context`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7990)
- [`image\gpu\sgl_defaults`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8001)
- [`image\gpu\sgl_layer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8143)
- [`image\gpu\sgl_num_vertices`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8325)
- [`image\gpu\sgl_set_context`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8497)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
