# Синхронизация GPU

Синхронизация GPU — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L78010) — Получить настройку вертикальной синхронизации средства отрисовки.
- [`image\gpu\QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L78038) — Проверить состояние объекта синхронизации fence.
- [`image\gpu\ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L78041) — Освободить fence, полученный через `SDL_SubmitGPUCommandBufferAndAcquireFence`.
- [`image\gpu\SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L78093) — Переключить VSync заданного рендерера.
- [`image\gpu\SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L78103) — Передать буфер команд на выполнение GPU и получить связанный с ним fence.
- [`image\gpu\WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L78119) — Заблокировать поток до срабатывания указанных объектов синхронизации fence.
- [`image\gpu\WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L78120) — Заблокировать поток до завершения всей работы GPU.
- [`image\gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L78306)
- [`image\gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L78307)
- [`image\gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L78492)
- [`image\gpu\glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L78493)
- [`image\gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78494)
- [`image\gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L78690)
- [`image\gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L78701)
- [`image\gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78728)
- [`image\gpu\glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L78729)
- [`image\gpu\glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L78757)
- [`image\gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78758)
- [`image\gpu\glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L78951)
- [`image\gpu\glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78952)
- [`image\gpu\glFinish`](../../docs/core_catalog/bindings/image.lm2#L78954)
- [`image\gpu\glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L78955)
- [`image\gpu\glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78956)
- [`image\gpu\glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L78957)
- [`image\gpu\glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78958)
- [`image\gpu\glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L78959)
- [`image\gpu\glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79054)
- [`image\gpu\glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L79055)
- [`image\gpu\glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L79165)
- [`image\gpu\glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L79421)
- [`image\gpu\glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79422)
- [`image\gpu\glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L79608)
- [`image\gpu\glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79653)
- [`image\gpu\glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L79654)
- [`image\gpu\glIsSync`](../../docs/core_catalog/bindings/image.lm2#L79683)
- [`image\gpu\glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79684)
- [`image\gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L79995)
- [`image\gpu\glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L80160)
- [`image\gpu\glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80570)
- [`image\gpu\glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L80571)
- [`image\gpu\glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L80594)
- [`image\gpu\glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L80627)
- [`image\gpu\glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80643)
- [`image\gpu\glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L80644)
- [`image\gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L81411)
- [`image\gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L81412)
- [`image\gpu\glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L81413)
- [`image\gpu\glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L81414)
- [`image\gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L81415)

<a id="family-synchronization-barrier"></a>
### Барьеры памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `barriers` | Маска видов последующего доступа, для которых должны стать видимыми предшествующие записи GPU. |

- [`image\gpu\glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L78394)
- [`image\gpu\glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L78395)
- [`image\gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L79010)
- [`image\gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L79011)
- [`image\gpu\glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L79818)
- [`image\gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L79819)
- [`image\gpu\glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L79820)
- [`image\gpu\glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L79982)
- [`image\gpu\glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L80808)
- [`image\gpu\glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L80809)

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

- [`image\gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L78283)
- [`image\gpu\glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L78694)
- [`image\gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L78754)
- [`image\gpu\glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L79075)
- [`image\gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L79404)
- [`image\gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L79405)
- [`image\gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L79605)
- [`image\gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L79606)
- [`image\gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L79607)
- [`image\gpu\glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L79680)
- [`image\gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L80439)
- [`image\gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L80566)
- [`image\gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L80567)
- [`image\gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L80592)
- [`image\gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L80593)
- [`image\gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L80595)

<a id="family-synchronization-submission"></a>
### Отправка и видимость команд

**Аргументы**

Flush отправляет накопленные команды, Finish ожидает их завершения; эти варианты OpenGL не принимают аргументов.

| Параметры | Назначение и использование |
| --- | --- |
| `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `buffer`, `target`, `offset`, `size`, `length`, `pointer` | Буфер или адрес клиентской памяти и диапазон, для которого публикуются/проверяются изменения; смещения и длины — в байтах. |

- [`image\gpu\FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L77974) — Отправить отложенные команды и состояние контекста отрисовки на выполнение.
- [`image\gpu\glFlush`](../../docs/core_catalog/bindings/image.lm2#L78960)
- [`image\gpu\glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L78961)
- [`image\gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78962)
- [`image\gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L78963)
- [`image\gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L78964)
- [`image\gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L78965)
- [`image\gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L78966)
- [`image\gpu\glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L78967)
- [`image\gpu\glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L78968)
- [`image\gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78969)
- [`image\gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L78970)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
