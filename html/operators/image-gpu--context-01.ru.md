# Устройства, контексты и поверхности — 1

Устройства, контексты и поверхности — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L62738) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-context"></a>
## Устройства, контексты и поверхности

Устройство определяет графический backend, а контекст и поверхность связывают команды с окном или изображением. Сначала создайте эти объекты, настройте показ кадров и только затем выделяйте зависимые графические ресурсы.

Например, для вывода в окно создают графическое устройство, связывают с ним окно и получают изображение swapchain для текущего кадра. После записи команд этот кадр передаётся на показ.

<a id="family-context-lifetime"></a>
### Создание и освобождение устройства и контекста

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `window`, `dpy`, `instance` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `ctx`, `share_context`, `config`, `attrib_list`, `props` | Контекст, контекст для совместных ресурсов, конфигурация и список/объект свойств создания. |
| `surface`, `pixmap`, `native_pixmap`, `native_window`, `win`, `image`, `view`, `stream`, `sync`, `target` | Создаваемый или освобождаемый объект вывода/изображения/синхронизации. native_* связывает его с объектом оконной системы. |
| `width`, `height`, `title`, `name`, `window_flags`, `format_flags`, `debug_mode`, `major`, `minor` | Размер окна, заголовок/имя, флаги возможностей и запрашиваемая версия API. |
| `allocator`, `buffer`, `buftype`, `file_descriptor`, `condition`, `type` | Выделитель памяти, нативный буфер и его тип/дескриптор либо условие создаваемого sync. |

- [`image\gpu\CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L5963) — Создать контекст GPU.
- [`image\gpu\CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L25810) — Создать контекст GPU.
- [`image\gpu\CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L29077) — Создать контекст двумерной отрисовки окна.
- [`image\gpu\CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L25815) — Создать контекст двумерной отрисовки окна с указанными свойствами.
- [`image\gpu\CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L7338) — Создать окно и средство отрисовки по умолчанию.
- [`image\gpu\DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L27219) — Уничтожить контекст GPU, созданный SDL_CreateGPUDevice.
- [`image\gpu\DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L27806) — Уничтожить контекст отрисовки окна и освободить все связанные текстуры.
- [`image\gpu\Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L29066) — Создать NSView/UIView на основе CAMetalLayer и присоединить к указанному окну.
- [`image\gpu\Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L26479) — Уничтожить объект SDL_MetalView.
- [`image\gpu\ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L27438) — Освободить окно, удалив его swapchain.
- [`image\gpu\Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L7610) — Создать поверхность отрисовки Vulkan для окна.
- [`image\gpu\Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L6608) — Уничтожить поверхность отрисовки Vulkan для окна.
- [`image\gpu\eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L6260)
- [`image\gpu\eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L6754)
- [`image\gpu\eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L7125)
- [`image\gpu\eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L6694)
- [`image\gpu\eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L6699)
- [`image\gpu\eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L26805)
- [`image\gpu\eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L7070)
- [`image\gpu\eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L6485)
- [`image\gpu\eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L6247)
- [`image\gpu\eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L6497)
- [`image\gpu\eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L6098)
- [`image\gpu\eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L6103)
- [`image\gpu\eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L6116)
- [`image\gpu\eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L6121)
- [`image\gpu\eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6759)
- [`image\gpu\eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L5975)
- [`image\gpu\eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L6764)
- [`image\gpu\eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L6273)
- [`image\gpu\eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L6679)
- [`image\gpu\eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L7137)
- [`image\gpu\eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L7142)
- [`image\gpu\eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L7147)
- [`image\gpu\eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L25120)
- [`image\gpu\eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L6286)
- [`image\gpu\eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L25096)
- [`image\gpu\eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L25125)
- [`image\gpu\eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L25130)
- [`image\gpu\eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L25213)
- [`image\gpu\eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L25279)
- [`image\gpu\eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L25393)
- [`image\gpu\eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L25398)
- [`image\gpu\eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L26344)
- [`image\gpu\eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L6922)
- [`image\gpu\eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L25319)
- [`image\gpu\eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L24572)
- [`image\gpu\eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6531)
- [`image\gpu\eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L25238)
- [`image\gpu\eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L25256)

