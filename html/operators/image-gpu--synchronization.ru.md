# Синхронизация GPU

Синхронизация GPU — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2277) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L43605)

  Получите VSync данного рендерера.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L43605):**

  ```lm2
  image\gpu\sdl\GetRenderVSync(input_renderer input_vsync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_render.h:2789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2789) · [SDL_render.h:2804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd3ded038299ddc4).

- [`image\gpu\QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L42270)

  Проверяет состояние забора.

  **Результат:** true, если о заборе подается сигнал, и false, если нет.

  **Форма вызова [`SDL_QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L42270):**

  ```lm2
  image\gpu\sdl\QueryGPUFence(input_device input_fence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:4479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4479) · [SDL_gpu.h:4490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4490)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d5883d15a951661).

- [`image\gpu\ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L42281)

  Выпускает забор, полученный из SDL_SubmitGPUCommandBufferAndAcquireFence.

  **Форма вызова [`SDL_ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L42281):**

  ```lm2
  image\gpu\sdl\ReleaseGPUFence(input_device input_fence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:4494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4494) · [SDL_gpu.h:4506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4506)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b507c127b1692701).

- [`image\gpu\SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L43136)

  Переключить VSync данного рендерера.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L43136):**

  ```lm2
  image\gpu\sdl\SetRenderVSync(input_renderer input_vsync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_render.h:2761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2761) · [SDL_render.h:2784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec625bae9005c477).

- [`image\gpu\SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L44535)

  Отправляет command buffer, чтобы его команды могли быть обработаны на GPU, и получает ограждение, связанное с command buffer.

  **Результат:** ограждение, связанное с command buffer, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L44535):**

  ```lm2
  image\gpu\sdl\SubmitGPUCommandBufferAndAcquireFence(input_command_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:4391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4391) · [SDL_gpu.h:4415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4415)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f90c738c809e1114).

- [`image\gpu\WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L42117)

  Блокирует thread до тех пор, пока не будут сигнализированы данные заборы.

  **Результат:** true в случае успеха, false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L42117):**

  ```lm2
  image\gpu\sdl\WaitForGPUFences(input_device input_wait_all input_fences input_num_fences)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:4457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4457) · [SDL_gpu.h:4473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79c4c761f353ac5f).

- [`image\gpu\WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L44598)

  Блокирует thread до тех пор, пока GPU полностью не освободится.

  **Результат:** true в случае успеха, false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L44598):**

  ```lm2
  image\gpu\sdl\WaitForGPUIdle(input_device)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:4443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4443) · [SDL_gpu.h:4454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4454)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d8d8e63618c2377).

- [`image\gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L27410)

  **Форма вызова [`glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L27410):**

  ```lm2
  image\gpu\sdl\glAsyncCopyBufferSubDataNVX(input_waitSemaphoreCount input_waitSemaphoreArray input_fenceValueArray input_readGpu input_writeGpuMask input_readBuffer input_writeBuffer input_readOffset input_writeOffset input_size input_signalSemaphoreCount input_signalSemaphoreArray input_signalValueArray)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9817) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c37fb1684d85df1a).

- [`image\gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L27376)

  **Форма вызова [`glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L27376):**

  ```lm2
  image\gpu\sdl\glAsyncCopyImageSubDataNVX(input_waitSemaphoreCount input_waitSemaphoreArray input_waitValueArray input_srcGpu input_dstGpuMask input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth input_signalSemaphoreCount input_signalSemaphoreArray input_signalValueArray)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9818)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_01869a3192136318).

- [`image\gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L27465)

  **Форма вызова [`glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L27465):**

  ```lm2
  image\gpu\sdl\glClientWaitSemaphoreui64NVX(input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9846)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dde78b7df065e27).

- [`image\gpu\glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L28021)

  **Форма вызова [`glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L28021):**

  ```lm2
  image\gpu\sdl\glClientWaitSync(input_sync input_flags input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1777) · [glClientWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClientWaitSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d8287ad84c6b8f2).

- [`image\gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28047)

  **Форма вызова [`glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28047):**

  ```lm2
  image\gpu\sdl\glClientWaitSyncAPPLE(input_sync input_flags input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1015) · [glClientWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClientWaitSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e2baadba56e1526).

- [`image\gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L44130)

  **Форма вызова [`glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L44130):**

  ```lm2
  image\gpu\sdl\glCreateProgressFenceNVX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:9843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9843)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b38b9560601b3d9e).

- [`image\gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L41575)

  **Форма вызова [`glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L41575):**

  ```lm2
  image\gpu\sdl\glCreateSyncFromCLeventARB(input_context input_event input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3265)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3845514b233af51).

