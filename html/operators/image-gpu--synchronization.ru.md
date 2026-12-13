# Синхронизация GPU

Синхронизация GPU — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2661) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L45757)

  Получите VSync данного рендерера.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L45757):**

  ```lm2
  image\gpu\sdl\GetRenderVSync(input_renderer input_vsync)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderVSync

  </details>

  **Реализация C:** [SDL_render.c:5905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5905)

  Источник: [SDL_render.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2789) · [Адаптер LMX: image.lm2:45747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45747) · [SDL_render.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2804) · [Адаптер LMX: image.lm2:45747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45747)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd3ded038299ddc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderVSync](https://wiki.libsdl.org/SDL3/SDL_GetRenderVSync) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L44369)

  Проверяет состояние забора.

  **Результат:** true, если о заборе подается сигнал, и false, если нет.

  **Форма вызова [`SDL_QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L44369):**

  ```lm2
  image\gpu\sdl\QueryGPUFence(input_device input_fence)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **Реализация C:** [SDL_gpu.c:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3530)

  Источник: [SDL_gpu.h:4479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4479) · [Адаптер LMX: image.lm2:44360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44360) · [SDL_gpu.h:4490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4490) · [Адаптер LMX: image.lm2:44360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44360)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d5883d15a951661).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_QueryGPUFence](https://wiki.libsdl.org/SDL3/SDL_QueryGPUFence) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L44380)

  Выпускает забор, полученный из SDL_SubmitGPUCommandBufferAndAcquireFence.

  **Форма вызова [`SDL_ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L44380):**

  ```lm2
  image\gpu\sdl\ReleaseGPUFence(input_device input_fence)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны ссылаться на ограждение после вызова этой function.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **Реализация C:** [SDL_gpu.c:3546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3546)

  Источник: [SDL_gpu.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4494) · [Адаптер LMX: image.lm2:44373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44373) · [SDL_gpu.h:4506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4506) · [Адаптер LMX: image.lm2:44373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44373)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b507c127b1692701).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_ReleaseGPUFence](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUFence) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L45186)

  Переключить VSync данного рендерера.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L45186):**

  ```lm2
  image\gpu\sdl\SetRenderVSync(input_renderer input_vsync)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При создании средства визуализации vsync по умолчанию имеет значение SDL_RENDERER_VSYNC_DISABLED.

  parameter `vsync` может быть 1 для синхронизации при каждом вертикальном обновлении, 2 для синхронизации при каждом втором вертикальном обновлении и т. д., SDL_RENDERER_VSYNC_ADAPTIVE для позднего разрыва подкачки (адаптивная vsync) или SDL_RENDERER_VSYNC_DISABLED для отключения. Не каждое значение поддерживается каждым драйвером, поэтому вам следует проверить return value, чтобы узнать, поддерживается ли запрошенный parameter.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderVSync

  </details>

  **Реализация C:** [SDL_render.c:5865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5865)

  Источник: [SDL_render.h:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2761) · [Адаптер LMX: image.lm2:45177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45177) · [SDL_render.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2784) · [Адаптер LMX: image.lm2:45177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45177)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec625bae9005c477).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRenderVSync](https://wiki.libsdl.org/SDL3/SDL_SetRenderVSync) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L46895)

  Отправляет command buffer, чтобы его команды могли быть обработаны на GPU, и получает ограждение, связанное с command buffer.

  **Результат:** ограждение, связанное с command buffer, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L46895):**

  ```lm2
  image\gpu\sdl\SubmitGPUCommandBufferAndAcquireFence(input_command_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы должны освободить это ограждение, когда оно больше не нужно, иначе это приведет к протечке. Недопустимо использовать командный buffer после его вызова.

  Это должно быть вызвано из thread, в котором был получен командный buffer.

  Все команды в отправке гарантированно начнут выполняться до начала выполнения любой команды в последующей отправке.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AcquireGPUCommandBuffer
  са: SDL_WaitAndAcquireGPUSwapchainTexture
  са: SDL_AcquireGPUSwapchainTexture
  са: SDL_SubmitGPUCommandBuffer
  са: SDL_ReleaseGPUFence

  </details>

  **Реализация C:** [SDL_gpu.c:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3449)

  Источник: [SDL_gpu.h:4391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4391) · [Адаптер LMX: image.lm2:46886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46886) · [SDL_gpu.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4415) · [Адаптер LMX: image.lm2:46886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46886)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f90c738c809e1114).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SubmitGPUCommandBufferAndAcquireFence](https://wiki.libsdl.org/SDL3/SDL_SubmitGPUCommandBufferAndAcquireFence) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L44317)

  Блокирует thread до тех пор, пока не будут сигнализированы данные заборы.

  **Результат:** true в случае успеха, false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L44317):**

  ```lm2
  image\gpu\sdl\WaitForGPUFences(input_device input_wait_all input_fences input_num_fences)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBufferAndAcquireFence
  са: SDL_WaitForGPUIdle

  </details>

  **Реализация C:** [SDL_gpu.c:3506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3506)

  Источник: [SDL_gpu.h:4457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4457) · [Адаптер LMX: image.lm2:44304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44304) · [SDL_gpu.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4473) · [Адаптер LMX: image.lm2:44304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79c4c761f353ac5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_WaitForGPUFences](https://wiki.libsdl.org/SDL3/SDL_WaitForGPUFences) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L46969)

  Блокирует thread до тех пор, пока GPU полностью не освободится.

  **Результат:** true в случае успеха, false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L46969):**

  ```lm2
  image\gpu\sdl\WaitForGPUIdle(input_device)
  ```

  <a id="worked-capi_9d8d8e63618c2377"></a>
  **Пример на LMX · `SDL_WaitForGPUIdle`**

  Сохраним ответ `WaitForGPUIdle` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\WaitForGPUIdle(device)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_WaitForGPUFences

  </details>

  **Реализация C:** [SDL_gpu.c:3497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3497)

  Источник: [SDL_gpu.h:4443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4443) · [Адаптер LMX: image.lm2:46962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46962) · [SDL_gpu.h:4454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4454) · [Адаптер LMX: image.lm2:46962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46962)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d8d8e63618c2377).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_WaitForGPUIdle](https://wiki.libsdl.org/SDL3/SDL_WaitForGPUIdle) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L30169)

  **Форма вызова [`glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L30169):**

  ```lm2
  image\gpu\sdl\glAsyncCopyBufferSubDataNVX(input_waitSemaphoreCount input_waitSemaphoreArray input_fenceValueArray input_readGpu input_writeGpuMask input_readBuffer input_writeBuffer input_readOffset input_writeOffset input_size input_signalSemaphoreCount input_signalSemaphoreArray input_signalValueArray)
  ```

  Источник: [SDL_opengl_glext.h:9817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9817) · [Адаптер LMX: image.lm2:30142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30142) · [gl.xml:7375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c37fb1684d85df1a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L30214)

  **Форма вызова [`glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L30214):**

  ```lm2
  image\gpu\sdl\glAsyncCopyImageSubDataNVX(input_waitSemaphoreCount input_waitSemaphoreArray input_waitValueArray input_srcGpu input_dstGpuMask input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth input_signalSemaphoreCount input_signalSemaphoreArray input_signalValueArray)
  ```

  Источник: [SDL_opengl_glext.h:9818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9818) · [Адаптер LMX: image.lm2:30174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30174) · [gl.xml:7391](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_01869a3192136318).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L30137)

  **Форма вызова [`glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L30137):**

  ```lm2
  image\gpu\sdl\glClientWaitSemaphoreui64NVX(input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Источник: [SDL_opengl_glext.h:9846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9846) · [Адаптер LMX: image.lm2:30128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30128) · [gl.xml:8718](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8718)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dde78b7df065e27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L30266)

  **Форма вызова [`glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L30266):**

  ```lm2
  image\gpu\sdl\glClientWaitSync(input_sync input_flags input_timeout)
  ```

  Источник: [SDL_opengl_glext.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1777) · [Адаптер LMX: image.lm2:30255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30255) · [glClientWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClientWaitSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d8287ad84c6b8f2).

  **По теме:** [DevDocs: glClientWaitSync](https://devdocs.io/opengl~4/glclientwaitsync.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30295)

  **Форма вызова [`glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30295):**

  ```lm2
  image\gpu\sdl\glClientWaitSyncAPPLE(input_sync input_flags input_timeout)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1015) · [Адаптер LMX: image.lm2:30284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30284) · [glClientWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClientWaitSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e2baadba56e1526).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L46479)

  **Форма вызова [`glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L46479):**

  ```lm2
  image\gpu\sdl\glCreateProgressFenceNVX()
  ```

  Источник: [SDL_opengl_glext.h:9843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9843) · [Адаптер LMX: image.lm2:46469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46469)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b38b9560601b3d9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L46365)

  **Форма вызова [`glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L46365):**

  ```lm2
  image\gpu\sdl\glCreateSyncFromCLeventARB(input_context input_event input_flags)
  ```

  Источник: [SDL_opengl_glext.h:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3265) · [Адаптер LMX: image.lm2:46356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46356) · [gl.xml:10527](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10527)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3845514b233af51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29823)

  **Форма вызова [`glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29823):**

  ```lm2
  image\gpu\sdl\glDeleteFencesAPPLE(input_n input_fences)
  ```

  Источник: [SDL_opengl_glext.h:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6156) · [Адаптер LMX: image.lm2:29816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29816) · [gl.xml:10731](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10731)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e5b24e08c02e939).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L29829)

  **Форма вызова [`glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L29829):**

  ```lm2
  image\gpu\sdl\glDeleteFencesNV(input_n input_fences)
  ```

  Источник: [SDL_opengl_glext.h:10272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10272) · [Адаптер LMX: image.lm2:29816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29816) · [gl.xml:10736](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10736)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed45d876d7b71662).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L7906)

  **Форма вызова [`glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L7906):**

  ```lm2
  image\gpu\sdl\glDeleteSync(input_sync)
  ```

  Источник: [SDL_opengl_glext.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1776) · [Адаптер LMX: image.lm2:7901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7901) · [glDeleteSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24f7c1b582165854).

  **По теме:** [DevDocs: glDeleteSync](https://devdocs.io/opengl~4/gldeletesync.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L7924)

  **Форма вызова [`glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L7924):**

  ```lm2
  image\gpu\sdl\glDeleteSyncAPPLE(input_sync)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1014) · [Адаптер LMX: image.lm2:7919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7919) · [glDeleteSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8944a9cbdbcdc032).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L12660)

  **Форма вызова [`glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L12660):**

  ```lm2
  image\gpu\sdl\glFenceSync(input_condition input_flags)
  ```

  Источник: [SDL_opengl_glext.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1774) · [Адаптер LMX: image.lm2:12650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12650) · [glFenceSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFenceSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6416908feadfea1d).

  **По теме:** [DevDocs: glFenceSync](https://devdocs.io/opengl~4/glfencesync.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L12674)

  **Форма вызова [`glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L12674):**

  ```lm2
  image\gpu\sdl\glFenceSyncAPPLE(input_condition input_flags)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1012) · [Адаптер LMX: image.lm2:12664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12664) · [glFenceSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFenceSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e629a654f2c1acac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinish`](../../docs/core_catalog/bindings/image.lm2#L46690)

  **Форма вызова [`glFinish`](../../docs/core_catalog/bindings/image.lm2#L46690):**

  ```lm2
  image\gpu\sdl\glFinish()
  ```

  Источник: [SDL_opengl.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-872) · [Адаптер LMX: image.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d225714ffc798553).

  **По теме:** [DevDocs: glFinish](https://devdocs.io/opengl~4/glfinish.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L46838)

  **Форма вызова [`glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L46838):**

  ```lm2
  image\gpu\sdl\glFinishAsyncSGIX(input_markerp)
  ```

  Источник: [SDL_opengl_glext.h:12582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12582) · [Адаптер LMX: image.lm2:46833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46833) · [gl.xml:12155](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7a69bb1e6d17610).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8359)

  **Форма вызова [`glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8359):**

  ```lm2
  image\gpu\sdl\glFinishFenceAPPLE(input_fence)
  ```

  Источник: [SDL_opengl_glext.h:6160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6160) · [Адаптер LMX: image.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8354) · [gl.xml:12159](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f6ea32787d580d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8364)

  **Форма вызова [`glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8364):**

  ```lm2
  image\gpu\sdl\glFinishFenceNV(input_fence)
  ```

  Источник: [SDL_opengl_glext.h:10277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10277) · [Адаптер LMX: image.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8354) · [gl.xml:12163](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12163)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6556beed8b0bf24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18583)

  **Форма вызова [`glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18583):**

  ```lm2
  image\gpu\sdl\glFinishObjectAPPLE(input_object input_name)
  ```

  Источник: [SDL_opengl_glext.h:6162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6162) · [Адаптер LMX: image.lm2:18576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18576) · [gl.xml:12168](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12168)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33e9e1963239aacf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L46562)

  **Форма вызова [`glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L46562):**

  ```lm2
  image\gpu\sdl\glFinishTextureSUNX()
  ```

  Источник: [SDL_opengl_glext.h:13027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13027) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3f9d4a2a494d007).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29361)

  **Форма вызова [`glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29361):**

  ```lm2
  image\gpu\sdl\glGenFencesAPPLE(input_n input_fences)
  ```

  Источник: [SDL_opengl_glext.h:6155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6155) · [Адаптер LMX: image.lm2:29354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29354) · [gl.xml:12832](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12832)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be6be9148e3d64d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L29367)

  **Форма вызова [`glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L29367):**

  ```lm2
  image\gpu\sdl\glGenFencesNV(input_n input_fences)
  ```

  Источник: [SDL_opengl_glext.h:10273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10273) · [Адаптер LMX: image.lm2:29354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29354) · [gl.xml:12837](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12837)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56c366f9bbe60d83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L34219)

  **Форма вызова [`glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L34219):**

  ```lm2
  image\gpu\sdl\glGetFenceivNV(input_fence input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10276) · [Адаптер LMX: image.lm2:34210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34210) · [gl.xml:13620](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13620)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3fc74e398218621b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L30327)

  **Форма вызова [`glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L30327):**

  ```lm2
  image\gpu\sdl\glGetSynciv(input_sync input_pname input_count input_length input_values)
  ```

  Источник: [SDL_opengl_glext.h:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1780) · [Адаптер LMX: image.lm2:30314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30314) · [glGetSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80b959c6c7a899c2).

  **По теме:** [DevDocs: glGetSynciv](https://devdocs.io/opengl~4/glgetsync.xhtml#glGetSynciv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30344)

  **Форма вызова [`glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30344):**

  ```lm2
  image\gpu\sdl\glGetSyncivAPPLE(input_sync input_pname input_count input_length input_values)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1018) · [Адаптер LMX: image.lm2:30331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30331) · [glGetSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8eff852814ab9549).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L20809)

  **Форма вызова [`glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L20809):**

  ```lm2
  image\gpu\sdl\glImportSyncEXT(input_external_sync_type input_external_sync input_flags)
  ```

  Источник: [SDL_opengl_glext.h:9384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9384) · [Адаптер LMX: image.lm2:20800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20800) · [gl.xml:16667](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16667)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2e96a99b126750c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8335)

  **Форма вызова [`glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8335):**

  ```lm2
  image\gpu\sdl\glIsFenceAPPLE(input_fence)
  ```

  Источник: [SDL_opengl_glext.h:6158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6158) · [Адаптер LMX: image.lm2:8330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8330) · [gl.xml:16919](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16919)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53ce13ac3fb14291).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8340)

  **Форма вызова [`glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8340):**

  ```lm2
  image\gpu\sdl\glIsFenceNV(input_fence)
  ```

  Источник: [SDL_opengl_glext.h:10274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10274) · [Адаптер LMX: image.lm2:8330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8330) · [gl.xml:16923](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16923)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33e416d268568d58).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsSync`](../../docs/core_catalog/bindings/image.lm2#L7897)

  **Форма вызова [`glIsSync`](../../docs/core_catalog/bindings/image.lm2#L7897):**

  ```lm2
  image\gpu\sdl\glIsSync(input_sync)
  ```

  Источник: [SDL_opengl_glext.h:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1775) · [Адаптер LMX: image.lm2:7892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7892) · [glIsSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84985c32d295f3c1).

  **По теме:** [DevDocs: glIsSync](https://devdocs.io/opengl~4/glissync.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L7915)

  **Форма вызова [`glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L7915):**

  ```lm2
  image\gpu\sdl\glIsSyncAPPLE(input_sync)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1013) · [Адаптер LMX: image.lm2:7910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7910) · [glIsSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f4c2a04cd4932c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L30451)

  **Форма вызова [`glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L30451):**

  ```lm2
  image\gpu\sdl\glMulticastWaitSyncNV(input_signalGpu input_waitGpuMask)
  ```

  Источник: [SDL_opengl_glext.h:10454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10454) · [Адаптер LMX: image.lm2:30444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30444) · [gl.xml:19290](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd4c90ec1b73805a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L46843)

  **Форма вызова [`glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L46843):**

  ```lm2
  image\gpu\sdl\glPollAsyncSGIX(input_markerp)
  ```

  Источник: [SDL_opengl_glext.h:12583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12583) · [Адаптер LMX: image.lm2:46833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46833) · [gl.xml:20461](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20461)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e82c255be715d5b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8369)

  **Форма вызова [`glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8369):**

  ```lm2
  image\gpu\sdl\glSetFenceAPPLE(input_fence)
  ```

  Источник: [SDL_opengl_glext.h:6157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6157) · [Адаптер LMX: image.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8354) · [gl.xml:23402](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23402)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afe76d1cad5a88fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L30957)

  **Форма вызова [`glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L30957):**

  ```lm2
  image\gpu\sdl\glSetFenceNV(input_fence input_condition)
  ```

  Источник: [SDL_opengl_glext.h:10278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10278) · [Адаптер LMX: image.lm2:30950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30950) · [gl.xml:23406](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23406)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56381e6ac0a47750).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8112)

  **Форма вызова [`glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8112):**

  ```lm2
  image\gpu\sdl\glSignalVkFenceNV(input_vkFence)
  ```

  Источник: [SDL_opengl_glext.h:10185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10185) · [Адаптер LMX: image.lm2:8107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8107) · [gl.xml:29722](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29722)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d4becd43e1c41a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L9245)

  **Форма вызова [`glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L9245):**

  ```lm2
  image\gpu\sdl\glSyncTextureINTEL(input_texture)
  ```

  Источник: [SDL_opengl_glext.h:9588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9588) · [Адаптер LMX: image.lm2:9230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9230) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53fcc9646a66f113).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8345)

  **Форма вызова [`glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8345):**

  ```lm2
  image\gpu\sdl\glTestFenceAPPLE(input_fence)
  ```

  Источник: [SDL_opengl_glext.h:6159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6159) · [Адаптер LMX: image.lm2:8330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8330) · [gl.xml:23845](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23845)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e63d464b67cca4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8350)

  **Форма вызова [`glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8350):**

  ```lm2
  image\gpu\sdl\glTestFenceNV(input_fence)
  ```

  Источник: [SDL_opengl_glext.h:10275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10275) · [Адаптер LMX: image.lm2:8330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8330) · [gl.xml:23849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23849)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3b6640c9167d1aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L42383)

  **Форма вызова [`glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L42383):**

  ```lm2
  image\gpu\sdl\glWaitSemaphoreEXT(input_semaphore input_numBufferBarriers input_buffers input_numTextureBarriers input_textures input_srcLayouts)
  ```

  Источник: [SDL_opengl_glext.h:8401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8401) · [Адаптер LMX: image.lm2:42369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42369) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5cbf25ce73fe466).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L40499)

  **Форма вызова [`glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L40499):**

  ```lm2
  image\gpu\sdl\glWaitSemaphoreui64NVX(input_waitGpu input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Источник: [SDL_opengl_glext.h:9845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9845) · [Адаптер LMX: image.lm2:40488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40488) · [gl.xml:29244](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29244)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4966baa44c527f79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L30280)

  **Форма вызова [`glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L30280):**

  ```lm2
  image\gpu\sdl\glWaitSync(input_sync input_flags input_timeout)
  ```

  Источник: [SDL_opengl_glext.h:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1778) · [Адаптер LMX: image.lm2:30270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30270) · [glWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glWaitSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7315b8b59e423072).

  **По теме:** [DevDocs: glWaitSync](https://devdocs.io/opengl~4/glwaitsync.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30309)

  **Форма вызова [`glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30309):**

  ```lm2
  image\gpu\sdl\glWaitSyncAPPLE(input_sync input_flags input_timeout)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1016) · [Адаптер LMX: image.lm2:30299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30299) · [glWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glWaitSync.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb87643589046db5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8126)

  **Форма вызова [`glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8126):**

  ```lm2
  image\gpu\sdl\glWaitVkSemaphoreNV(input_vkSemaphore)
  ```

  Источник: [SDL_opengl_glext.h:10183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10183) · [Адаптер LMX: image.lm2:8116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8116) · [gl.xml:29714](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29714)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f5f74bab6a4f836).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-synchronization-barrier"></a>
### Барьеры памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `barriers` | Маска видов последующего доступа, для которых должны стать видимыми предшествующие записи GPU. |

- [`image\gpu\glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L46502)

  **Форма вызова [`glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L46502):**

  ```lm2
  image\gpu\sdl\glBlendBarrierKHR()
  ```

  Источник: [SDL_opengl_glext.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5256) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecd3bc43c6586b68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46507)

  **Форма вызова [`glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46507):**

  ```lm2
  image\gpu\sdl\glBlendBarrierNV()
  ```

  <a id="worked-capi_b02965e9348bc565"></a>
  **Пример на LMX · `glBlendBarrierNV`**

  Посчитаем вызовы `glBlendBarrierNV` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glBlendBarrierNV()
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:9969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9969) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b02965e9348bc565).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L46582)

  **Форма вызова [`glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L46582):**

  ```lm2
  image\gpu\sdl\glFramebufferFetchBarrierEXT()
  ```

  Источник: [SDL_opengl_glext.h:8455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8455) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db0899450df1e82a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L46752)

  **Форма вызова [`glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L46752):**

  ```lm2
  image\gpu\sdl\glFramebufferFetchBarrierQCOM()
  ```

  Источник: [SDL_opengles2_gl2ext.h:3929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3929) · [Адаптер LMX: image.lm2:46747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46747)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8ae60448c461adb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L3849)

  **Форма вызова [`glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L3849):**

  ```lm2
  image\gpu\sdl\glMemoryBarrier(input_barriers)
  ```

  Источник: [SDL_opengl_glext.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2454) · [Адаптер LMX: image.lm2:3844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3844) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e51c87c76b9a82e1).

  **По теме:** [DevDocs: glMemoryBarrier](https://devdocs.io/opengl~4/glmemorybarrier.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L3854)

  **Форма вызова [`glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L3854):**

  ```lm2
  image\gpu\sdl\glMemoryBarrierByRegion(input_barriers)
  ```

  Источник: [SDL_opengl_glext.h:3115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3115) · [Адаптер LMX: image.lm2:3844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3844) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24e9b54b4cdf9eca).

  **По теме:** [DevDocs: glMemoryBarrierByRegion](https://devdocs.io/opengl~4/glmemorybarrier.xhtml#glMemoryBarrierByRegion) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L3859)

  **Форма вызова [`glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L3859):**

  ```lm2
  image\gpu\sdl\glMemoryBarrierEXT(input_barriers)
  ```

  Источник: [SDL_opengl_glext.h:8524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8524) · [Адаптер LMX: image.lm2:3844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3844) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ead26341cc29adfe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46592)

  **Форма вызова [`glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46592):**

  ```lm2
  image\gpu\sdl\glMulticastBarrierNV()
  ```

  Источник: [SDL_opengl_glext.h:10453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10453) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c49fa53cf0fd73de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L46657)

  **Форма вызова [`glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L46657):**

  ```lm2
  image\gpu\sdl\glTextureBarrier()
  ```

  Источник: [SDL_opengl_glext.h:3138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3138) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d8c659e83f2c5bc).

  **По теме:** [DevDocs: glTextureBarrier](https://devdocs.io/opengl~4/gltexturebarrier.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46662)

  **Форма вызова [`glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46662):**

  ```lm2
  image\gpu\sdl\glTextureBarrierNV()
  ```

  Источник: [SDL_opengl_glext.h:11508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11508) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c48597817695082).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`image\gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L40816)

  **Форма вызова [`glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L40816):**

  ```lm2
  image\gpu\sdl\glAcquireKeyedMutexWin32EXT(input_memory input_key input_timeout)
  ```

  Источник: [SDL_opengl_glext.h:9360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9360) · [Адаптер LMX: image.lm2:40807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40807) · [gl.xml:7330](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8fdf1ecdac58bf9).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L29571)

  **Форма вызова [`glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L29571):**

  ```lm2
  image\gpu\sdl\glCreateSemaphoresNV(input_n input_semaphores)
  ```

  Источник: [SDL_opengl_glext.h:11676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11676) · [Адаптер LMX: image.lm2:29564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29564) · [gl.xml:10491](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10491)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e2513879ee732df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L29987)

  **Форма вызова [`glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L29987):**

  ```lm2
  image\gpu\sdl\glDeleteSemaphoresEXT(input_n input_semaphores)
  ```

  Источник: [SDL_opengl_glext.h:8397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8397) · [Адаптер LMX: image.lm2:29980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29980) · [gl.xml:10882](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10882)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7cf12405fe89ac66).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L29577)

  **Форма вызова [`glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L29577):**

  ```lm2
  image\gpu\sdl\glGenSemaphoresEXT(input_n input_semaphores)
  ```

  Источник: [SDL_opengl_glext.h:8396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8396) · [Адаптер LMX: image.lm2:29564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29564) · [gl.xml:12958](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12958)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28598cf4a4153ac3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L34583)

  **Форма вызова [`glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L34583):**

  ```lm2
  image\gpu\sdl\glGetSemaphoreParameterivNV(input_semaphore input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11678) · [Адаптер LMX: image.lm2:34574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34574) · [gl.xml:15266](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e41868ab01f308b1).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34974)

  **Форма вызова [`glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34974):**

  ```lm2
  image\gpu\sdl\glGetSemaphoreParameterui64vEXT(input_semaphore input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8400) · [Адаптер LMX: image.lm2:34965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34965) · [gl.xml:15272](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15272)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87bcf554adc2be08).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L32062)

  **Форма вызова [`glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L32062):**

  ```lm2
  image\gpu\sdl\glImportSemaphoreFdEXT(input_semaphore input_handleType input_fd)
  ```

  Источник: [SDL_opengl_glext.h:8410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8410) · [Адаптер LMX: image.lm2:32053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32053) · [gl.xml:16649](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16649)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d21d9a0612e4fb2).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L33908)

  **Форма вызова [`glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L33908):**

  ```lm2
  image\gpu\sdl\glImportSemaphoreWin32HandleEXT(input_semaphore input_handleType input_handle)
  ```

  Источник: [SDL_opengl_glext.h:8421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8421) · [Адаптер LMX: image.lm2:33899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33899) · [gl.xml:16655](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95094755149e0b87).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L33784)

  **Форма вызова [`glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L33784):**

  ```lm2
  image\gpu\sdl\glImportSemaphoreWin32NameEXT(input_semaphore input_handleType input_name)
  ```

  Источник: [SDL_opengl_glext.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8422) · [Адаптер LMX: image.lm2:33775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33775) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d72f1f47f959040).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L9127)

  **Форма вызова [`glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L9127):**

  ```lm2
  image\gpu\sdl\glIsSemaphoreEXT(input_semaphore)
  ```

  <a id="worked-capi_30020007aced7bd3"></a>
  **Пример на LMX · `glIsSemaphoreEXT`**

  Соберём входные данные для `glIsSemaphoreEXT` в одном описании метода.

  ```lm2
  ReadGlIsSemaphoreEXT:
      image\gpu\sdl\GLuint: semaphore
      return: image\gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image\gpu\sdl\glIsSemaphoreEXT(semaphore)
  ```

  При вызове `run` получим значение типа `GLAPI_GLboolean_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:8398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8398) · [Адаптер LMX: image.lm2:9122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9122) · [gl.xml:17052](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17052)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30020007aced7bd3).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L40636)

  **Форма вызова [`glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L40636):**

  ```lm2
  image\gpu\sdl\glReleaseKeyedMutexWin32EXT(input_memory input_key)
  ```

  Источник: [SDL_opengl_glext.h:9361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9361) · [Адаптер LMX: image.lm2:40629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40629) · [gl.xml:22419](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22419)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00f568cabd94ab34).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L35269)

  **Форма вызова [`glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L35269):**

  ```lm2
  image\gpu\sdl\glSemaphoreParameterivNV(input_semaphore input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11677) · [Адаптер LMX: image.lm2:35260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35260) · [gl.xml:23364](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23364)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_093e54cdb1684882).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L35383)

  **Форма вызова [`glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L35383):**

  ```lm2
  image\gpu\sdl\glSemaphoreParameterui64vEXT(input_semaphore input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8399) · [Адаптер LMX: image.lm2:35374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35374) · [gl.xml:23370](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_20c3784b6f26dc46).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L42365)

  **Форма вызова [`glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L42365):**

  ```lm2
  image\gpu\sdl\glSignalSemaphoreEXT(input_semaphore input_numBufferBarriers input_buffers input_numTextureBarriers input_textures input_dstLayouts)
  ```

  Источник: [SDL_opengl_glext.h:8402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8402) · [Адаптер LMX: image.lm2:42351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42351) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_782e294fe186541f).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L40484)

  **Форма вызова [`glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L40484):**

  ```lm2
  image\gpu\sdl\glSignalSemaphoreui64NVX(input_signalGpu input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Источник: [SDL_opengl_glext.h:9844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9844) · [Адаптер LMX: image.lm2:40473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40473) · [gl.xml:23539](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23539)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d644db5c588b16c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8121)

  **Форма вызова [`glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8121):**

  ```lm2
  image\gpu\sdl\glSignalVkSemaphoreNV(input_vkSemaphore)
  ```

  Источник: [SDL_opengl_glext.h:10184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10184) · [Адаптер LMX: image.lm2:8116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8116) · [gl.xml:29718](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29718)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6b0a46e1b176619).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-synchronization-submission"></a>
### Отправка и видимость команд

**Аргументы**

Flush отправляет накопленные команды, Finish ожидает их завершения; эти варианты OpenGL не принимают аргументов.

| Параметры | Назначение и использование |
| --- | --- |
| `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `buffer`, `target`, `offset`, `size`, `length`, `pointer` | Буфер или адрес клиентской памяти и диапазон, для которого публикуются/проверяются изменения; смещения и длины — в байтах. |

- [`image\gpu\FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L47055)

  Заставьте context рендеринга сбросить все ожидающие команды и состояние.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L47055):**

  ```lm2
  image\gpu\sdl\FlushRenderer(input_renderer)
  ```

  <a id="worked-capi_2e2474d3ab74699b"></a>
  **Пример на LMX · `SDL_FlushRenderer`**

  Сохраним ответ `FlushRenderer` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\FlushRenderer(renderer)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вам не нужно (и, по сути, не следует) вызывать эту function, если вы не планируете напрямую вызывать OpenGL/Direct3D/Metal/что-то еще, в дополнение к использованию SDL_Renderer.

  Это для очень конкретного случая: если вы используете рендер API SDL и планируете выполнять вызовы OpenGL/D3D/whatever в дополнение к вызовам SDL рендеринга API. Если это применимо, вам следует вызывать эту function между вызовами рендеринга SDL API и низкоуровневого API, который вы используете совместно.

  Во всех остальных случаях вы можете игнорировать эту function.

  Этот вызов заставляет SDL сбрасывать всю ожидающую работу по рендерингу, которую он поставил в очередь, чтобы выполнить позже, в одном пакете, и помечает любое внутреннее кэшированное состояние как недействительное, поэтому позже он снова подготовит все свое состояние с нуля.

  Это означает, что вам не нужно сохранять состояние в коде рендеринга, чтобы защитить рендерер SDL. Однако существует множество произвольных фрагментов состояния Direct3D и OpenGL, которые могут запутать ситуацию; вам следует руководствоваться здравым смыслом и быть готовым внести изменения, если потребуется защитить конкретное состояние.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-375)

  Источник: [SDL_render.h:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2656) · [Адаптер LMX: image.lm2:47048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47048) · [SDL_render.h:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2687) · [Адаптер LMX: image.lm2:47048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e2474d3ab74699b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FlushRenderer](https://wiki.libsdl.org/SDL3/SDL_FlushRenderer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlush`](../../docs/core_catalog/bindings/image.lm2#L46695)

  **Форма вызова [`glFlush`](../../docs/core_catalog/bindings/image.lm2#L46695):**

  ```lm2
  image\gpu\sdl\glFlush()
  ```

  Источник: [SDL_opengl.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-874) · [Адаптер LMX: image.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4af6b23e50ed69e7).

  **По теме:** [DevDocs: glFlush](https://devdocs.io/opengl~4/glflush.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L20824)

  **Форма вызова [`glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L20824):**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRange(input_target input_offset input_length)
  ```

  Источник: [SDL_opengl_glext.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1581) · [Адаптер LMX: image.lm2:20814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20814) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b170830eb9645a5d).

  **По теме:** [DevDocs: glFlushMappedBufferRange](https://devdocs.io/opengl~4/glflushmappedbufferrange.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L20852)

  **Форма вызова [`glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L20852):**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRangeAPPLE(input_target input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:6192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6192) · [Адаптер LMX: image.lm2:20842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20842) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35963741760eaf5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L20838)

  **Форма вызова [`glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L20838):**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRangeEXT(input_target input_offset input_length)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1532) · [Адаптер LMX: image.lm2:20828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20828) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22013129cd879b93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L38906)

  **Форма вызова [`glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L38906):**

  ```lm2
  image\gpu\sdl\glFlushMappedNamedBufferRange(input_buffer input_offset input_length)
  ```

  Источник: [SDL_opengl_glext.h:3034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3034) · [Адаптер LMX: image.lm2:38897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38897) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8c42385f957c2b4).

  **По теме:** [DevDocs: glFlushMappedNamedBufferRange](https://devdocs.io/opengl~4/glflushmappedbufferrange.xhtml#glFlushMappedNamedBufferRange) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L38913)

  **Форма вызова [`glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L38913):**

  ```lm2
  image\gpu\sdl\glFlushMappedNamedBufferRangeEXT(input_buffer input_offset input_length)
  ```

  Источник: [SDL_opengl_glext.h:7572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7572) · [Адаптер LMX: image.lm2:38897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38897) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_704e8e9b5dc342c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L5492)

  **Форма вызова [`glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L5492):**

  ```lm2
  image\gpu\sdl\glFlushPixelDataRangeNV(input_target)
  ```

  Источник: [SDL_opengl_glext.h:11130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11130) · [Адаптер LMX: image.lm2:5475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5475)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac3348e1e62e2af0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L46567)

  **Форма вызова [`glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L46567):**

  ```lm2
  image\gpu\sdl\glFlushRasterSGIX()
  ```

  Источник: [SDL_opengl_glext.h:12653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12653) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_188c49e1b698065a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L5497)

  **Форма вызова [`glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L5497):**

  ```lm2
  image\gpu\sdl\glFlushStaticDataIBM(input_target)
  ```

  Источник: [SDL_opengl_glext.h:9484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9484) · [Адаптер LMX: image.lm2:5475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5475)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f4c4c8351e1a8aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29222)

  **Форма вызова [`glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29222):**

  ```lm2
  image\gpu\sdl\glFlushVertexArrayRangeAPPLE(input_length input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:6281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6281) · [Адаптер LMX: image.lm2:29215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29215) · [gl.xml:12224](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12224)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97afc7ed6ae92b43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L46572)

  **Форма вызова [`glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L46572):**

  ```lm2
  image\gpu\sdl\glFlushVertexArrayRangeNV()
  ```

  Источник: [SDL_opengl_glext.h:11823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11823) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a362c2a3d1df91d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