<a id="family-context-present"></a>
### Поверхности и показ кадра

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `window`, `dpy`, `instance`, `physicalDevice` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `surface`, `surf`, `external_win_id`, `external_win_ids`, `external_ref_id` | Поверхность/окно показа и внешние идентификаторы, связывающие их с оконной системой. |
| `command_buffer`, `queueFamilyIndex`, `present_mode`, `swapchain_composition`, `swapchain_texture` | Командный буфер, очередь показа, режим swapchain и текстура получаемого кадра. |
| `swapchain_texture_width`, `swapchain_texture_height` | Выходные размеры полученной текстуры swapchain. |
| `interval`, `policy`, `mode`, `time` | Интервал синхронизации показа, политика/режим обновления или запрашиваемое время показа. |
| `rects`, `n_rects`, `numRects`, `box`, `x`, `y`, `z`, `w`, `v`, `window_x`, `window_y` | Области обновления и их число либо координаты размещения поверхности в оконной системе. |
| `attrib_list`, `window_attributes`, `attribute`, `value`, `readdraw`, `count`, `num_entries` | Свойства поверхности и значения; readdraw выбирает чтение/рисование, count/num_entries задают размер списка. |

- [`image\gpu\AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L26986) — Получить текстуру для вывода на экран.
- [`image\gpu\ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L27423) — Закрепить окно и создать для него цепочку показа кадров.
- [`image\gpu\GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L27433) — Получить формат текстуры цепочки показа для окна.
- [`image\gpu\GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L27836) — Получить окно, связанное со средством отрисовки.
- [`image\gpu\RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L7267) — Преобразовать точку из координат окна в координаты отрисовки.
- [`image\gpu\RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L7281) — Преобразовать точку из координат отрисовки в координаты окна.
- [`image\gpu\SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L8153) — Изменить параметры цепочки показа для закреплённого окна.
- [`image\gpu\Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L25680) — Проверить поддержку показа кадров заданным физическим устройством и семейством очередей.
- [`image\gpu\WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L26991) — Заблокировать поток до доступности текстуры цепочки показа и получить эту текстуру.
- [`image\gpu\WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L27443) — Заблокировать поток до доступности текстуры цепочки показа.
- [`image\gpu\WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L7964) — Проверить поддержку режима показа кадров окном.
- [`image\gpu\WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L7976) — Проверить поддержку способа композиции цепочки показа окном.
- [`image\gpu\eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L25458)
- [`image\gpu\eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L6909)
- [`image\gpu\eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L6897)
- [`image\gpu\eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L25469)
- [`image\gpu\eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L25895)
- [`image\gpu\eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L6567)
- [`image\gpu\eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L25355)
- [`image\gpu\eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L6555)
- [`image\gpu\eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L6338)
- [`image\gpu\eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L6343)
- [`image\gpu\eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L6348)
- [`image\gpu\eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L25302)
- [`image\gpu\eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L25284)
- [`image\gpu\eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L6361)
- [`image\gpu\eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L6366)
- [`image\gpu\eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L6079)
- [`image\gpu\eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L6084)
- [`image\gpu\eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L25141)
- [`image\gpu\eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L25289)
- [`image\gpu\glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L3096)
- [`image\gpu\glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L3101)
- [`image\gpu\glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L3106)
- [`image\gpu\glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L28859)
- [`image\gpu\glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L28864)
- [`image\gpu\glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L28869)
- [`image\gpu\glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L26613)
- [`image\gpu\glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L26618)
- [`image\gpu\glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L26623)
- [`image\gpu\glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L28874)
- [`image\gpu\glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L28879)
- [`image\gpu\glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L28884)
- [`image\gpu\glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L3572)
- [`image\gpu\glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L3577)
- [`image\gpu\glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L3582)
- [`image\gpu\glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L28889)
- [`image\gpu\glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L28894)
- [`image\gpu\glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L28899)
- [`image\gpu\glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L26628)
- [`image\gpu\glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L26633)
- [`image\gpu\glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L26638)
- [`image\gpu\glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L28904)
- [`image\gpu\glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L28909)
- [`image\gpu\glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L28914)
- [`image\gpu\glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L3138)
- [`image\gpu\glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L3143)
- [`image\gpu\glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L3148)
- [`image\gpu\glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L28919)
- [`image\gpu\glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L28924)
- [`image\gpu\glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L28929)
- [`image\gpu\glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L26705)
- [`image\gpu\glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L26710)
- [`image\gpu\glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L26715)
- [`image\gpu\glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L28934)
- [`image\gpu\glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L28939)
- [`image\gpu\glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L28944)
- [`image\gpu\glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L3627)
- [`image\gpu\glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L3632)
- [`image\gpu\glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L3637)
- [`image\gpu\glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L28949)
- [`image\gpu\glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L28954)
- [`image\gpu\glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L28959)
- [`image\gpu\glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L26720)
- [`image\gpu\glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L26725)
- [`image\gpu\glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L26730)
- [`image\gpu\glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L28964)
- [`image\gpu\glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L28969)
- [`image\gpu\glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L28974)
- [`image\gpu\glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L3171)
- [`image\gpu\glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L28979)
- [`image\gpu\glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L26773)
- [`image\gpu\glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L28984)
- [`image\gpu\glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L3660)
- [`image\gpu\glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L28989)
- [`image\gpu\glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L26778)
- [`image\gpu\glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L28994)
- [`image\gpu\glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L11587)
- [`image\gpu\sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L64052)
- [`image\gpu\sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L64062)
- [`image\gpu\sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L64082)
- [`image\gpu\sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L64172)
- [`image\gpu\sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L64177)
- [`image\gpu\sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L64192)