- [`image\gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27125)

  **Форма вызова [`glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27125):**

  ```lm2
  image\gpu\sdl\glDeleteFencesAPPLE(input_n input_fences)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e5b24e08c02e939).

- [`image\gpu\glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L27131)

  **Форма вызова [`glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L27131):**

  ```lm2
  image\gpu\sdl\glDeleteFencesNV(input_n input_fences)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10272)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed45d876d7b71662).

- [`image\gpu\glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L6287)

  **Форма вызова [`glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L6287):**

  ```lm2
  image\gpu\sdl\glDeleteSync(input_sync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1776) · [glDeleteSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24f7c1b582165854).

- [`image\gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6305)

  **Форма вызова [`glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6305):**

  ```lm2
  image\gpu\sdl\glDeleteSyncAPPLE(input_sync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1014) · [glDeleteSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8944a9cbdbcdc032).

- [`image\gpu\glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L11337)

  **Форма вызова [`glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L11337):**

  ```lm2
  image\gpu\sdl\glFenceSync(input_condition input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1774) · [glFenceSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFenceSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6416908feadfea1d).

- [`image\gpu\glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L11348)

  **Форма вызова [`glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L11348):**

  ```lm2
  image\gpu\sdl\glFenceSyncAPPLE(input_condition input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1012) · [glFenceSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFenceSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e629a654f2c1acac).

- [`image\gpu\glFinish`](../../docs/core_catalog/bindings/image.lm2#L44341)

  **Форма вызова [`glFinish`](../../docs/core_catalog/bindings/image.lm2#L44341):**

  ```lm2
  image\gpu\sdl\glFinish()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl.h:872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L872)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d225714ffc798553).

- [`image\gpu\glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L44478)

  **Форма вызова [`glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L44478):**

  ```lm2
  image\gpu\sdl\glFinishAsyncSGIX(input_markerp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12582)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7a69bb1e6d17610).

- [`image\gpu\glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6615)

  **Форма вызова [`glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6615):**

  ```lm2
  image\gpu\sdl\glFinishFenceAPPLE(input_fence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6160)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f6ea32787d580d6).

- [`image\gpu\glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L6620)

  **Форма вызова [`glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L6620):**

  ```lm2
  image\gpu\sdl\glFinishFenceNV(input_fence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6556beed8b0bf24).

- [`image\gpu\glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L16916)

  **Форма вызова [`glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L16916):**

  ```lm2
  image\gpu\sdl\glFinishObjectAPPLE(input_object input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6162)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33e9e1963239aacf).

- [`image\gpu\glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L44213)

  **Форма вызова [`glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L44213):**

  ```lm2
  image\gpu\sdl\glFinishTextureSUNX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:13027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13027)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3f9d4a2a494d007).

- [`image\gpu\glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27746)

  **Форма вызова [`glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27746):**

  ```lm2
  image\gpu\sdl\glGenFencesAPPLE(input_n input_fences)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be6be9148e3d64d8).

- [`image\gpu\glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L27752)

  **Форма вызова [`glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L27752):**

  ```lm2
  image\gpu\sdl\glGenFencesNV(input_n input_fences)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10273)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56c366f9bbe60d83).

- [`image\gpu\glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L32269)

  **Форма вызова [`glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L32269):**

  ```lm2
  image\gpu\sdl\glGetFenceivNV(input_fence input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10276)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3fc74e398218621b).

- [`image\gpu\glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L28078)

  **Форма вызова [`glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L28078):**

  ```lm2
  image\gpu\sdl\glGetSynciv(input_sync input_pname input_count input_length input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1780) · [glGetSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80b959c6c7a899c2).

- [`image\gpu\glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28095)

  **Форма вызова [`glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28095):**

  ```lm2
  image\gpu\sdl\glGetSyncivAPPLE(input_sync input_pname input_count input_length input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1018) · [glGetSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8eff852814ab9549).

- [`image\gpu\glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L18969)

  **Форма вызова [`glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L18969):**

  ```lm2
  image\gpu\sdl\glImportSyncEXT(input_external_sync_type input_external_sync input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9384)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2e96a99b126750c).

