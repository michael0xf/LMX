# Команды и графические pipeline

Команды и графические pipeline — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L70158) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\glCreateStatesNV`](../../docs/core_catalog/bindings/image.lm2#L78700)
- [`image\gpu\glDeleteStatesNV`](../../docs/core_catalog/bindings/image.lm2#L78756)
- [`image\gpu\glGetCommandHeaderNV`](../../docs/core_catalog/bindings/image.lm2#L79138)
- [`image\gpu\glIsStateNV`](../../docs/core_catalog/bindings/image.lm2#L79682)
- [`image\gpu\glStateCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L80604)
- [`image\gpu\scb_destroy_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L81560)
- [`image\gpu\scb_make_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L81566)
- [`image\gpu\sg_commit`](../../docs/core_catalog/bindings/image.lm2#L81656)
- [`image\gpu\sg_mtl_command_queue`](../../docs/core_catalog/bindings/image.lm2#L81716)
- [`image\gpu\sg_mtl_compute_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L81717)
- [`image\gpu\sg_reset_state_cache`](../../docs/core_catalog/bindings/image.lm2#L81774)
- [`image\gpu\sg_wgpu_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L81786)
- [`image\gpu\sgl_end`](../../docs/core_catalog/bindings/image.lm2#L81825)
- [`image\gpu\sgl_num_commands`](../../docs/core_catalog/bindings/image.lm2#L81843)
- [`image\gpu\AcquireGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L77914) — Получить командный буфер.
- [`image\gpu\CancelGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L77935) — Отменить командный буфер.
- [`image\gpu\SubmitGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L78102) — Передать буфер команд на выполнение GPU.

<a id="family-commands-bindings"></a>
### Выбор ресурсов и состояния

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cb`, `bindings` | Командный буфер и описание подключаемых vertex/index-буферов, изображений и sampler. |

- [`image\gpu\glGetGraphicsResetStatus`](../../docs/core_catalog/bindings/image.lm2#L79193)
- [`image\gpu\glGetGraphicsResetStatusARB`](../../docs/core_catalog/bindings/image.lm2#L79194)
- [`image\gpu\glGetGraphicsResetStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L79195)
- [`image\gpu\glGetGraphicsResetStatusKHR`](../../docs/core_catalog/bindings/image.lm2#L79196)
- [`image\gpu\scb_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L81553)
- [`image\gpu\scb_reset`](../../docs/core_catalog/bindings/image.lm2#L81569)
- [`image\gpu\sg_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L81645)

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

- [`image\gpu\glGetBooleanIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L79109)
- [`image\gpu\glGetBooleani_v`](../../docs/core_catalog/bindings/image.lm2#L79110)
- [`image\gpu\glGetBooleanv`](../../docs/core_catalog/bindings/image.lm2#L79111)
- [`image\gpu\glGetDoubleIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L79158)
- [`image\gpu\glGetDoublei_v`](../../docs/core_catalog/bindings/image.lm2#L79159)
- [`image\gpu\glGetDoublei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L79160)
- [`image\gpu\glGetDoublev`](../../docs/core_catalog/bindings/image.lm2#L79161)
- [`image\gpu\glGetFixedvOES`](../../docs/core_catalog/bindings/image.lm2#L79169)
- [`image\gpu\glGetFloatIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L79170)
- [`image\gpu\glGetFloati_v`](../../docs/core_catalog/bindings/image.lm2#L79171)
- [`image\gpu\glGetFloati_vEXT`](../../docs/core_catalog/bindings/image.lm2#L79172)
- [`image\gpu\glGetFloati_vNV`](../../docs/core_catalog/bindings/image.lm2#L79173)
- [`image\gpu\glGetFloati_vOES`](../../docs/core_catalog/bindings/image.lm2#L79174)
- [`image\gpu\glGetFloatv`](../../docs/core_catalog/bindings/image.lm2#L79175)
- [`image\gpu\glGetFragDataIndex`](../../docs/core_catalog/bindings/image.lm2#L79177)
- [`image\gpu\glGetFragDataIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L79178)
- [`image\gpu\glGetHandleARB`](../../docs/core_catalog/bindings/image.lm2#L79197)
- [`image\gpu\glGetInfoLogARB`](../../docs/core_catalog/bindings/image.lm2#L79209)
- [`image\gpu\glGetInteger64i_v`](../../docs/core_catalog/bindings/image.lm2#L79211)
- [`image\gpu\glGetInteger64v`](../../docs/core_catalog/bindings/image.lm2#L79212)
- [`image\gpu\glGetInteger64vAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79213)
- [`image\gpu\glGetInteger64vEXT`](../../docs/core_catalog/bindings/image.lm2#L79214)
- [`image\gpu\glGetIntegerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L79215)
- [`image\gpu\glGetIntegeri_v`](../../docs/core_catalog/bindings/image.lm2#L79216)
- [`image\gpu\glGetIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L79217)
- [`image\gpu\glGetIntegerui64i_vNV`](../../docs/core_catalog/bindings/image.lm2#L79218)
- [`image\gpu\glGetIntegerui64vNV`](../../docs/core_catalog/bindings/image.lm2#L79219)
- [`image\gpu\glGetIntegerv`](../../docs/core_catalog/bindings/image.lm2#L79220)
- [`image\gpu\glGetInternalformati64v`](../../docs/core_catalog/bindings/image.lm2#L79222)
- [`image\gpu\glGetInternalformativ`](../../docs/core_catalog/bindings/image.lm2#L79223)
- [`image\gpu\glGetMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79238)
- [`image\gpu\glGetMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L79239)
- [`image\gpu\glGetMapdv`](../../docs/core_catalog/bindings/image.lm2#L79240)
- [`image\gpu\glGetMapfv`](../../docs/core_catalog/bindings/image.lm2#L79241)
- [`image\gpu\glGetMapiv`](../../docs/core_catalog/bindings/image.lm2#L79242)
- [`image\gpu\glGetMapxvOES`](../../docs/core_catalog/bindings/image.lm2#L79243)
- [`image\gpu\glGetMinmax`](../../docs/core_catalog/bindings/image.lm2#L79249)
- [`image\gpu\glGetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L79250)
- [`image\gpu\glGetMinmaxParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79251)
- [`image\gpu\glGetMinmaxParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79252)
- [`image\gpu\glGetMinmaxParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79253)
- [`image\gpu\glGetMinmaxParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79254)
- [`image\gpu\glGetObjectParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L79298)
- [`image\gpu\glGetObjectParameterivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79299)
- [`image\gpu\glGetObjectParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L79300)
- [`image\gpu\glGetPerfCounterInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L79318)
- [`image\gpu\glGetStageIndexNV`](../../docs/core_catalog/bindings/image.lm2#L79416)
- [`image\gpu\glGetUnsignedBytei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L79494)
- [`image\gpu\glGetUnsignedBytevEXT`](../../docs/core_catalog/bindings/image.lm2#L79495)
- [`image\gpu\glGetVideoi64vNV`](../../docs/core_catalog/bindings/image.lm2#L79537)
- [`image\gpu\glGetVideoivNV`](../../docs/core_catalog/bindings/image.lm2#L79538)
- [`image\gpu\glGetVideoui64vNV`](../../docs/core_catalog/bindings/image.lm2#L79539)
- [`image\gpu\glGetVideouivNV`](../../docs/core_catalog/bindings/image.lm2#L79540)
- [`image\gpu\glGetVkProcAddrNV`](../../docs/core_catalog/bindings/image.lm2#L79541)
- [`image\gpu\glGetnMapdv`](../../docs/core_catalog/bindings/image.lm2#L79550)
- [`image\gpu\glGetnMapdvARB`](../../docs/core_catalog/bindings/image.lm2#L79551)
- [`image\gpu\glGetnMapfv`](../../docs/core_catalog/bindings/image.lm2#L79552)
- [`image\gpu\glGetnMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L79553)
- [`image\gpu\glGetnMapiv`](../../docs/core_catalog/bindings/image.lm2#L79554)
- [`image\gpu\glGetnMapivARB`](../../docs/core_catalog/bindings/image.lm2#L79555)
- [`image\gpu\glGetnMinmax`](../../docs/core_catalog/bindings/image.lm2#L79556)
- [`image\gpu\glGetnMinmaxARB`](../../docs/core_catalog/bindings/image.lm2#L79557)
- [`image\gpu\glIsNameAMD`](../../docs/core_catalog/bindings/image.lm2#L79661)
- [`image\gpu\sgl_get_context`](../../docs/core_catalog/bindings/image.lm2#L81828)

<a id="family-commands-lifetime"></a>
### Подготовка и завершение контекста

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `desc`, `view` | Контекст графической подсистемы, его настройки или представление ресурса. Setup/Make получает описание; Destroy/Shutdown завершает соответствующее состояние. |

- [`image\gpu\scb_setup`](../../docs/core_catalog/bindings/image.lm2#L81570)
- [`image\gpu\scb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L81571)
- [`image\gpu\sg_alloc_view`](../../docs/core_catalog/bindings/image.lm2#L81644)
- [`image\gpu\sg_dealloc_view`](../../docs/core_catalog/bindings/image.lm2#L81673)
- [`image\gpu\sg_destroy_view`](../../docs/core_catalog/bindings/image.lm2#L81679)
- [`image\gpu\sg_fail_view`](../../docs/core_catalog/bindings/image.lm2#L81693)
- [`image\gpu\sg_init_view`](../../docs/core_catalog/bindings/image.lm2#L81704)
- [`image\gpu\sg_make_view`](../../docs/core_catalog/bindings/image.lm2#L81715)
- [`image\gpu\sg_setup`](../../docs/core_catalog/bindings/image.lm2#L81777)
- [`image\gpu\sg_shutdown`](../../docs/core_catalog/bindings/image.lm2#L81778)
- [`image\gpu\sg_uninit_view`](../../docs/core_catalog/bindings/image.lm2#L81785)
- [`image\gpu\sgl_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L81819)
- [`image\gpu\sgl_make_context`](../../docs/core_catalog/bindings/image.lm2#L81836)
- [`image\gpu\sgl_setup`](../../docs/core_catalog/bindings/image.lm2#L81858)
- [`image\gpu\sgl_shutdown`](../../docs/core_catalog/bindings/image.lm2#L81859)

<a id="family-commands-storage"></a>
### Разрешение освобождения памяти объектов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `objectType`, `name` | Вид объекта и его идентификатор. |
| `option` | Режим, разрешающий освобождение backing storage либо задающий требование восстановления его содержимого. Возвращаемое состояние сообщает, сохранились ли данные. |

- [`image\gpu\glObjectPurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80085)
- [`image\gpu\glObjectUnpurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80086)

<a id="family-commands-submit"></a>
### Отправка записанных команд

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cb` | Командный буфер с ранее записанными командами для отправки GPU. |

- [`image\gpu\scb_submit`](../../docs/core_catalog/bindings/image.lm2#L81572)

<a id="family-commands-trace"></a>
### Наблюдение за вызовами

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `trace_hooks` | Структура обработчиков трассировки вызовов Sokol. Установка возвращает предыдущий набор обработчиков. |

- [`image\gpu\sg_install_trace_hooks`](../../docs/core_catalog/bindings/image.lm2#L81705)

<a id="family-commands-native"></a>
### Нативная очередь и кодировщик команд

**Аргументы**

Аргументов нет: методы возвращают очередь WebGPU или кодировщик текущего compute-pass из активного контекста Sokol.

- [`image\gpu\sg_wgpu_compute_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L81787)
- [`image\gpu\sg_wgpu_queue`](../../docs/core_catalog/bindings/image.lm2#L81795)

<a id="family-commands-context"></a>
### Контекст, слой и размер очереди

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `layer_id` | Контекст или номер слоя, для которого запрашивается состояние очереди либо выполняется рисование. |

- [`image\gpu\sgl_default_context`](../../docs/core_catalog/bindings/image.lm2#L81816)
- [`image\gpu\sgl_defaults`](../../docs/core_catalog/bindings/image.lm2#L81817)
- [`image\gpu\sgl_layer`](../../docs/core_catalog/bindings/image.lm2#L81829)
- [`image\gpu\sgl_num_vertices`](../../docs/core_catalog/bindings/image.lm2#L81844)
- [`image\gpu\sgl_set_context`](../../docs/core_catalog/bindings/image.lm2#L81857)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