<a id="family-context-binding"></a>
### Текущий контекст и нативные дескрипторы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `dpy`, `display` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `ctx`, `draw`, `read`, `surface`, `surf`, `pixmap`, `native_display`, `config`, `configs`, `config_size`, `num_config` | Контекст и поверхности чтения/рисования; config/configs — конфигурация или массив найденных конфигураций с ёмкостью и выходным количеством. |
| `api`, `platform`, `attrib_list`, `context_attributes`, `attribute`, `desc` | Выбираемый API/платформа и параметры контекста или нативного запроса. |
| `image`, `pImage`, `view`, `buffer`, `handle`, `object`, `objectType`, `name`, `names`, `target` | Нативный ресурс, его тип и имя; pImage — выходное место для изображения. |
| `devices`, `max_devices`, `num_devices`, `layers`, `max_layers`, `num_layers`, `ports`, `max_ports`, `num_ports` | Выходные массивы устройств, слоёв или портов, их ёмкости и фактические количества. |
| `formats`, `max_formats`, `num_formats`, `modifiers`, `max_modifiers`, `num_modifiers`, `fourcc`, `external_only` | Поддерживаемые форматы и модификаторы хранения. Массивы сопровождаются ёмкостью и количеством; external_only сообщает ограничение внешними изображениями. |
| `fds`, `num_planes`, `strides`, `offsets`, `stride`, `offset`, `width`, `height` | Дескрипторы плоскостей изображения, их количество, шаги строк и смещения в байтах, размеры изображения. |
| `rates`, `rate_size`, `num_rates`, `numerator`, `denominator` | Частоты обновления: массив и его ёмкость/количество либо дробь numerator/denominator. |
| `frameId`, `timestamp`, `timestamps`, `numTimestamps`, `timeout` | Идентификатор кадра, запрашиваемые временные метки и предел ожидания. Единицы timeout определяются выбранным EGL-методом. |
| `sync`, `stream`, `wait_semaphore`, `signal_semaphore`, `wait_stage_mask` | Объект синхронизации/поток и семафоры ожидания/сигнала; маска задаёт этапы GPU, ожидающие семафор. |
| `external_ref_id`, `external_ref_ids`, `external_win_id`, `display_id` | Идентификаторы ресурсов внешней оконной системы. |
| `get`, `set`, `callback`, `data`, `event`, `flags`, `mode`, `engine`, `aux` | Обработчики интеграции, данные/событие приложения и выбранные флаги/режим обмена. |
| `cursor`, `procname`, `path`, `label`, `layer`, `port`, `format`, `value`, `values`, `size`, `max_size`, `count`, `n`, `num_entries`, `n_rects`, `rects`, `x`, `y` | Курсор, имя нативной функции/объекта или путь; в запросах свойств передаются селектор и место результата, а списки сопровождаются ёмкостью/количеством. |