- [`image\gpu\glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6591)

  **Форма вызова [`glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6591):**

  ```lm2
  image\gpu\sdl\glIsFenceAPPLE(input_fence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53ce13ac3fb14291).

- [`image\gpu\glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L6596)

  **Форма вызова [`glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L6596):**

  ```lm2
  image\gpu\sdl\glIsFenceNV(input_fence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33e416d268568d58).

- [`image\gpu\glIsSync`](../../docs/core_catalog/bindings/image.lm2#L6278)

  **Форма вызова [`glIsSync`](../../docs/core_catalog/bindings/image.lm2#L6278):**

  ```lm2
  image\gpu\sdl\glIsSync(input_sync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1775) · [glIsSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84985c32d295f3c1).

- [`image\gpu\glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6296)

  **Форма вызова [`glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6296):**

  ```lm2
  image\gpu\sdl\glIsSyncAPPLE(input_sync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1013) · [glIsSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f4c2a04cd4932c5).

- [`image\gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L28219)

  **Форма вызова [`glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L28219):**

  ```lm2
  image\gpu\sdl\glMulticastWaitSyncNV(input_signalGpu input_waitGpuMask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10454)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd4c90ec1b73805a).

- [`image\gpu\glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L44483)

  **Форма вызова [`glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L44483):**

  ```lm2
  image\gpu\sdl\glPollAsyncSGIX(input_markerp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12583)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e82c255be715d5b2).

- [`image\gpu\glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6625)

  **Форма вызова [`glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6625):**

  ```lm2
  image\gpu\sdl\glSetFenceAPPLE(input_fence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6157)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afe76d1cad5a88fb).

- [`image\gpu\glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L28728)

  **Форма вызова [`glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L28728):**

  ```lm2
  image\gpu\sdl\glSetFenceNV(input_fence input_condition)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10278)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56381e6ac0a47750).

- [`image\gpu\glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L7769)

  **Форма вызова [`glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L7769):**

  ```lm2
  image\gpu\sdl\glSignalVkFenceNV(input_vkFence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d4becd43e1c41a7).

- [`image\gpu\glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L7539)

  **Форма вызова [`glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L7539):**

  ```lm2
  image\gpu\sdl\glSyncTextureINTEL(input_texture)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9588) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53fcc9646a66f113).

- [`image\gpu\glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6601)

  **Форма вызова [`glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6601):**

  ```lm2
  image\gpu\sdl\glTestFenceAPPLE(input_fence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e63d464b67cca4f).

- [`image\gpu\glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L6606)

  **Форма вызова [`glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L6606):**

  ```lm2
  image\gpu\sdl\glTestFenceNV(input_fence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10275)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3b6640c9167d1aa).

- [`image\gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L39969)

  **Форма вызова [`glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L39969):**

  ```lm2
  image\gpu\sdl\glWaitSemaphoreEXT(input_semaphore input_numBufferBarriers input_buffers input_numTextureBarriers input_textures input_srcLayouts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8401) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5cbf25ce73fe466).

- [`image\gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L37752)

  **Форма вызова [`glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L37752):**

  ```lm2
  image\gpu\sdl\glWaitSemaphoreui64NVX(input_waitGpu input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9845)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4966baa44c527f79).

- [`image\gpu\glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L28034)

  **Форма вызова [`glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L28034):**

  ```lm2
  image\gpu\sdl\glWaitSync(input_sync input_flags input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1778) · [glWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glWaitSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7315b8b59e423072).

- [`image\gpu\glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28060)

  **Форма вызова [`glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28060):**

  ```lm2
  image\gpu\sdl\glWaitSyncAPPLE(input_sync input_flags input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1016) · [glWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glWaitSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb87643589046db5).

- [`image\gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L7783)

  **Форма вызова [`glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L7783):**

  ```lm2
  image\gpu\sdl\glWaitVkSemaphoreNV(input_vkSemaphore)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f5f74bab6a4f836).

<a id="family-synchronization-barrier"></a>
### Барьеры памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `barriers` | Маска видов последующего доступа, для которых должны стать видимыми предшествующие записи GPU. |

- [`image\gpu\glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L44153)

  **Форма вызова [`glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L44153):**

  ```lm2
  image\gpu\sdl\glBlendBarrierKHR()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:5256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5256)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecd3bc43c6586b68).

