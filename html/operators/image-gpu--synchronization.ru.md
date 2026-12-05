# Синхронизация GPU

Синхронизация GPU — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-synchronization"></a>
## Синхронизация GPU

Отправка команды и завершение её работы происходят в разные моменты. Fence отмечает завершение предшествующей работы; проверка состояния позволяет продолжать другую работу, а ожидание нужно перед чтением зависимого результата.

Например, после SDL_DownloadFromGPUBuffer отправьте командный буфер с получением fence. Читайте выгруженные данные после сигнала этого fence, затем освободите fence.

<a id="family-synchronization-fence"></a>
### Fence и ожидание завершения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `timeout`, `wait_all` | В ClientWaitSync timeout ограничивает ожидание CPU в наносекундах; WaitSync ставит ожидание в очередь GPU с timeout = TIMEOUT_IGNORED. wait_all требует готовности всех SDL fence, иначе достаточно одного. |
| `device`, `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `sync`, `fence`, `fences`, `semaphore`, `object`, `name`, `event`, `context`, `external_sync` | Объект синхронизации: fence отмечает завершение предшествующих команд, semaphore связывает очереди. Массивы задают несколько объектов ожидания/сигнала. |
| `command_buffer`, `condition`, `flags` | Отправляемый командный буфер, условие сигнала и флаги ожидания/создания. |
| `n`, `count`, `num_fences`, `fenceObjectCount`, `fenceValueArray`, `semaphoreArray`, `values` | Число объектов и массив значений для timeline/semaphore-ожидания. |
| `buffers`, `textures`, `numBufferBarriers`, `numTextureBarriers`, `srcLayouts` | Ресурсы, доступ к которым упорядочивает семафор, их количество и исходные layout текстур. |
| `waitSemaphoreArray`, `waitSemaphoreCount`, `waitValueArray`, `signalSemaphoreArray`, `signalSemaphoreCount`, `signalValueArray` | Семафоры и значения ожидания перед отправкой, затем семафоры и значения сигнала после неё. |
| `vkFence`, `vkSemaphore`, `external_sync_type` | Нативный Vulkan fence/semaphore и тип импортируемого объекта синхронизации. |
| `readGpu`, `srcGpu`, `signalGpu`, `waitGpu`, `waitGpuMask`, `dstGpuMask`, `writeGpuMask` | GPU чтения, сигнала или ожидания; маски задают несколько GPU. |
| `readBuffer`, `writeBuffer`, `readOffset`, `writeOffset`, `size`, `length`, `markerp` | Диапазоны копируемых буферов в байтах и выходное место маркера завершения. |
| `srcName`, `dstName`, `texture`, `srcTarget`, `dstTarget`, `srcLevel`, `dstLevel`, `srcX`, `srcY`, `srcZ`, `dstX`, `dstY`, `dstZ`, `srcWidth`, `srcHeight`, `srcDepth` | Исходная и целевая текстуры, mip-уровни и копируемые 3D-области. |
| `pname`, `params`, `vsync` | Выбранное свойство sync или интервал синхронизации обмена кадров. |

- [`image\gpu\SDL_GetRenderVSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49508) — Получить настройку вертикальной синхронизации средства отрисовки.
- [`image\gpu\SDL_QueryGPUFence`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52515) — Проверить состояние объекта синхронизации fence.
- [`image\gpu\SDL_ReleaseGPUFence`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52972) — Освободить fence, полученный через `SDL_SubmitGPUCommandBufferAndAcquireFence`.
- [`image\gpu\SDL_SetRenderVSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55031) — Переключить VSync заданного рендерера.
- [`image\gpu\SDL_SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56149) — Передать буфер команд на выполнение GPU и получить связанный с ним fence.
- [`image\gpu\SDL_WaitForGPUFences`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56811) — Заблокировать поток до срабатывания указанных объектов синхронизации fence.
- [`image\gpu\SDL_WaitForGPUIdle`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56826) — Заблокировать поток до завершения всей работы GPU.
- [`image\gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61370)
- [`image\gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61394)
- [`image\gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64024)
- [`image\gpu\glClientWaitSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64038)
- [`image\gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64052)
- [`image\gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67191)
- [`image\gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67333)
- [`image\gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67737)
- [`image\gpu\glDeleteFencesNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67750)
- [`image\gpu\glDeleteSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68110)
- [`image\gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68122)
- [`image\gpu\glFenceSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70762)
- [`image\gpu\glFenceSyncAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70775)
- [`image\gpu\glFinish`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70803)
- [`image\gpu\glFinishAsyncSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70814)
- [`image\gpu\glFinishFenceAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70826)
- [`image\gpu\glFinishFenceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70838)
- [`image\gpu\glFinishObjectAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70850)
- [`image\gpu\glFinishTextureSUNX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70863)
- [`image\gpu\glGenFencesAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72197)
- [`image\gpu\glGenFencesNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72210)
- [`image\gpu\glGetFenceivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73779)
- [`image\gpu\glGetSynciv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77459)
- [`image\gpu\glGetSyncivAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77475)
- [`image\gpu\glImportSyncEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80154)
- [`image\gpu\glIsFenceAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80746)
- [`image\gpu\glIsFenceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80758)
- [`image\gpu\glIsSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81113)
- [`image\gpu\glIsSyncAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81125)
- [`image\gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85566)
- [`image\gpu\glPollAsyncSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87941)
- [`image\gpu\glSetFenceAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93893)
- [`image\gpu\glSetFenceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93905)
- [`image\gpu\glSignalVkFenceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94226)
- [`image\gpu\glSyncTextureINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94704)
- [`image\gpu\glTestFenceAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94907)
- [`image\gpu\glTestFenceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94919)
- [`image\gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105972)
- [`image\gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105989)
- [`image\gpu\glWaitSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106004)
- [`image\gpu\glWaitSyncAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106018)
- [`image\gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106032)

<a id="family-synchronization-barrier"></a>
### Барьеры памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `barriers` | Маска видов последующего доступа, для которых должны стать видимыми предшествующие записи GPU. |

- [`image\gpu\glBlendBarrierKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62590)
- [`image\gpu\glBlendBarrierNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62601)
- [`image\gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71520)
- [`image\gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71531)
- [`image\gpu\glMemoryBarrier`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82989)
- [`image\gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83001)
- [`image\gpu\glMemoryBarrierEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83013)
- [`image\gpu\glMulticastBarrierNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85349)
- [`image\gpu\glTextureBarrier`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97376)
- [`image\gpu\glTextureBarrierNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97387)

<a id="family-synchronization-interop"></a>
### Внешняя память и семафоры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `semaphore`, `semaphores`, `name` | Объект синхронизации: fence отмечает завершение предшествующих команд, semaphore связывает очереди. Массивы задают несколько объектов ожидания/сигнала. |
| `memory`, `fd`, `handle`, `handleType`, `key`, `vkSemaphore` | Импортируемая память/семафор: нативный дескриптор/handle, его тип и ключ keyed-mutex. |
| `buffers`, `textures`, `numBufferBarriers`, `numTextureBarriers`, `dstLayouts` | Буферы/текстуры, защищённые семафором, их количество и требуемые layout текстур после сигнала. |
| `n`, `fenceObjectCount`, `semaphoreArray`, `fenceValueArray` | Число семафоров и соответствующие им timeline-значения. |
| `timeout` | Предел ожидания keyed-mutex, измеряемый в миллисекундах. |
| `signalGpu`, `pname`, `params` | GPU, подающий сигнал, либо выбранное свойство семафора и его значение. |

- [`image\gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61052)
- [`image\gpu\glCreateSemaphoresNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67242)
- [`image\gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68072)
- [`image\gpu\glGenSemaphoresEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72468)
- [`image\gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77216)
- [`image\gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77230)
- [`image\gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80112)
- [`image\gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80126)
- [`image\gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80140)
- [`image\gpu\glIsSemaphoreEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81077)
- [`image\gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92063)
- [`image\gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93827)
- [`image\gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93841)
- [`image\gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94194)
- [`image\gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94211)
- [`image\gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94238)

<a id="family-synchronization-submission"></a>
### Отправка и видимость команд

**Аргументы**

Flush отправляет накопленные команды, Finish ожидает их завершения; эти варианты OpenGL не принимают аргументов.

| Параметры | Назначение и использование |
| --- | --- |
| `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `buffer`, `target`, `offset`, `size`, `length`, `pointer` | Буфер или адрес клиентской памяти и диапазон, для которого публикуются/проверяются изменения; смещения и длины — в байтах. |

- [`image\gpu\SDL_FlushRenderer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45927) — Отправить отложенные команды и состояние контекста отрисовки на выполнение.
- [`image\gpu\glFlush`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70874)
- [`image\gpu\glFlushMappedBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70885)
- [`image\gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70899)
- [`image\gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70913)
- [`image\gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70927)
- [`image\gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70941)
- [`image\gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70955)
- [`image\gpu\glFlushRasterSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70967)
- [`image\gpu\glFlushStaticDataIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70978)
- [`image\gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70990)
- [`image\gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71003)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