- [`image\gpu\AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L7837) — Добавить набор семафоров синхронизации для текущего кадра.
- [`image\gpu\GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L27821) — Получить кодировщик команд Metal для текущего кадра.
- [`image\gpu\GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L27826) — Получить CAMetalLayer, связанный со средством отрисовки Metal.
- [`image\gpu\Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L26484) — Получить указатель на CAMetalLayer, лежащий в основе указанного представления.
- [`image\gpu\Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L27204) — Получить расширения экземпляра Vulkan, необходимые для vkCreateInstance.
- [`image\gpu\Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L24537) — Получить адрес функции vkGetInstanceProcAddr.
- [`image\gpu\Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L27620) — Динамически подключить загрузчик Vulkan.
- [`image\gpu\Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L32743) — Выгрузить библиотеку Vulkan, ранее загруженную через `SDL_Vulkan_LoadLibrary()`.
- [`image\gpu\eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L29142)
- [`image\gpu\eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L25314)
- [`image\gpu\eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L6775)
- [`image\gpu\eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L6844)
- [`image\gpu\eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L6591)
- [`image\gpu\eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L25433)
- [`image\gpu\eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L25438)
- [`image\gpu\eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L26381)
- [`image\gpu\eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L6885)
- [`image\gpu\eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L7508)
- [`image\gpu\eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L25481)
- [`image\gpu\eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L25343)
- [`image\gpu\eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L5924)
- [`image\gpu\eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L25403)
- [`image\gpu\eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L6415)
- [`image\gpu\eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L6429)
- [`image\gpu\eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L6443)
- [`image\gpu\eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L26349)
- [`image\gpu\eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L6220)
- [`image\gpu\eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L25331)
- [`image\gpu\eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L6234)
- [`image\gpu\eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L6829)
- [`image\gpu\eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L24542)
- [`image\gpu\eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L24547)
- [`image\gpu\eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L25065)
- [`image\gpu\eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L25075)
- [`image\gpu\eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L25080)
- [`image\gpu\eglGetError`](../../docs/core_catalog/bindings/image.lm2#L24552)
- [`image\gpu\eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L25367)
- [`image\gpu\eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L6031)
- [`image\gpu\eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L6147)
- [`image\gpu\eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L26815)
- [`image\gpu\eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L6579)
- [`image\gpu\eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L6858)
- [`image\gpu\eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L6872)
- [`image\gpu\eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L16888)
- [`image\gpu\eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L16893)
- [`image\gpu\eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L27640)
- [`image\gpu\eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L25218)
- [`image\gpu\eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L6379)
- [`image\gpu\eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6384)
- [`image\gpu\eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L6620)
- [`image\gpu\eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L24557)
- [`image\gpu\eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L24562)
- [`image\gpu\eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L7084)
- [`image\gpu\eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L25109)
- [`image\gpu\eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L25154)
- [`image\gpu\eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L25190)
- [`image\gpu\eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L25382)
- [`image\gpu\eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L24567)
- [`image\gpu\eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L6299)
- [`image\gpu\eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L6743)
- [`image\gpu\eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L6456)
- [`image\gpu\eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L6178)
- [`image\gpu\eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L25055)
- [`image\gpu\eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L6934)
- [`image\gpu\eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L6468)
- [`image\gpu\eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6509)
- [`image\gpu\eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L6473)
- [`image\gpu\eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L6134)
- [`image\gpu\eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L6400)
- [`image\gpu\eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L6791)
- [`image\gpu\eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L6543)
- [`image\gpu\eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L6312)
- [`image\gpu\eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L25166)
- [`image\gpu\eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L6325)
- [`image\gpu\eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L25202)
- [`image\gpu\eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6651)
- [`image\gpu\eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L6206)
- [`image\gpu\eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L6656)
- [`image\gpu\eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L6637)
- [`image\gpu\eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L6661)
- [`image\gpu\eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L6666)
- [`image\gpu\eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L25177)
- [`image\gpu\eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L6047)
- [`image\gpu\eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L6816)
- [`image\gpu\eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L25223)
- [`image\gpu\eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L6001)
- [`image\gpu\eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L6074)
- [`image\gpu\eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6713)
- [`image\gpu\eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L6163)
- [`image\gpu\eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L6731)
- [`image\gpu\eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L7000)
- [`image\gpu\eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L6061)
- [`image\gpu\eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6718)
- [`image\gpu\eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6521)
- [`image\gpu\eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L25228)
- [`image\gpu\eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L6526)
- [`image\gpu\eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L25233)
- [`image\gpu\eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L25268)
- [`image\gpu\eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L25243)
- [`image\gpu\eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L6192)
- [`image\gpu\eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L25085)
- [`image\gpu\eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L6780)
- [`image\gpu\eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L6596)
- [`image\gpu\eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L24577)
- [`image\gpu\eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L24582)
- [`image\gpu\eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L25448)
- [`image\gpu\eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L25415)
- [`image\gpu\eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L25420)
- [`image\gpu\sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L64057)
- [`image\gpu\sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L63819)
- [`image\gpu\sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L64097)
- [`image\gpu\sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L64102)

<a id="family-context-input"></a>
### Курсор и ввод

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс касания в текущем событии. |
| `lock` | Блокировка курсора, его видимость и выбранная форма. |
| `request`, `str` | Запрос доступа к перетаскиваемому файлу либо текст буфера обмена. |

- [`image\gpu\sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L64122)
- [`image\gpu\sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L63238)
- [`image\gpu\sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L64132)
- [`image\gpu\sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L64137)
- [`image\gpu\sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L65646)
- [`image\gpu\sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L63243)
- [`image\gpu\sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L64187)
- [`image\gpu\sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L62754)
- [`image\gpu\sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L64197)
- [`image\gpu\sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L64202)
- [`image\gpu\sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L65737)