- [`image\gpu\glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L44158)

  **Форма вызова [`glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L44158):**

  ```lm2
  image\gpu\sdl\glBlendBarrierNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:9969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9969)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b02965e9348bc565).

- [`image\gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L44233)

  **Форма вызова [`glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L44233):**

  ```lm2
  image\gpu\sdl\glFramebufferFetchBarrierEXT()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:8455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8455)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db0899450df1e82a).

- [`image\gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L44403)

  **Форма вызова [`glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L44403):**

  ```lm2
  image\gpu\sdl\glFramebufferFetchBarrierQCOM()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengles2_gl2ext.h:3929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3929)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8ae60448c461adb).

- [`image\gpu\glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L2400)

  **Форма вызова [`glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L2400):**

  ```lm2
  image\gpu\sdl\glMemoryBarrier(input_barriers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2454) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e51c87c76b9a82e1).

- [`image\gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L2405)

  **Форма вызова [`glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L2405):**

  ```lm2
  image\gpu\sdl\glMemoryBarrierByRegion(input_barriers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3115) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24e9b54b4cdf9eca).

- [`image\gpu\glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L2410)

  **Форма вызова [`glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L2410):**

  ```lm2
  image\gpu\sdl\glMemoryBarrierEXT(input_barriers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8524) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ead26341cc29adfe).

- [`image\gpu\glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L44243)

  **Форма вызова [`glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L44243):**

  ```lm2
  image\gpu\sdl\glMulticastBarrierNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:10453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c49fa53cf0fd73de).

- [`image\gpu\glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L44308)

  **Форма вызова [`glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L44308):**

  ```lm2
  image\gpu\sdl\glTextureBarrier()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:3138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3138)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d8c659e83f2c5bc).

- [`image\gpu\glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L44313)

  **Форма вызова [`glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L44313):**

  ```lm2
  image\gpu\sdl\glTextureBarrierNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:11508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c48597817695082).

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

- [`image\gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L38367)

  **Форма вызова [`glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L38367):**

  ```lm2
  image\gpu\sdl\glAcquireKeyedMutexWin32EXT(input_memory input_key input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9360)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8fdf1ecdac58bf9).

- [`image\gpu\glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L27956)

  **Форма вызова [`glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L27956):**

  ```lm2
  image\gpu\sdl\glCreateSemaphoresNV(input_n input_semaphores)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e2513879ee732df).

- [`image\gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L27289)

  **Форма вызова [`glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L27289):**

  ```lm2
  image\gpu\sdl\glDeleteSemaphoresEXT(input_n input_semaphores)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8397)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7cf12405fe89ac66).

- [`image\gpu\glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L27962)

  **Форма вызова [`glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L27962):**

  ```lm2
  image\gpu\sdl\glGenSemaphoresEXT(input_n input_semaphores)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28598cf4a4153ac3).

- [`image\gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L32582)

  **Форма вызова [`glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L32582):**

  ```lm2
  image\gpu\sdl\glGetSemaphoreParameterivNV(input_semaphore input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11678)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e41868ab01f308b1).

- [`image\gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L32903)

  **Форма вызова [`glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L32903):**

  ```lm2
  image\gpu\sdl\glGetSemaphoreParameterui64vEXT(input_semaphore input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87bcf554adc2be08).

- [`image\gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L29763)

  **Форма вызова [`glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L29763):**

  ```lm2
  image\gpu\sdl\glImportSemaphoreFdEXT(input_semaphore input_handleType input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8410) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d21d9a0612e4fb2).

- [`image\gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L32002)

  **Форма вызова [`glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L32002):**

  ```lm2
  image\gpu\sdl\glImportSemaphoreWin32HandleEXT(input_semaphore input_handleType input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8421) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95094755149e0b87).

- [`image\gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L31878)

  **Форма вызова [`glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L31878):**

  ```lm2
  image\gpu\sdl\glImportSemaphoreWin32NameEXT(input_semaphore input_handleType input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8422) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d72f1f47f959040).

- [`image\gpu\glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L7419)

  **Форма вызова [`glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L7419):**

  ```lm2
  image\gpu\sdl\glIsSemaphoreEXT(input_semaphore)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30020007aced7bd3).

- [`image\gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L38175)

  **Форма вызова [`glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L38175):**

  ```lm2
  image\gpu\sdl\glReleaseKeyedMutexWin32EXT(input_memory input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9361)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00f568cabd94ab34).

