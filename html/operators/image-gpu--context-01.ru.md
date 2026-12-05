# Устройства, контексты и поверхности — 1

Устройства, контексты и поверхности — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L70158) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L77943) — Создать контекст GPU.
- [`image\gpu\CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L77944) — Создать контекст GPU.
- [`image\gpu\CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L77952) — Создать контекст двумерной отрисовки окна.
- [`image\gpu\CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L77953) — Создать контекст двумерной отрисовки окна с указанными свойствами.
- [`image\gpu\CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L77958) — Создать окно и средство отрисовки по умолчанию.
- [`image\gpu\DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L77959) — Уничтожить контекст GPU, созданный SDL_CreateGPUDevice.
- [`image\gpu\DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L77961) — Уничтожить контекст отрисовки окна и освободить все связанные текстуры.
- [`image\gpu\Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L78030) — Создать NSView/UIView на основе CAMetalLayer и присоединить к указанному окну.
- [`image\gpu\Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L78031) — Уничтожить объект SDL_MetalView.
- [`image\gpu\ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L78047) — Освободить окно, удалив его swapchain.
- [`image\gpu\Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L78111) — Создать поверхность отрисовки Vulkan для окна.
- [`image\gpu\Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L78112) — Уничтожить поверхность отрисовки Vulkan для окна.
- [`image\gpu\eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L78140)
- [`image\gpu\eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L78141)
- [`image\gpu\eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L78142)
- [`image\gpu\eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L78143)
- [`image\gpu\eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L78144)
- [`image\gpu\eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L78145)
- [`image\gpu\eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L78146)
- [`image\gpu\eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L78147)
- [`image\gpu\eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L78148)
- [`image\gpu\eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L78149)
- [`image\gpu\eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L78150)
- [`image\gpu\eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L78151)
- [`image\gpu\eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L78152)
- [`image\gpu\eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L78153)
- [`image\gpu\eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L78154)
- [`image\gpu\eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L78155)
- [`image\gpu\eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L78156)
- [`image\gpu\eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L78157)
- [`image\gpu\eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L78158)
- [`image\gpu\eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L78159)
- [`image\gpu\eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L78160)
- [`image\gpu\eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L78161)
- [`image\gpu\eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L78162)
- [`image\gpu\eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L78163)
- [`image\gpu\eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L78165)
- [`image\gpu\eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L78166)
- [`image\gpu\eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L78167)
- [`image\gpu\eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L78168)
- [`image\gpu\eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L78169)
- [`image\gpu\eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L78170)
- [`image\gpu\eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L78171)
- [`image\gpu\eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L78172)
- [`image\gpu\eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L78205)
- [`image\gpu\eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L78244)
- [`image\gpu\eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L78245)
- [`image\gpu\eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L78260)
- [`image\gpu\eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L78261)
- [`image\gpu\eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L78264)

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

- [`image\gpu\AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L77915) — Получить текстуру для вывода на экран.
- [`image\gpu\ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L77936) — Закрепить окно и создать для него цепочку показа кадров.
- [`image\gpu\GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L77990) — Получить формат текстуры цепочки показа для окна.
- [`image\gpu\GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L78012) — Получить окно, связанное со средством отрисовки.
- [`image\gpu\RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L78050) — Преобразовать точку из координат окна в координаты отрисовки.
- [`image\gpu\RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L78051) — Преобразовать точку из координат отрисовки в координаты окна.
- [`image\gpu\SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L78081) — Изменить параметры цепочки показа для закреплённого окна.
- [`image\gpu\Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L78114) — Проверить поддержку показа кадров заданным физическим устройством и семейством очередей.
- [`image\gpu\WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L78118) — Заблокировать поток до доступности текстуры цепочки показа и получить эту текстуру.
- [`image\gpu\WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L78121) — Заблокировать поток до доступности текстуры цепочки показа.
- [`image\gpu\WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L78122) — Проверить поддержку режима показа кадров окном.
- [`image\gpu\WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L78123) — Проверить поддержку способа композиции цепочки показа окном.
- [`image\gpu\eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L78132)
- [`image\gpu\eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L78136)
- [`image\gpu\eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L78137)
- [`image\gpu\eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L78138)
- [`image\gpu\eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L78184)
- [`image\gpu\eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L78207)
- [`image\gpu\eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L78212)
- [`image\gpu\eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L78227)
- [`image\gpu\eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L78240)
- [`image\gpu\eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L78241)
- [`image\gpu\eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L78242)
- [`image\gpu\eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L78265)
- [`image\gpu\eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L78266)
- [`image\gpu\eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L78267)
- [`image\gpu\eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L78268)
- [`image\gpu\eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L78269)
- [`image\gpu\eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L78270)
- [`image\gpu\eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L78271)
- [`image\gpu\eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L78274)
- [`image\gpu\glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L81426)
- [`image\gpu\glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L81427)
- [`image\gpu\glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L81428)
- [`image\gpu\glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L81429)
- [`image\gpu\glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L81430)
- [`image\gpu\glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L81431)
- [`image\gpu\glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L81432)
- [`image\gpu\glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L81433)
- [`image\gpu\glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L81434)
- [`image\gpu\glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L81435)
- [`image\gpu\glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L81436)
- [`image\gpu\glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L81437)
- [`image\gpu\glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L81438)
- [`image\gpu\glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L81439)
- [`image\gpu\glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L81440)
- [`image\gpu\glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L81441)
- [`image\gpu\glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L81442)
- [`image\gpu\glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L81443)
- [`image\gpu\glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L81444)
- [`image\gpu\glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L81445)
- [`image\gpu\glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L81446)
- [`image\gpu\glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L81447)
- [`image\gpu\glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L81448)
- [`image\gpu\glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L81449)
- [`image\gpu\glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L81450)
- [`image\gpu\glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L81451)
- [`image\gpu\glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L81452)
- [`image\gpu\glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L81453)
- [`image\gpu\glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L81454)
- [`image\gpu\glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L81455)
- [`image\gpu\glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L81456)
- [`image\gpu\glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L81457)
- [`image\gpu\glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L81458)
- [`image\gpu\glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L81459)
- [`image\gpu\glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L81460)
- [`image\gpu\glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L81461)
- [`image\gpu\glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L81462)
- [`image\gpu\glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L81463)
- [`image\gpu\glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L81464)
- [`image\gpu\glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L81465)
- [`image\gpu\glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L81466)
- [`image\gpu\glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L81467)
- [`image\gpu\glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L81468)
- [`image\gpu\glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L81469)
- [`image\gpu\glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L81470)
- [`image\gpu\glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L81471)
- [`image\gpu\glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L81472)
- [`image\gpu\glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L81473)
- [`image\gpu\glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L81474)
- [`image\gpu\glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L81475)
- [`image\gpu\glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L81476)
- [`image\gpu\glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L81477)
- [`image\gpu\glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L81478)
- [`image\gpu\glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L81479)
- [`image\gpu\glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L81480)
- [`image\gpu\glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L81481)
- [`image\gpu\glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L81482)
- [`image\gpu\sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L81485)
- [`image\gpu\sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L81487)
- [`image\gpu\sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L81492)
- [`image\gpu\sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L81514)
- [`image\gpu\sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L81515)
- [`image\gpu\sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L81519)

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

- [`image\gpu\AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L77916) — Добавить набор семафоров синхронизации для текущего кадра.
- [`image\gpu\GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L78003) — Получить кодировщик команд Metal для текущего кадра.
- [`image\gpu\GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L78004) — Получить CAMetalLayer, связанный со средством отрисовки Metal.
- [`image\gpu\Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L78032) — Получить указатель на CAMetalLayer, лежащий в основе указанного представления.
- [`image\gpu\Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L78113) — Получить расширения экземпляра Vulkan, необходимые для vkCreateInstance.
- [`image\gpu\Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L78115) — Получить адрес функции vkGetInstanceProcAddr.
- [`image\gpu\Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L78116) — Динамически подключить загрузчик Vulkan.
- [`image\gpu\Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L78117) — Выгрузить библиотеку Vulkan, ранее загруженную через `SDL_Vulkan_LoadLibrary()`.
- [`image\gpu\eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L78124)
- [`image\gpu\eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L78125)
- [`image\gpu\eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L78126)
- [`image\gpu\eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L78127)
- [`image\gpu\eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L78128)
- [`image\gpu\eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L78129)
- [`image\gpu\eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L78130)
- [`image\gpu\eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L78131)
- [`image\gpu\eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L78133)
- [`image\gpu\eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L78134)
- [`image\gpu\eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L78135)
- [`image\gpu\eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L78139)
- [`image\gpu\eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L78164)
- [`image\gpu\eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L78173)
- [`image\gpu\eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L78174)
- [`image\gpu\eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L78175)
- [`image\gpu\eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L78176)
- [`image\gpu\eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L78177)
- [`image\gpu\eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L78178)
- [`image\gpu\eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L78179)
- [`image\gpu\eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L78180)
- [`image\gpu\eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L78181)
- [`image\gpu\eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L78182)
- [`image\gpu\eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L78183)
- [`image\gpu\eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L78185)
- [`image\gpu\eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L78186)
- [`image\gpu\eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L78187)
- [`image\gpu\eglGetError`](../../docs/core_catalog/bindings/image.lm2#L78188)
- [`image\gpu\eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L78189)
- [`image\gpu\eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L78190)
- [`image\gpu\eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L78191)
- [`image\gpu\eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L78192)
- [`image\gpu\eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L78193)
- [`image\gpu\eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L78194)
- [`image\gpu\eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L78195)
- [`image\gpu\eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L78196)
- [`image\gpu\eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L78197)
- [`image\gpu\eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L78198)
- [`image\gpu\eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L78199)
- [`image\gpu\eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L78200)
- [`image\gpu\eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L78201)
- [`image\gpu\eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L78202)
- [`image\gpu\eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L78203)
- [`image\gpu\eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L78204)
- [`image\gpu\eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L78206)
- [`image\gpu\eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L78208)
- [`image\gpu\eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L78209)
- [`image\gpu\eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L78210)
- [`image\gpu\eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L78211)
- [`image\gpu\eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L78213)
- [`image\gpu\eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L78214)
- [`image\gpu\eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L78215)
- [`image\gpu\eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L78216)
- [`image\gpu\eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L78217)
- [`image\gpu\eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L78218)
- [`image\gpu\eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L78219)
- [`image\gpu\eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L78220)
- [`image\gpu\eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L78221)
- [`image\gpu\eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L78222)
- [`image\gpu\eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L78223)
- [`image\gpu\eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L78224)
- [`image\gpu\eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L78225)
- [`image\gpu\eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L78226)
- [`image\gpu\eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L78228)
- [`image\gpu\eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L78229)
- [`image\gpu\eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L78230)
- [`image\gpu\eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L78231)
- [`image\gpu\eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L78232)
- [`image\gpu\eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L78233)
- [`image\gpu\eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L78234)
- [`image\gpu\eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L78235)
- [`image\gpu\eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L78236)
- [`image\gpu\eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L78237)
- [`image\gpu\eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L78238)
- [`image\gpu\eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L78239)
- [`image\gpu\eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L78243)
- [`image\gpu\eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L78246)
- [`image\gpu\eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L78247)
- [`image\gpu\eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L78248)
- [`image\gpu\eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L78249)
- [`image\gpu\eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L78250)
- [`image\gpu\eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L78251)
- [`image\gpu\eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L78252)
- [`image\gpu\eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L78253)
- [`image\gpu\eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L78254)
- [`image\gpu\eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L78255)
- [`image\gpu\eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L78256)
- [`image\gpu\eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L78257)
- [`image\gpu\eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L78258)
- [`image\gpu\eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L78259)
- [`image\gpu\eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L78262)
- [`image\gpu\eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L78263)
- [`image\gpu\eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L78272)
- [`image\gpu\eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L78273)
- [`image\gpu\eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L78275)
- [`image\gpu\eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L78276)
- [`image\gpu\eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L78277)
- [`image\gpu\eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L78278)
- [`image\gpu\eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L78279)
- [`image\gpu\eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L78280)
- [`image\gpu\sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L81486)
- [`image\gpu\sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L81488)
- [`image\gpu\sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L81495)
- [`image\gpu\sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L81496)

<a id="family-context-input"></a>
### Курсор и ввод

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс касания в текущем событии. |
| `lock` | Блокировка курсора, его видимость и выбранная форма. |
| `request`, `str` | Запрос доступа к перетаскиваемому файлу либо текст буфера обмена. |

- [`image\gpu\sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L81500)
- [`image\gpu\sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L81501)
- [`image\gpu\sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L81503)
- [`image\gpu\sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L81504)
- [`image\gpu\sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L81512)
- [`image\gpu\sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L81513)
- [`image\gpu\sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L81517)
- [`image\gpu\sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L81518)
- [`image\gpu\sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L81520)
- [`image\gpu\sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L81521)
- [`image\gpu\sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L81527)

<a id="family-context-properties"></a>
### Параметры окна и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `window` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `desc`, `props` | Настройки приложения/окна, объект свойств и описание значков окна. |
| `format_flags`, `texture`, `name` | Проверяемые форматы GPU, текстура или имя запрашиваемой возможности/драйвера. |

- [`image\gpu\GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L77977) — Проверить поддержку среды выполнения GPU.
- [`image\gpu\GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L77978) — Проверить поддержку среды выполнения GPU.
- [`image\gpu\GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L77985)
- [`image\gpu\GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L77986) — Получить свойства устройства GPU.
- [`image\gpu\GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L77988)
- [`image\gpu\GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L78013) — Получить средство отрисовки, связанное с окном.
- [`image\gpu\GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L78014) — Получить средство отрисовки, создавшее SDL_Texture.
- [`image\gpu\GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L78015) — Получить имя средства отрисовки.
- [`image\gpu\GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L78016) — Получить свойства средства отрисовки.
- [`image\gpu\sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L81489)
- [`image\gpu\sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L81490)
- [`image\gpu\sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L81493)
- [`image\gpu\sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L81494)
- [`image\gpu\sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L81502)
- [`image\gpu\sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L81505)
- [`image\gpu\sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L81506)
- [`image\gpu\sapp_height`](../../docs/core_catalog/bindings/image.lm2#L81508)
- [`image\gpu\sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L81509)
- [`image\gpu\sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L81510)
- [`image\gpu\sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L81516)
- [`image\gpu\sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L81522)
- [`image\gpu\sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L81523)
- [`image\gpu\sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L81524)
- [`image\gpu\sapp_run`](../../docs/core_catalog/bindings/image.lm2#L81525)
- [`image\gpu\sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L81526)

<a id="family-context-events"></a>
### События и время кадра

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ask` | Признак запроса подтверждения перед закрытием вкладки/окна приложения. |

- [`image\gpu\sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L81491)
- [`image\gpu\sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L81497)
- [`image\gpu\sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L81498)
- [`image\gpu\sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L81499)
- [`image\gpu\sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L81511)

<a id="family-context-environment"></a>
### Backend и окружение приложения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pname`, `params` | Селектор и данные расширения igloo; формат params задаётся выбранным pname. |

- [`image\gpu\glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L79597)
- [`image\gpu\lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L81484)
- [`image\gpu\sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L81507)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
