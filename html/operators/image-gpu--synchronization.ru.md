# Синхронизация GPU

Синхронизация GPU — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L28087) — Получить настройку вертикальной синхронизации средства отрисовки.
- [`image\gpu\QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L27335) — Проверить состояние объекта синхронизации fence.
- [`image\gpu\ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L27340) — Освободить fence, полученный через `SDL_SubmitGPUCommandBufferAndAcquireFence`.
- [`image\gpu\SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L7322) — Переключить VSync заданного рендерера.
- [`image\gpu\SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L26928) — Передать буфер команд на выполнение GPU и получить связанный с ним fence.
- [`image\gpu\WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L7161) — Заблокировать поток до срабатывания указанных объектов синхронизации fence.
- [`image\gpu\WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L27249) — Заблокировать поток до завершения всей работы GPU.
- [`image\gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L5445)
- [`image\gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L5478)
- [`image\gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L5359)
- [`image\gpu\glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L7097)
- [`image\gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L7102)
- [`image\gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L24622)
- [`image\gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L8299)
- [`image\gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L4790)
- [`image\gpu\glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L4795)
- [`image\gpu\glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L26354)
- [`image\gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L26359)
- [`image\gpu\glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L29547)
- [`image\gpu\glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29552)
- [`image\gpu\glFinish`](../../docs/core_catalog/bindings/image.lm2#L24687)
- [`image\gpu\glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L27569)
- [`image\gpu\glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29764)
- [`image\gpu\glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L29769)
- [`image\gpu\glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8808)
- [`image\gpu\glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L24692)
- [`image\gpu\glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L4800)
- [`image\gpu\glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L4805)
- [`image\gpu\glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L20193)
- [`image\gpu\glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L7029)
- [`image\gpu\glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L7034)
- [`image\gpu\glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L15051)
- [`image\gpu\glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29774)
- [`image\gpu\glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L29779)
- [`image\gpu\glIsSync`](../../docs/core_catalog/bindings/image.lm2#L26364)
- [`image\gpu\glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L26369)
- [`image\gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L31478)
- [`image\gpu\glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L27574)
- [`image\gpu\glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29784)
- [`image\gpu\glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L29805)
- [`image\gpu\glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L26494)
- [`image\gpu\glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L32074)
- [`image\gpu\glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29789)
- [`image\gpu\glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L29794)
- [`image\gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L22180)
- [`image\gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L12338)
- [`image\gpu\glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L7107)
- [`image\gpu\glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L7112)
- [`image\gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L26509)

<a id="family-synchronization-barrier"></a>
### Барьеры памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `barriers` | Маска видов последующего доступа, для которых должны стать видимыми предшествующие записи GPU. |

- [`image\gpu\glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L24602)
- [`image\gpu\glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L24607)
- [`image\gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L24717)
- [`image\gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L24722)
- [`image\gpu\glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L29224)
- [`image\gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L29229)
- [`image\gpu\glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L29234)
- [`image\gpu\glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L24772)
- [`image\gpu\glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L24872)
- [`image\gpu\glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L24877)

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

- [`image\gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L15063)
- [`image\gpu\glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L5081)
- [`image\gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L5086)
- [`image\gpu\glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L5091)
- [`image\gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L21022)
- [`image\gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L21027)
- [`image\gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L17435)
- [`image\gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L20998)
- [`image\gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L21010)
- [`image\gpu\glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L31383)
- [`image\gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L13793)
- [`image\gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L21032)
- [`image\gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L21037)
- [`image\gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L22165)
- [`image\gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L12325)
- [`image\gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L26504)

<a id="family-synchronization-submission"></a>
### Отправка и видимость команд

**Аргументы**

Flush отправляет накопленные команды, Finish ожидает их завершения; эти варианты OpenGL не принимают аргументов.

| Параметры | Назначение и использование |
| --- | --- |
| `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `buffer`, `target`, `offset`, `size`, `length`, `pointer` | Буфер или адрес клиентской памяти и диапазон, для которого публикуются/проверяются изменения; смещения и длины — в байтах. |

- [`image\gpu\FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L27811) — Отправить отложенные команды и состояние контекста отрисовки на выполнение.
- [`image\gpu\glFlush`](../../docs/core_catalog/bindings/image.lm2#L24697)
- [`image\gpu\glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L14810)
- [`image\gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L14827)
- [`image\gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L14815)
- [`image\gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L14683)
- [`image\gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L14688)
- [`image\gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L31559)
- [`image\gpu\glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L24702)
- [`image\gpu\glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L31564)
- [`image\gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L4666)
- [`image\gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L24707)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