<a id="family-context-properties"></a>
### Параметры окна и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `window` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `desc`, `props` | Настройки приложения/окна, объект свойств и описание значков окна. |
| `format_flags`, `texture`, `name` | Проверяемые форматы GPU, текстура или имя запрашиваемой возможности/драйвера. |

- [`image\gpu\GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L25820) — Проверить поддержку среды выполнения GPU.
- [`image\gpu\GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L6802) — Проверить поддержку среды выполнения GPU.
- [`image\gpu\GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L27234)
- [`image\gpu\GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L27239) — Получить свойства устройства GPU.
- [`image\gpu\GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L27816)
- [`image\gpu\GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L29061) — Получить средство отрисовки, связанное с окном.
- [`image\gpu\GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L28215) — Получить средство отрисовки, создавшее SDL_Texture.
- [`image\gpu\GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L27841) — Получить имя средства отрисовки.
- [`image\gpu\GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L27846) — Получить свойства средства отрисовки.
- [`image\gpu\sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L64067)
- [`image\gpu\sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L64072)
- [`image\gpu\sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L64087)
- [`image\gpu\sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L64092)
- [`image\gpu\sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L64127)
- [`image\gpu\sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L64142)
- [`image\gpu\sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L64147)
- [`image\gpu\sapp_height`](../../docs/core_catalog/bindings/image.lm2#L64157)
- [`image\gpu\sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L64162)
- [`image\gpu\sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L64167)
- [`image\gpu\sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L64182)
- [`image\gpu\sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L64207)
- [`image\gpu\sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L64212)
- [`image\gpu\sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L64217)
- [`image\gpu\sapp_run`](../../docs/core_catalog/bindings/image.lm2#L65383)
- [`image\gpu\sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L64222)

<a id="family-context-events"></a>
### События и время кадра

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ask` | Признак запроса подтверждения перед закрытием вкладки/окна приложения. |

- [`image\gpu\sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L64077)
- [`image\gpu\sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L64107)
- [`image\gpu\sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L64112)
- [`image\gpu\sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L64117)
- [`image\gpu\sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L62744)

<a id="family-context-environment"></a>
### Backend и окружение приложения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pname`, `params` | Селектор и данные расширения igloo; формат params задаётся выбранным pname. |

- [`image\gpu\glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L16135)
- [`image\gpu\lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L64047)
- [`image\gpu\sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L64152)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