- [`image\gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L31757)

  **Форма вызова [`glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L31757):**

  ```lm2
  image\gpu\sdl\glSemaphoreParameterivNV(input_semaphore input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11677)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_093e54cdb1684882).

- [`image\gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L31797)

  **Форма вызова [`glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L31797):**

  ```lm2
  image\gpu\sdl\glSemaphoreParameterui64vEXT(input_semaphore input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8399)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_20c3784b6f26dc46).

- [`image\gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L39950)

  **Форма вызова [`glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L39950):**

  ```lm2
  image\gpu\sdl\glSignalSemaphoreEXT(input_semaphore input_numBufferBarriers input_buffers input_numTextureBarriers input_textures input_dstLayouts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8402) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_782e294fe186541f).

- [`image\gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L37737)

  **Форма вызова [`glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L37737):**

  ```lm2
  image\gpu\sdl\glSignalSemaphoreui64NVX(input_signalGpu input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9844)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d644db5c588b16c3).

- [`image\gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L7778)

  **Форма вызова [`glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L7778):**

  ```lm2
  image\gpu\sdl\glSignalVkSemaphoreNV(input_vkSemaphore)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6b0a46e1b176619).

<a id="family-synchronization-submission"></a>
### Отправка и видимость команд

**Аргументы**

Flush отправляет накопленные команды, Finish ожидает их завершения; эти варианты OpenGL не принимают аргументов.

| Параметры | Назначение и использование |
| --- | --- |
| `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `buffer`, `target`, `offset`, `size`, `length`, `pointer` | Буфер или адрес клиентской памяти и диапазон, для которого публикуются/проверяются изменения; смещения и длины — в байтах. |

- [`image\gpu\FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L44684)

  Заставьте context рендеринга сбросить все ожидающие команды и состояние.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L44684):**

  ```lm2
  image\gpu\sdl\FlushRenderer(input_renderer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_render.h:2656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2656) · [SDL_render.h:2687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e2474d3ab74699b).

- [`image\gpu\glFlush`](../../docs/core_catalog/bindings/image.lm2#L44346)

  **Форма вызова [`glFlush`](../../docs/core_catalog/bindings/image.lm2#L44346):**

  ```lm2
  image\gpu\sdl\glFlush()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L874)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4af6b23e50ed69e7).

- [`image\gpu\glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L18983)

  **Форма вызова [`glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L18983):**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRange(input_target input_offset input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1581) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b170830eb9645a5d).

- [`image\gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19009)

  **Форма вызова [`glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19009):**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRangeAPPLE(input_target input_offset input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6192) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35963741760eaf5e).

- [`image\gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L18996)

  **Форма вызова [`glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L18996):**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRangeEXT(input_target input_offset input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1532) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22013129cd879b93).

- [`image\gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L36437)

  **Форма вызова [`glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L36437):**

  ```lm2
  image\gpu\sdl\glFlushMappedNamedBufferRange(input_buffer input_offset input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3034) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8c42385f957c2b4).

- [`image\gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L36444)

  **Форма вызова [`glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L36444):**

  ```lm2
  image\gpu\sdl\glFlushMappedNamedBufferRangeEXT(input_buffer input_offset input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7572) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_704e8e9b5dc342c2).

- [`image\gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L3897)

  **Форма вызова [`glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L3897):**

  ```lm2
  image\gpu\sdl\glFlushPixelDataRangeNV(input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac3348e1e62e2af0).

- [`image\gpu\glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L44218)

  **Форма вызова [`glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L44218):**

  ```lm2
  image\gpu\sdl\glFlushRasterSGIX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:12653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12653)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_188c49e1b698065a).

- [`image\gpu\glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L3902)

  **Форма вызова [`glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L3902):**

  ```lm2
  image\gpu\sdl\glFlushStaticDataIBM(input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f4c4c8351e1a8aa).

- [`image\gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27607)

  **Форма вызова [`glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27607):**

  ```lm2
  image\gpu\sdl\glFlushVertexArrayRangeAPPLE(input_length input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6281)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97afc7ed6ae92b43).

- [`image\gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L44223)

  **Форма вызова [`glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L44223):**

  ```lm2
  image\gpu\sdl\glFlushVertexArrayRangeNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:11823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11823)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a362c2a3d1df91d).

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
