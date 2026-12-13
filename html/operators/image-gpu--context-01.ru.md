# Устройства, контексты и поверхности — 1

Устройства, контексты и поверхности — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L54962) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2661) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L43613)

  Создает context GPU.

  **Результат:** context GPU в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L43613):**

  ```lm2
  image\gpu\sdl\CreateGPUDevice(input_format_flags input_debug_mode input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя драйвера GPU может быть одним из следующих:

  - "vulkan": [Vulkan](CategoryGPU#vulkan)
  - "direct3d12": [D3D12](CategoryGPU#d3d12)
  - "metal": [Metal](CategoryGPU#metal)
  - NULL: пусть SDL выберет оптимальный драйвер.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUDeviceWithProperties
  са: SDL_GetGPUShaderFormats
  са: SDL_GetGPUDeviceDriver
  са: SDL_DestroyGPUDevice
  са: SDL_GPUSupportsShaderFormats

  </details>

  **Реализация C:** [SDL_gpu.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-695)

  Источник: [SDL_gpu.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2230) · [Адаптер LMX: image.lm2:43602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43602) · [SDL_gpu.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2256) · [Адаптер LMX: image.lm2:43602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43602)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26204e4daf4a2afc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CreateGPUDevice](https://wiki.libsdl.org/SDL3/SDL_CreateGPUDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10325)

  Создает context GPU.

  **Результат:** context GPU в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10325):**

  ```lm2
  image\gpu\sdl\CreateGPUDeviceWithProperties(input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот поддерживаемые свойства:

  - `SDL_PROP_GPU_DEVICE_CREATE_DEBUGMODE_BOOLEAN`: включить свойства и проверки режима отладки, по умолчанию — true.
  - `SDL_PROP_GPU_DEVICE_CREATE_PREFERLOWPOWER_BOOLEAN`: позволяет отдавать предпочтение энергоэффективности по сравнению с максимальной производительностью GPU, по умолчанию установлено значение false.
  - `SDL_PROP_GPU_DEVICE_CREATE_VERBOSE_BOOLEAN`: включить автоматическую регистрацию полезной отладочной информации при создании устройства, по умолчанию установлено значение true.
  - `SDL_PROP_GPU_DEVICE_CREATE_NAME_STRING`: имя используемого драйвера GPU, если требуется конкретный.
  - `SDL_PROP_GPU_DEVICE_CREATE_FEATURE_CLIP_DISTANCE_BOOLEAN`: включить функцию устройства Vulkan shaderClipDistance. Если отключено, расстояния отсечения не поддерживаются в коде shader: gl_ClipDistance[] встроенные элементы GLSL,
  SV_ClipDistance0/1 семантика HLSL и атрибут [[clip_distance]] элемента Metal. Отключение дополнительных функций позволяет приложению работать на некоторых старых устройствах Android. По умолчанию истинно.
  - `SDL_PROP_GPU_DEVICE_CREATE_FEATURE_DEPTH_CLAMPING_BOOLEAN`: включить функцию устройства Vulkan depthClamp. Если этот параметр отключен, поддержка зажима глубины отсутствует, и для enable_depth_clip в SDL_GPURasterizerState всегда должно быть установлено значение true. Отключение дополнительных функций позволяет приложению работать на некоторых старых устройствах Android. По умолчанию истинно.
  - `SDL_PROP_GPU_DEVICE_CREATE_FEATURE_INDIRECT_DRAW_FIRST_INSTANCE_BOOLEAN`:
  Включите функцию устройства Vulkan drawIndirectFirstInstance. Если отключено, argument first_instance SDL_GPUIndirectDrawCommand должен быть установлен в ноль. Отключение дополнительных функций позволяет приложению работать на некоторых старых устройствах Android. По умолчанию истинно.
  - `SDL_PROP_GPU_DEVICE_CREATE_FEATURE_ANISOTROPY_BOOLEAN`: включить функцию устройства Vulkan samplerAnisotropy. Если отключено, для enable_anisotropy или SDL_GPUSamplerCreateInfo должно быть установлено значение false. Отключение дополнительных функций позволяет приложению работать на некоторых старых устройствах Android.
  По умолчанию истинно.

  Это текущие свойства format shader:

  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_PRIVATE_BOOLEAN`: приложение может предоставлять shader для платформы NDA.
  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_SPIRV_BOOLEAN`: приложение может предоставлять shader SPIR-V, если это применимо.
  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_DXBC_BOOLEAN`: приложение может предоставлять shader DXBC, если применимо.
  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_DXIL_BOOLEAN`: приложение может предоставлять shader DXIL, если это применимо.
  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_MSL_BOOLEAN`: приложение может
  предоставьте shader MSL, если применимо.
  - `SDL_PROP_GPU_DEVICE_CREATE_SHADERS_METALLIB_BOOLEAN`: приложение может предоставлять библиотеки металлических shader, если это применимо.

  С бэкэндом D3D12:

  - `SDL_PROP_GPU_DEVICE_CREATE_D3D12_SEMANTIC_NAME_STRING`: префикс, используемый для всей семантики vertex, по умолчанию — "TEXCOORD".
  - `SDL_PROP_GPU_DEVICE_CREATE_D3D12_ALLOW_FEWER_RESOURCE_SLOTS_BOOLEAN`: . По умолчанию для поддержки D3D12 требуется уровень binding ресурсов 2.
  Однако приложение может установить для этого свойства значение true, чтобы включить поддержку уровня 1, если (и только если) приложение использует 8 или меньше ресурсов хранения на всех этапах shader. На момент написания это свойство полезно для графических процессоров Intel Haswell и Broadwell; другое оборудование либо поддерживает binding ресурсов уровня 2, либо не поддерживает D3D12 ни в каком качестве. По умолчанию ложь.
  - `SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_VERSION_NUMBER`: некоторые проверки функций по умолчанию возможны только в Windows 11. Установив это вместе с `SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_PATH_STRING` и поставив D3D12Core.dll из D3D12 Agility SDK, вы можете сделать эти проверки функций возможными на старых платформах. Предоставленная вами версия должна соответствовать версии, указанной в DLL.
  - `SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_PATH_STRING`: . Некоторые проверки функций по умолчанию возможны только в Windows 11. Установив это вместе с `SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_VERSION_NUMBER` и поставив D3D12Core.dll из D3D12 Agility SDK, вы можете сделать эти проверки функций возможными на старых платформах. Указанный вами путь должен быть относительным к пути к исполняемому файлу вашего приложения. Обязательно не помещайте DLL в тот же каталог, что и exe-файл; Microsoft настоятельно не рекомендует этого делать!

  С бэкэндом Vulkan:

  - `SDL_PROP_GPU_DEVICE_CREATE_VULKAN_REQUIRE_HARDWARE_ACCELERATION_BOOLEAN`:
  По умолчанию перечисление устройств Vulkan включает драйверы всех type, включая программные средства визуализации (например, драйвер Lavapipe Mesa).
  Это может быть полезно, если ваше приложение _requires_ SDL_GPU, , но если вы можете предоставить свой собственный резервный модуль визуализации (например, модуль визуализации OpenGL), для этого свойства можно установить значение true. По умолчанию ложь.
  - `SDL_PROP_GPU_DEVICE_CREATE_VULKAN_OPTIONS_POINTER`: pointer на
  structure SDL_GPUVulkanOptions, которая будет обработана во время создания устройства.
  Это позволяет настраивать различные параметры, специфичные для Vulkan, такие как увеличение версии API и выбор расширений помимо минимального набора, требуемого SDL.

  С серверной частью Metal: - `SDL_PROP_GPU_DEVICE_CREATE_METAL_ALLOW_MACFAMILY1_BOOLEAN`: по умолчанию для поддержки macOS требуется аппаратное обеспечение, которое Apple называет "MTLGPUFamilyMac2", или более новое. Однако приложение может установить для этого свойства значение true, чтобы включить поддержку оборудования "MTLGPUFamilyMac1", если (и только если) приложение не записывает texture sRGB. (Для истории: MacFamily1 также не поддерживает косвенные command buffer, разрешение глубины MSAA и разрешение/обратную связь по трафарету, но эти функции не представлены в SDL_GPU.)

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGPUShaderFormats
  са: SDL_GetGPUDeviceDriver
  са: SDL_DestroyGPUDevice
  са: SDL_GPUSupportsProperties

  </details>

  **Реализация C:** [SDL_gpu.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-713)

  Источник: [SDL_gpu.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2261) · [Адаптер LMX: image.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10318) · [SDL_gpu.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2373) · [Адаптер LMX: image.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10318)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5faf67029ae8d9a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CreateGPUDeviceWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateGPUDeviceWithProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L46146)

  Создайте context 2D-рендеринга для окна.

  **Результат:** действительный context рендеринга или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L46146):**

  ```lm2
  image\gpu\sdl\CreateRenderer(input_window input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вам нужен конкретный рендерер, вы можете указать его имя здесь. Список доступных средств визуализации можно получить, вызвав SDL_GetRenderDriver() несколько раз, с index от 0 до SDL_GetNumRenderDrivers()-1. . Если вам не нужен конкретный модуль визуализации, укажите NULL, и SDL попытается выбрать для вас лучший вариант на основе того, что доступно в системе пользователя.

  Если `name` представляет собой список, разделенный запятыми, SDL будет пробовать каждое имя в указанном порядке, пока одно из них не окажется успешным или все они не потерпят неудачу.

  По умолчанию размер рендеринга соответствует размеру окна в пикселях, но вы можете вызвать SDL_SetRenderLogicalPresentation(), чтобы изменить размер контента и параметры масштабирования.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateRendererWithProperties
  са: SDL_CreateSoftwareRenderer
  са: SDL_DestroyRenderer
  са: SDL_GetNumRenderDrivers
  са: SDL_GetRenderDriver
  са: SDL_GetRendererName

  </details>

  **Реализация C:** [SDL_render.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1281)

  Источник: [SDL_render.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-240) · [Адаптер LMX: image.lm2:46137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46137) · [SDL_render.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-273) · [Адаптер LMX: image.lm2:46137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46137)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f59d28df6c71de3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateRenderer](https://wiki.libsdl.org/SDL3/SDL_CreateRenderer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10336)

  Создайте context 2D-рендеринга для окна с указанными свойствами.

  **Результат:** действительный context рендеринга или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10336):**

  ```lm2
  image\gpu\sdl\CreateRendererWithProperties(input_props)
  ```

  <a id="worked-capi_a20834f9274d360e"></a>
  **Пример на LMX · `SDL_CreateRendererWithProperties`**

  Сохраним адрес, возвращённый `CreateRendererWithProperties`, и проверим его перед обращением к данным.

  ```lm2
  @image\gpu\sdl\SDL_Renderer: address := image\gpu\sdl\CreateRendererWithProperties(props)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот поддерживаемые свойства:

  - `SDL_PROP_RENDERER_CREATE_NAME_STRING`: имя используемого драйвера рендеринга, если требуется конкретный.
  - `SDL_PROP_RENDERER_CREATE_WINDOW_POINTER`: окно, в котором отображается рендеринг, требуется, если это не программный рендеринг с использованием поверхности.
  - `SDL_PROP_RENDERER_CREATE_SURFACE_POINTER`: поверхность, на которой отображается рендеринг, если вам нужен программный рендерер без окна.
  - `SDL_PROP_RENDERER_CREATE_OUTPUT_COLORSPACE_NUMBER`: значение SDL_Colorspace, описывающее цветовое пространство для вывода на дисплей, по умолчанию — SDL_COLORSPACE_SRGB. Средства визуализации direct3d11, direct3d12 и Metal поддерживают SDL_COLORSPACE_SRGB_LINEAR, которое представляет собой линейное цветовое пространство и поддерживает вывод HDR. Если вы выберете SDL_COLORSPACE_SRGB_LINEAR, рисунок по-прежнему будет использовать цветовое пространство sRGB, но значения могут выходить за пределы 1.0, а для содержимого HDR можно использовать texture format float (линейный).
  - `SDL_PROP_RENDERER_CREATE_PRESENT_VSYNC_NUMBER`: ненулевое значение, если вы хотите синхронизировать present с частотой обновления. Это свойство может принимать любое значение, поддерживаемое SDL_SetRenderVSync() для средства визуализации.

  С помощью SDL GPU renderer (начиная с SDL 3.4.0):

  - `SDL_PROP_RENDERER_CREATE_GPU_DEVICE_POINTER`:  устройство для использования с рендерером является необязательным.
  - `SDL_PROP_RENDERER_CREATE_GPU_SHADERS_SPIRV_BOOLEAN`: приложение может предоставлять shader SPIR-V для SDL_GPURenderState (необязательно).
  - `SDL_PROP_RENDERER_CREATE_GPU_SHADERS_DXIL_BOOLEAN`: приложение может предоставлять shader DXIL для SDL_GPURenderState (необязательно).
  - `SDL_PROP_RENDERER_CREATE_GPU_SHADERS_MSL_BOOLEAN`: приложение может предоставлять shader MSL для SDL_GPURenderState (необязательно).

  С помощью рендерера Vulkan:

  - `SDL_PROP_RENDERER_CREATE_VULKAN_INSTANCE_POINTER`: VkInstance для использования с средством рендеринга (необязательно).
  - `SDL_PROP_RENDERER_CREATE_VULKAN_SURFACE_NUMBER`: VkSurfaceKHR для использования с рендерером (необязательно).
  - `SDL_PROP_RENDERER_CREATE_VULKAN_PHYSICAL_DEVICE_POINTER`: VkPhysicalDevice для использования с средством рендеринга (необязательно).
  - `SDL_PROP_RENDERER_CREATE_VULKAN_DEVICE_POINTER`: VkDevice для использования с рендерером (необязательно).
  - `SDL_PROP_RENDERER_CREATE_VULKAN_GRAPHICS_QUEUE_FAMILY_INDEX_NUMBER`: index семейства queue, используемый для рендеринга.
  - `SDL_PROP_RENDERER_CREATE_VULKAN_PRESENT_QUEUE_FAMILY_INDEX_NUMBER`: index семейства queue, используемый для представления.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProperties
  са: SDL_CreateRenderer
  са: SDL_CreateSoftwareRenderer
  са: SDL_DestroyRenderer
  са: SDL_GetRendererName

  </details>

  **Реализация C:** [SDL_render.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1047)

  Источник: [SDL_render.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-275) · [Адаптер LMX: image.lm2:10329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10329) · [SDL_render.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-337) · [Адаптер LMX: image.lm2:10329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10329)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a20834f9274d360e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateRendererWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateRendererWithProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L43681)

  Создайте окно и средство рендеринга по умолчанию.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L43681):**

  ```lm2
  image\gpu\sdl\CreateWindowAndRenderer(input_title input_width input_height input_window_flags input_window input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateRenderer
  са: SDL_CreateWindow

  </details>

  **Реализация C:** [SDL_render.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-955)

  Источник: [SDL_render.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-218) · [Адаптер LMX: image.lm2:43665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43665) · [SDL_render.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-238) · [Адаптер LMX: image.lm2:43665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43665)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a18861130f24a825).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateWindowAndRenderer](https://wiki.libsdl.org/SDL3/SDL_CreateWindowAndRenderer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46989)

  Уничтожает context GPU, ранее возвращенный SDL_CreateGPUDevice.

  **Форма вызова [`SDL_DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46989):**

  ```lm2
  image\gpu\sdl\DestroyGPUDevice(input_device)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-753)

  Источник: [SDL_gpu.h:2426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2426) · [Адаптер LMX: image.lm2:46984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46984) · [SDL_gpu.h:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2435) · [Адаптер LMX: image.lm2:46984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46984)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e655f4dfc3367e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_DestroyGPUDevice](https://wiki.libsdl.org/SDL3/SDL_DestroyGPUDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L47146)

  Уничтожьте context рендеринга окна и освободите все связанные texture.

  **Форма вызова [`SDL_DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L47146):**

  ```lm2
  image\gpu\sdl\DestroyRenderer(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это следует вызывать перед уничтожением связанного окна.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateRenderer

  </details>

  **Реализация C:** [SDL_render.c:5704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5704)

  Источник: [SDL_render.h:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2640) · [Адаптер LMX: image.lm2:47141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47141) · [SDL_render.h:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2654) · [Адаптер LMX: image.lm2:47141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c282c5e4470067c5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyRenderer](https://wiki.libsdl.org/SDL3/SDL_DestroyRenderer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L47220)

  Создайте NSView/UIView на базе CAMetalLayer и прикрепите его к указанному окну.

  **Результат:** обрабатывать NSView или UIView.

  **Форма вызова [`SDL_Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L47220):**

  ```lm2
  image\gpu\sdl\Metal_CreateView(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В macOS это *не* связывает MTLDevice с CAMetalLayer самостоятельно. Это зависит от кода пользователя.

  Возвращенный handle можно привести непосредственно к NSView или UIView. Чтобы получить доступ к резервному CAMetalLayer, вызовите SDL_Metal_GetLayer().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Metal_DestroyView
  са: SDL_Metal_GetLayer

  </details>

  **Реализация C:** [SDL_video.c:6411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6411)

  Источник: [SDL_metal.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-55) · [Адаптер LMX: image.lm2:47213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47213) · [SDL_metal.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-75) · [Адаптер LMX: image.lm2:47213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1989e42c9a3e9c9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Metal_CreateView](https://wiki.libsdl.org/SDL3/SDL_Metal_CreateView) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L10241)

  Уничтожьте существующий object SDL_MetalView.

  **Форма вызова [`SDL_Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L10241):**

  ```lm2
  image\gpu\sdl\Metal_DestroyView(input_view)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать до SDL_DestroyWindow, если SDL_Metal_CreateView был вызван после SDL_CreateWindow.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Metal_CreateView

  </details>

  **Реализация C:** [SDL_video.c:6436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6436)

  Источник: [SDL_metal.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-77) · [Адаптер LMX: image.lm2:10236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10236) · [SDL_metal.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-91) · [Адаптер LMX: image.lm2:10236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10236)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dff96527f562768d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Metal_DestroyView](https://wiki.libsdl.org/SDL3/SDL_Metal_DestroyView) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44537)

  Отменяет права окна, разрушая его structure цепочки обмена.

  **Форма вызова [`SDL_ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44537):**

  ```lm2
  image\gpu\sdl\ReleaseWindowFromGPUDevice(input_device input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:3254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3254)

  Источник: [SDL_gpu.h:4155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4155) · [Адаптер LMX: image.lm2:44530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44530) · [SDL_gpu.h:4165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4165) · [Адаптер LMX: image.lm2:44530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44530)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf6f75dfeeb34f46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_ReleaseWindowFromGPUDevice](https://wiki.libsdl.org/SDL3/SDL_ReleaseWindowFromGPUDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L46132)

  Создайте поверхность рендеринга Vulkan для окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L46132):**

  ```lm2
  image\gpu\sdl\Vulkan_CreateSurface(input_window input_instance input_allocator input_surface)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `window` должен быть создан с flag `SDL_WINDOW_VULKAN`, а `instance` должен быть создан с включенными расширениями, возвращаемыми SDL_Vulkan_GetInstanceExtensions().

  Если `allocator` — NULL, Vulkan будет использовать системный allocator по умолчанию. Этот argument передается непосредственно в Vulkan и не используется самим SDL.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Vulkan_GetInstanceExtensions
  са: SDL_Vulkan_DestroySurface

  </details>

  **Реализация C:** [SDL_video.c:6332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6332)

  Источник: [SDL_vulkan.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-202) · [Адаптер LMX: image.lm2:46118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46118) · [SDL_vulkan.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-226) · [Адаптер LMX: image.lm2:46118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46118)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b96da2ef43159a23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_CreateSurface](https://wiki.libsdl.org/SDL3/SDL_Vulkan_CreateSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L43660)

  Уничтожить поверхность рендеринга Vulkan окна.

  **Форма вызова [`SDL_Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L43660):**

  ```lm2
  image\gpu\sdl\Vulkan_DestroySurface(input_instance input_surface input_allocator)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать до SDL_DestroyWindow, если SDL_Vulkan_CreateSurface был вызван после SDL_CreateWindow.

  `instance` должен быть создан с включенными расширениями, возвращаемыми SDL_Vulkan_GetInstanceExtensions(), а `surface` должен быть успешно создан вызовом SDL_Vulkan_CreateSurface().

  Если `allocator` — NULL, Vulkan будет использовать системный allocator по умолчанию. Этот argument передается непосредственно в Vulkan и не используется самим SDL.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Vulkan_GetInstanceExtensions
  са: SDL_Vulkan_CreateSurface

  </details>

  **Реализация C:** [SDL_video.c:6372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6372)

  Источник: [SDL_vulkan.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-231) · [Адаптер LMX: image.lm2:43650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43650) · [SDL_vulkan.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-254) · [Адаптер LMX: image.lm2:43650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16b282c6567d0369).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_DestroySurface](https://wiki.libsdl.org/SDL3/SDL_Vulkan_DestroySurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L10723)

  **Форма вызова [`eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L10723):**

  ```lm2
  image\gpu\sdl\eglCreateContext(input_dpy input_config input_share_context input_attrib_list)
  ```

  Источник: [SDL_egl.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-659) · [Адаптер LMX: image.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10709) · [eglCreateContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreateContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38f1afe03ba3ee35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L12298)

  **Форма вызова [`eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L12298):**

  ```lm2
  image\gpu\sdl\eglCreateDRMImageMESA(input_dpy input_attrib_list)
  ```

  Источник: [SDL_egl.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1945) · [Адаптер LMX: image.lm2:12291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edd6adb4012d2b5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12091)

  **Форма вызова [`eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12091):**

  ```lm2
  image\gpu\sdl\eglCreateFenceSyncNV(input_dpy input_condition input_attrib_list)
  ```

  Источник: [SDL_egl.h:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2277) · [Адаптер LMX: image.lm2:12082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12082) · [egl.xml:1206](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bb02722c026a8d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L10931)

  **Форма вызова [`eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L10931):**

  ```lm2
  image\gpu\sdl\eglCreateImage(input_dpy input_ctx input_target input_buffer input_attrib_list)
  ```

  Источник: [SDL_egl.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-855) · [Адаптер LMX: image.lm2:10918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10918) · [egl.xml:1212](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c22d1c1827bd2c98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10949)

  **Форма вызова [`eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10949):**

  ```lm2
  image\gpu\sdl\eglCreateImageKHR(input_dpy input_ctx input_target input_buffer input_attrib_list)
  ```

  Источник: [SDL_egl.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1062) · [Адаптер LMX: image.lm2:10936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10936) · [egl.xml:1220](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8bdced82d567450).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L47254)

  **Форма вызова [`eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L47254):**

  ```lm2
  image\gpu\sdl\eglCreateNativeClientBufferANDROID(input_attrib_list)
  ```

  Источник: [SDL_egl.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1339) · [Адаптер LMX: image.lm2:47249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47249)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55db9b9fe25014fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L12033)

  **Форма вызова [`eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L12033):**

  ```lm2
  image\gpu\sdl\eglCreatePbufferFromClientBuffer(input_dpy input_buftype input_buffer input_config input_attrib_list)
  ```

  Источник: [SDL_egl.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-753) · [Адаптер LMX: image.lm2:12017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12017) · [eglCreatePbufferFromClientBuffer.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePbufferFromClientBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9171566abef70749).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L10887)

  **Форма вызова [`eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L10887):**

  ```lm2
  image\gpu\sdl\eglCreatePbufferSurface(input_dpy input_config input_attrib_list)
  ```

  Источник: [SDL_egl.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-660) · [Адаптер LMX: image.lm2:10876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10876) · [eglCreatePbufferSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePbufferSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_982c62c8700db0d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10739)

  **Форма вызова [`eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10739):**

  ```lm2
  image\gpu\sdl\eglCreatePixmapSurface(input_dpy input_config input_pixmap input_attrib_list)
  ```

  Источник: [SDL_egl.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-661) · [Адаптер LMX: image.lm2:10728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10728) · [egl.xml:1246](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5e8d23736f7b828).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L10901)

  **Форма вызова [`eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L10901):**

  ```lm2
  image\gpu\sdl\eglCreatePixmapSurfaceHI(input_dpy input_config input_pixmap)
  ```

  Источник: [SDL_egl.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1906) · [Адаптер LMX: image.lm2:10892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10892) · [egl.xml:1253](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1253)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_565790107e0894d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10803)

  **Форма вызова [`eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10803):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformPixmapSurface(input_dpy input_config input_native_pixmap input_attrib_list)
  ```

  Источник: [SDL_egl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-859) · [Адаптер LMX: image.lm2:10792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10792) · [egl.xml:1259](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2bfd70533e5b6f87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10836)

  **Форма вызова [`eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10836):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformPixmapSurfaceEXT(input_dpy input_config input_native_pixmap input_attrib_list)
  ```

  Источник: [SDL_egl.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1756) · [Адаптер LMX: image.lm2:10825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10825) · [egl.xml:1266](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d8843da2e358674).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10820)

  **Форма вызова [`eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10820):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformWindowSurface(input_dpy input_config input_native_window input_attrib_list)
  ```

  Источник: [SDL_egl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-858) · [Адаптер LMX: image.lm2:10807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10807) · [eglCreatePlatformWindowSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePlatformWindowSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_371fb568ecc4b1a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10851)

  **Форма вызова [`eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10851):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformWindowSurfaceEXT(input_dpy input_config input_native_window input_attrib_list)
  ```

  Источник: [SDL_egl.h:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1755) · [Адаптер LMX: image.lm2:10840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10840) · [egl.xml:1280](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1280)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1936c364cfdda89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12250)

  **Форма вызова [`eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12250):**

  ```lm2
  image\gpu\sdl\eglCreateStreamAttribKHR(input_dpy input_attrib_list)
  ```

  Источник: [SDL_egl.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1222) · [Адаптер LMX: image.lm2:12243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09ae6b1d0cd8b210).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11062)

  **Форма вызова [`eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11062):**

  ```lm2
  image\gpu\sdl\eglCreateStreamFromFileDescriptorKHR(input_dpy input_file_descriptor)
  ```

  Источник: [SDL_egl.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1255) · [Адаптер LMX: image.lm2:11055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11055) · [egl.xml:1287](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1287)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c511b3722d6a48f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L12309)

  **Форма вызова [`eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L12309):**

  ```lm2
  image\gpu\sdl\eglCreateStreamKHR(input_dpy input_attrib_list)
  ```

  Источник: [SDL_egl.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1204) · [Адаптер LMX: image.lm2:12302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12302)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa4d0fab086dd3fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L10771)

  **Форма вызова [`eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L10771):**

  ```lm2
  image\gpu\sdl\eglCreateStreamProducerSurfaceKHR(input_dpy input_config input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1286) · [Адаптер LMX: image.lm2:10760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54b527e282a85df0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11401)

  **Форма вызова [`eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11401):**

  ```lm2
  image\gpu\sdl\eglCreateStreamSyncNV(input_dpy input_stream input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2248) · [Адаптер LMX: image.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11390) · [egl.xml:1309](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a24634ec9f080f46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L12063)

  **Форма вызова [`eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L12063):**

  ```lm2
  image\gpu\sdl\eglCreateSync(input_dpy input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-851) · [Адаптер LMX: image.lm2:12054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12054) · [egl.xml:1316](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1316)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5175e6615f3c64d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L12077)

  **Форма вызова [`eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L12077):**

  ```lm2
  image\gpu\sdl\eglCreateSync64KHR(input_dpy input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-916) · [Адаптер LMX: image.lm2:12068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12068) · [egl.xml:1328](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1328)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f8f2ce21d31bf72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12104)

  **Форма вызова [`eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12104):**

  ```lm2
  image\gpu\sdl\eglCreateSyncKHR(input_dpy input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1008) · [Адаптер LMX: image.lm2:12095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12095) · [egl.xml:1322](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1322)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad9b89ee930bd333).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L11000)

  **Форма вызова [`eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L11000):**

  ```lm2
  image\gpu\sdl\eglCreateWaylandBufferFromImageWL(input_dpy input_image)
  ```

  Источник: [SDL_egl.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2345) · [Адаптер LMX: image.lm2:10993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10993)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c62e5603addd6902).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10755)

  **Форма вызова [`eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10755):**

  ```lm2
  image\gpu\sdl\eglCreateWindowSurface(input_dpy input_config input_win input_attrib_list)
  ```

  Источник: [SDL_egl.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-662) · [Адаптер LMX: image.lm2:10744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10744) · [egl.xml:1335](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e79ffc8635e69698).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L10913)

  **Форма вызова [`eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L10913):**

  ```lm2
  image\gpu\sdl\eglDestroyContext(input_dpy input_ctx)
  ```

  Источник: [SDL_egl.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-663) · [Адаптер LMX: image.lm2:10906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10906) · [eglDestroyContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglDestroyContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30e318bf6ae61d77).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L10977)

  **Форма вызова [`eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L10977):**

  ```lm2
  image\gpu\sdl\eglDestroyImage(input_dpy input_image)
  ```

  Источник: [SDL_egl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-856) · [Адаптер LMX: image.lm2:10970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10970)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d759ff97f806896).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10989)

  **Форма вызова [`eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10989):**

  ```lm2
  image\gpu\sdl\eglDestroyImageKHR(input_dpy input_image)
  ```

  Источник: [SDL_egl.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1063) · [Адаптер LMX: image.lm2:10982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10982)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0fdb3d25d35cd8d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11180)

  **Форма вызова [`eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11180):**

  ```lm2
  image\gpu\sdl\eglDestroyStreamKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1205) · [Адаптер LMX: image.lm2:11173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_936de90d0a0a858f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L11493)

  **Форма вызова [`eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L11493):**

  ```lm2
  image\gpu\sdl\eglDestroySurface(input_dpy input_surface)
  ```

  Источник: [SDL_egl.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-664) · [Адаптер LMX: image.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11486) · [eglDestroySurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglDestroySurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ef122713e1d8dd7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L11862)

  **Форма вызова [`eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L11862):**

  ```lm2
  image\gpu\sdl\eglDestroySync(input_dpy input_sync)
  ```

  Источник: [SDL_egl.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-852) · [Адаптер LMX: image.lm2:11855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11855)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d3e04820bde60d5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11874)

  **Форма вызова [`eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11874):**

  ```lm2
  image\gpu\sdl\eglDestroySyncKHR(input_dpy input_sync)
  ```

  Источник: [SDL_egl.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1009) · [Адаптер LMX: image.lm2:11867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11867)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1001a3a41255367).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L3259)

  **Форма вызова [`eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L3259):**

  ```lm2
  image\gpu\sdl\eglDestroySyncNV(input_sync)
  ```

  Источник: [SDL_egl.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2278) · [Адаптер LMX: image.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b56682725dfa050).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L12238)

  **Форма вызова [`eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L12238):**

  ```lm2
  image\gpu\sdl\eglInitialize(input_dpy input_major input_minor)
  ```

  Источник: [SDL_egl.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-672) · [Адаптер LMX: image.lm2:12230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12230) · [eglInitialize.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglInitialize.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7181ea6ed18121a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L11555)

  **Форма вызова [`eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L11555):**

  ```lm2
  image\gpu\sdl\eglReleaseTexImage(input_dpy input_surface input_buffer)
  ```

  Источник: [SDL_egl.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-706) · [Адаптер LMX: image.lm2:11539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11539) · [eglReleaseTexImage.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglReleaseTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8f35d4abaf1e1b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L46374)

  **Форма вызова [`eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L46374):**

  ```lm2
  image\gpu\sdl\eglReleaseThread()
  ```

  Источник: [SDL_egl.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-754) · [Адаптер LMX: image.lm2:46369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f120cba710f7b22).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11481)

  **Форма вызова [`eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11481):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerReleaseAttribKHR(input_dpy input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1226) · [Адаптер LMX: image.lm2:11458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11458)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c019dadbd54661eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L11204)

  **Форма вызова [`eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L11204):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerReleaseKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1241) · [Адаптер LMX: image.lm2:11173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5cffa9378635bbc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L11237)

  **Форма вызова [`eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L11237):**

  ```lm2
  image\gpu\sdl\eglStreamReleaseImageNV(input_dpy input_stream input_image input_sync)
  ```

  Источник: [SDL_egl.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2092) · [Адаптер LMX: image.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53230f7e38c893b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`image\gpu\AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L44000)

  Приобретите texture для использования в презентации.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L44000):**

  ```lm2
  image\gpu\sdl\AcquireGPUSwapchainTexture(input_command_buffer input_window input_swapchain_texture input_swapchain_texture_width input_swapchain_texture_height)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда texture цепочки обмена получена в командном buffer, она будет автоматически отправлена для представления при отправке командного buffer. На texture цепочки обмена должен ссылаться только тот command buffer, который использовался для ее получения.

  Эта function заполнит handle texture цепочки обмена значением NULL, если в работе находится слишком много frame. Это не ошибка. Этот pointer NULL не следует передавать обратно в SDL. Вместо этого это следует рассматривать как указание на
  подождите, пока цепочка обмена не станет доступной.

  Если вы используете эту function, можно создать ситуацию, когда будет выделено много командных buffer, пока context рендеринга ожидает, пока GPU его догонит, что приведет к увеличению использования memory. Вам следует использовать SDL_WaitAndAcquireGPUSwapchainTexture(), если вы не знаете, что делаете со временем.

  texture цепочки обмена управляется реализацией и не может быть освобождена пользователем. Вы не должны вызывать эту function из любого другого thread.
  чем тот, который создал окно.

  потокобезопасность: эту function следует вызывать только из thread, создавшего окно.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice
  са: SDL_SubmitGPUCommandBuffer
  са: SDL_SubmitGPUCommandBufferAndAcquireFence
  са: SDL_CancelGPUCommandBuffer
  са: SDL_GetWindowSizeInPixels
  са: SDL_WaitForGPUSwapchain
  са: SDL_WaitAndAcquireGPUSwapchainTexture
  са: SDL_SetGPUAllowedFramesInFlight

  </details>

  **Реализация C:** [SDL_gpu.c:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3331)

  Источник: [SDL_gpu.h:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4242) · [Адаптер LMX: image.lm2:43986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43986) · [SDL_gpu.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4290) · [Адаптер LMX: image.lm2:43986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43986)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_167c46efdcead039).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_AcquireGPUSwapchainTexture](https://wiki.libsdl.org/SDL3/SDL_AcquireGPUSwapchainTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44505)

  Запрашивает окно, создавая для него structure цепочки обмена.

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44505):**

  ```lm2
  image\gpu\sdl\ClaimWindowForGPUDevice(input_device input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это необходимо вызвать до вызова SDL_AcquireGPUSwapchainTexture с использованием окна. Эту function следует вызывать только из thread, создавшего окно.

  Цепочка обмена будет создана с помощью SDL_GPU_SWAPCHAINCOMPOSITION_SDR и SDL_GPU_PRESENTMODE_VSYNC. Если вы хотите иметь другие parameter цепочки обмена, вы должны вызвать SDL_SetGPUSwapchainParameters после запроса окна.

  потокобезопасность: эту function следует вызывать только из thread, создавшего окно.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_WaitAndAcquireGPUSwapchainTexture
  са: SDL_ReleaseWindowFromGPUDevice
  са: SDL_WindowSupportsGPUPresentMode
  са: SDL_WindowSupportsGPUSwapchainComposition

  </details>

  **Реализация C:** [SDL_gpu.c:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3235)

  Источник: [SDL_gpu.h:4124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4124) · [Адаптер LMX: image.lm2:44496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44496) · [SDL_gpu.h:4151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4151) · [Адаптер LMX: image.lm2:44496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44496)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1aaca0286ed11e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_ClaimWindowForGPUDevice](https://wiki.libsdl.org/SDL3/SDL_ClaimWindowForGPUDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L44492)

  Получает texture format цепочки обмена для данного окна.

  **Результат:** texture format цепочки обмена.

  **Форма вызова [`SDL_GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L44492):**

  ```lm2
  image\gpu\sdl\GetGPUSwapchainTextureFormat(input_device input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что этот format может измениться, если изменяются parameter цепочки обмена.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3315)

  Источник: [SDL_gpu.h:4227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4227) · [Адаптер LMX: image.lm2:44483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44483) · [SDL_gpu.h:4238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4238) · [Адаптер LMX: image.lm2:44483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44483)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9de218b180dcd6f5).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetGPUSwapchainTextureFormat](https://wiki.libsdl.org/SDL3/SDL_GetGPUSwapchainTextureFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L47137)

  Получите окно, связанное с средством рендеринга.

  **Результат:** окно об успехе или NULL при неудаче; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L47137):**

  ```lm2
  image\gpu\sdl\GetRenderWindow(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1344)

  Источник: [SDL_render.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-436) · [Адаптер LMX: image.lm2:47130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47130) · [SDL_render.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:47130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52c331739395bf1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderWindow](https://wiki.libsdl.org/SDL3/SDL_GetRenderWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L45155)

  Получите точку в координатах рендеринга, если задана точка в координатах окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L45155):**

  ```lm2
  image\gpu\sdl\RenderCoordinatesFromWindow(input_renderer input_window_x input_window_y input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом учитывается несколько состояний:

  - Размеры окна.
  - Настройки логического представления (SDL_SetRenderLogicalPresentation)
  - Весы (SDL_SetRenderScale)
  - Окно просмотра (SDL_SetRenderViewport)

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderLogicalPresentation
  са: SDL_SetRenderScale

  </details>

  **Реализация C:** [SDL_render.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3043)

  Источник: [SDL_render.h:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1628) · [Адаптер LMX: image.lm2:45142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45142) · [SDL_render.h:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1653) · [Адаптер LMX: image.lm2:45142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45142)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f64398f70dac1b18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderCoordinatesFromWindow](https://wiki.libsdl.org/SDL3/SDL_RenderCoordinatesFromWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L45172)

  Получите точку в координатах окна, если задана точка в координатах рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L45172):**

  ```lm2
  image\gpu\sdl\RenderCoordinatesToWindow(input_renderer input_x input_y input_window_x input_window_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом учитывается несколько состояний:

  - Размеры окна.
  - Настройки логического представления (SDL_SetRenderLogicalPresentation)
  - Весы (SDL_SetRenderScale)
  - Окно просмотра (SDL_SetRenderViewport)

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderLogicalPresentation
  са: SDL_SetRenderScale
  са: SDL_SetRenderViewport

  </details>

  **Реализация C:** [SDL_render.c:3074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3074)

  Источник: [SDL_render.h:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1655) · [Адаптер LMX: image.lm2:45159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45159) · [SDL_render.h:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1683) · [Адаптер LMX: image.lm2:45159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1772e3b4e4657f6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderCoordinatesToWindow](https://wiki.libsdl.org/SDL3/SDL_RenderCoordinatesToWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L44587)

  Изменяет parameter цепочки обмена для данного заявленного окна.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L44587):**

  ```lm2
  image\gpu\sdl\SetGPUSwapchainParameters(input_device input_window input_swapchain_composition input_present_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function завершится ошибкой, если запрошенный режим присутствия или состав цепочки обмена не поддерживаются устройством. Перед вызовом этой function проверьте, поддерживаются ли parameter через SDL_WindowSupportsGPUPresentMode /
  SDL_WindowSupportsGPUSwapchainComposition .

  SDL_GPU_PRESENTMODE_VSYNC с SDL_GPU_SWAPCHAINCOMPOSITION_SDR поддерживаются всегда.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_WindowSupportsGPUPresentMode
  са: SDL_WindowSupportsGPUSwapchainComposition

  </details>

  **Реализация C:** [SDL_gpu.c:3270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3270)

  Источник: [SDL_gpu.h:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4169) · [Адаптер LMX: image.lm2:44574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44574) · [SDL_gpu.h:4192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4192) · [Адаптер LMX: image.lm2:44574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16a4262fd84e55ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SetGPUSwapchainParameters](https://wiki.libsdl.org/SDL3/SDL_SetGPUSwapchainParameters) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L43645)

  Поддержка запросов для представления через данное физическое устройство и семейство queue.

  **Результат:** true, если поддерживается, false, если не поддерживается или произошла ошибка.

  **Форма вызова [`SDL_Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L43645):**

  ```lm2
  image\gpu\sdl\Vulkan_GetPresentationSupport(input_instance input_physicalDevice input_queueFamilyIndex)
  ```

  <a id="worked-capi_c63d4c01fba76858"></a>
  **Пример на LMX · `SDL_Vulkan_GetPresentationSupport`**

  Сохраним ответ `Vulkan_GetPresentationSupport` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\Vulkan_GetPresentationSupport(instance physicalDevice queueFamilyIndex)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `instance` должен быть создан с включенными расширениями, возвращаемыми SDL_Vulkan_GetInstanceExtensions().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Vulkan_GetInstanceExtensions

  </details>

  **Реализация C:** [SDL_video.c:6381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6381)

  Источник: [SDL_vulkan.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-258) · [Адаптер LMX: image.lm2:43634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43634) · [SDL_vulkan.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-275) · [Адаптер LMX: image.lm2:43634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43634)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c63d4c01fba76858).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_GetPresentationSupport](https://wiki.libsdl.org/SDL3/SDL_Vulkan_GetPresentationSupport) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L44011)

  Блокирует thread до тех пор, пока не станет доступна texture цепочки обмена, а затем получает ее.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L44011):**

  ```lm2
  image\gpu\sdl\WaitAndAcquireGPUSwapchainTexture(input_command_buffer input_window input_swapchain_texture input_swapchain_texture_width input_swapchain_texture_height)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда texture цепочки обмена получена в командном buffer, она будет автоматически отправлена для представления при отправке командного buffer. На texture цепочки обмена должен ссылаться только тот command buffer, который использовался для ее получения. Вызов SDL_CancelGPUCommandBuffer() после получения texture цепочки обмена является ошибкой.

  Эта function может заполнить handle texture цепочки обмена NULL в определенных случаях, например, если окно свернуто. Это не ошибка. ты
  всегда следует проверять, является ли pointer NULL, прежде чем использовать его.

  texture цепочки обмена управляется реализацией и не может быть освобождена пользователем. Вы не должны вызывать эту function из любого thread, кроме того, который создал окно.

  texture цепочки обмена доступна только для записи и не может использоваться в качестве сэмплера или для другой операции чтения.

  потокобезопасность: эту function следует вызывать только из thread, создавшего окно.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBuffer
  са: SDL_SubmitGPUCommandBufferAndAcquireFence
  са: SDL_AcquireGPUSwapchainTexture

  </details>

  **Реализация C:** [SDL_gpu.c:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3384)

  Источник: [SDL_gpu.h:4318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4318) · [Адаптер LMX: image.lm2:43986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43986) · [SDL_gpu.h:4360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4360) · [Адаптер LMX: image.lm2:43986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43986)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_119c32a498577973).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_WaitAndAcquireGPUSwapchainTexture](https://wiki.libsdl.org/SDL3/SDL_WaitAndAcquireGPUSwapchainTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L44513)

  Блокирует thread до тех пор, пока не станет доступна texture цепочки обмена.

  **Результат:** true в случае успеха, false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L44513):**

  ```lm2
  image\gpu\sdl\WaitForGPUSwapchain(input_device input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать только из thread, создавшего окно.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AcquireGPUSwapchainTexture
  са: SDL_WaitAndAcquireGPUSwapchainTexture
  са: SDL_SetGPUAllowedFramesInFlight

  </details>

  **Реализация C:** [SDL_gpu.c:3369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3369)

  Источник: [SDL_gpu.h:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4297) · [Адаптер LMX: image.lm2:44496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44496) · [SDL_gpu.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4314) · [Адаптер LMX: image.lm2:44496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44496)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9338b756b647821b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_WaitForGPUSwapchain](https://wiki.libsdl.org/SDL3/SDL_WaitForGPUSwapchain) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L44553)

  Определяет, поддерживается ли окном режим представления.

  **Результат:** true, если поддерживается, false, если не поддерживается.

  **Форма вызова [`SDL_WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L44553):**

  ```lm2
  image\gpu\sdl\WindowSupportsGPUPresentMode(input_device input_window input_present_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно должно быть заявлено перед вызовом этой function.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3213)

  Источник: [SDL_gpu.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4105) · [Адаптер LMX: image.lm2:44542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44542) · [SDL_gpu.h:4119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4119) · [Адаптер LMX: image.lm2:44542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f632a4203167f714).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_WindowSupportsGPUPresentMode](https://wiki.libsdl.org/SDL3/SDL_WindowSupportsGPUPresentMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L44569)

  Определяет, поддерживается ли окном композиция цепочки обмена.

  **Результат:** true, если поддерживается, false, если не поддерживается.

  **Форма вызова [`SDL_WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L44569):**

  ```lm2
  image\gpu\sdl\WindowSupportsGPUSwapchainComposition(input_device input_window input_swapchain_composition)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно должно быть заявлено перед вызовом этой function.

  Представление/презентация

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3191)

  Источник: [SDL_gpu.c:3189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3189) · [SDL_gpu.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4086) · [Адаптер LMX: image.lm2:44558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44558)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a57a05983b2c1cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_WindowSupportsGPUSwapchainComposition](https://wiki.libsdl.org/SDL3/SDL_WindowSupportsGPUSwapchainComposition) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L3363)

  **Форма вызова [`eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L3363):**

  ```lm2
  image\gpu\sdl\eglCompositorBindTexWindowEXT(input_external_win_id)
  ```

  Источник: [SDL_egl.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1518) · [Адаптер LMX: image.lm2:3358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3358) · [egl.xml:2018](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2018)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d666df53f68b1961).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12500)

  **Форма вызова [`eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12500):**

  ```lm2
  image\gpu\sdl\eglCompositorSetWindowAttributesEXT(input_external_win_id input_window_attributes input_num_entries)
  ```

  Источник: [SDL_egl.h:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1517) · [Адаптер LMX: image.lm2:12491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12491) · [egl.xml:2012](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2012)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ad8503a390908cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L12487)

  **Форма вызова [`eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L12487):**

  ```lm2
  image\gpu\sdl\eglCompositorSetWindowListEXT(input_external_ref_id input_external_win_ids input_num_entries)
  ```

  Источник: [SDL_egl.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1516) · [Адаптер LMX: image.lm2:12478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12478) · [egl.xml:2006](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2006)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb4de40e338b1a7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L3354)

  **Форма вызова [`eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L3354):**

  ```lm2
  image\gpu\sdl\eglCompositorSwapPolicyEXT(input_external_win_id input_policy)
  ```

  Источник: [SDL_egl.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1520) · [Адаптер LMX: image.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3348) · [egl.xml:2028](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2028)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92ee11db2f261533).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L3383)

  **Форма вызова [`eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L3383):**

  ```lm2
  image\gpu\sdl\eglGetCurrentSurface(input_readdraw)
  ```

  Источник: [SDL_egl.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-668) · [Адаптер LMX: image.lm2:3378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3378) · [eglGetCurrentSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetCurrentSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c893627e12d17f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11826)

  **Форма вызова [`eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11826):**

  ```lm2
  image\gpu\sdl\eglLockSurfaceKHR(input_dpy input_surface input_attrib_list)
  ```

  Источник: [SDL_egl.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1102) · [Адаптер LMX: image.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11817)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdd85a00799aad41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L11718)

  **Форма вызова [`eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L11718):**

  ```lm2
  image\gpu\sdl\eglPresentationTimeANDROID(input_dpy input_surface input_time)
  ```

  Источник: [SDL_egl.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1415) · [Адаптер LMX: image.lm2:11709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11709) · [egl.xml:1583](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1583)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ffb58995c2a714f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L11767)

  **Форма вызова [`eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L11767):**

  ```lm2
  image\gpu\sdl\eglQueryNativeWindowNV(input_dpy input_surf input_window)
  ```

  Источник: [SDL_egl.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2050) · [Адаптер LMX: image.lm2:11758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11758) · [egl.xml:1703](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1703)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3462df56baf1c063).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L11645)

  **Форма вызова [`eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L11645):**

  ```lm2
  image\gpu\sdl\eglQuerySurface(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-676) · [Адаптер LMX: image.lm2:11634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11634) · [eglQuerySurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQuerySurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba4094ab34627753).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L11629)

  **Форма вызова [`eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L11629):**

  ```lm2
  image\gpu\sdl\eglQuerySurface64KHR(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1116) · [Адаптер LMX: image.lm2:11618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11618) · [egl.xml:1794](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1794)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b78cd51c515e0b62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L11704)

  **Форма вызова [`eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L11704):**

  ```lm2
  image\gpu\sdl\eglQuerySurfacePointerANGLE(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1439) · [Адаптер LMX: image.lm2:11693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11693) · [egl.xml:1801](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1801)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70d63d0b9b7ae362).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L11596)

  **Форма вызова [`eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L11596):**

  ```lm2
  image\gpu\sdl\eglSurfaceAttrib(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-707) · [Адаптер LMX: image.lm2:11586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11586) · [eglSurfaceAttrib.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSurfaceAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_160c83c84fac4f5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L11499)

  **Форма вызова [`eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L11499):**

  ```lm2
  image\gpu\sdl\eglSwapBuffers(input_dpy input_surface)
  ```

  Источник: [SDL_egl.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-677) · [Адаптер LMX: image.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11486) · [eglSwapBuffers.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSwapBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8747871c1e17ce7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L11661)

  **Форма вызова [`eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L11661):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersRegion2NOK(input_dpy input_surface input_numRects input_rects)
  ```

  Источник: [SDL_egl.h:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1992) · [Адаптер LMX: image.lm2:11650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11650) · [egl.xml:1946](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1946)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0e84e9cad279f4d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L11669)

  **Форма вызова [`eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L11669):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersRegionNOK(input_dpy input_surface input_numRects input_rects)
  ```

  Источник: [SDL_egl.h:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1984) · [Адаптер LMX: image.lm2:11650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11650) · [egl.xml:1939](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1939)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24692a229e4d3560).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L11842)

  **Форма вызова [`eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L11842):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersWithDamageEXT(input_dpy input_surface input_rects input_n_rects)
  ```

  Источник: [SDL_egl.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1854) · [Адаптер LMX: image.lm2:11831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11831) · [egl.xml:1925](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1925)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36eec64f2f201c19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L11850)

  **Форма вызова [`eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L11850):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersWithDamageKHR(input_dpy input_surface input_rects input_n_rects)
  ```

  Источник: [SDL_egl.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1299) · [Адаптер LMX: image.lm2:11831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11831) · [egl.xml:1932](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1932)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f03df279bd2324a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L12117)

  **Форма вызова [`eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L12117):**

  ```lm2
  image\gpu\sdl\eglSwapInterval(input_dpy input_interval)
  ```

  Источник: [SDL_egl.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-708) · [Адаптер LMX: image.lm2:12109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12109) · [eglSwapInterval.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSwapInterval.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc74160211de13c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11505)

  **Форма вызова [`eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11505):**

  ```lm2
  image\gpu\sdl\eglUnlockSurfaceKHR(input_dpy input_surface)
  ```

  Источник: [SDL_egl.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1103) · [Адаптер LMX: image.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b78e2afabd8ad065).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L4567)

  **Форма вызова [`glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L4567):**

  ```lm2
  image\gpu\sdl\glWindowPos2d(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-742) · [Адаптер LMX: image.lm2:4561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4561) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af9d1d86483c02dd).

  **По теме:** [DevDocs: glWindowPos2d](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L4573)

  **Форма вызова [`glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L4573):**

  ```lm2
  image\gpu\sdl\glWindowPos2dARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5218) · [Адаптер LMX: image.lm2:4561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4561) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b6bd85ad9357dbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L4579)

  **Форма вызова [`glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L4579):**

  ```lm2
  image\gpu\sdl\glWindowPos2dMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9746) · [Адаптер LMX: image.lm2:4561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4561) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db0bca9f7238e68b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L47486)

  **Форма вызова [`glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L47486):**

  ```lm2
  image\gpu\sdl\glWindowPos2dv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-743) · [Адаптер LMX: image.lm2:47460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47460) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ace40d6f646bb5bc).

  **По теме:** [DevDocs: glWindowPos2dv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L47492)

  **Форма вызова [`glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L47492):**

  ```lm2
  image\gpu\sdl\glWindowPos2dvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5219) · [Адаптер LMX: image.lm2:47460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47460) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0b0378399ed71b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47498)

  **Форма вызова [`glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47498):**

  ```lm2
  image\gpu\sdl\glWindowPos2dvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9747) · [Адаптер LMX: image.lm2:47460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47460) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5460cb40d831be5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L6645)

  **Форма вызова [`glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L6645):**

  ```lm2
  image\gpu\sdl\glWindowPos2f(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-744) · [Адаптер LMX: image.lm2:6639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6639) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02952d612169e92e).

  **По теме:** [DevDocs: glWindowPos2f](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L6651)

  **Форма вызова [`glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L6651):**

  ```lm2
  image\gpu\sdl\glWindowPos2fARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5220) · [Адаптер LMX: image.lm2:6639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6639) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_846f27cfb95cc6fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L6657)

  **Форма вызова [`glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L6657):**

  ```lm2
  image\gpu\sdl\glWindowPos2fMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9748) · [Адаптер LMX: image.lm2:6639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6639) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1b2f2faf058d058).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L47939)

  **Форма вызова [`glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L47939):**

  ```lm2
  image\gpu\sdl\glWindowPos2fv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-745) · [Адаптер LMX: image.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47913) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_450e592010a2e50b).

  **По теме:** [DevDocs: glWindowPos2fv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L47945)

  **Форма вызова [`glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L47945):**

  ```lm2
  image\gpu\sdl\glWindowPos2fvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5221) · [Адаптер LMX: image.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47913) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_039af14ffa71c585).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47951)

  **Форма вызова [`glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47951):**

  ```lm2
  image\gpu\sdl\glWindowPos2fvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9749) · [Адаптер LMX: image.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47913) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53165858bc9d64f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L7358)

  **Форма вызова [`glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L7358):**

  ```lm2
  image\gpu\sdl\glWindowPos2i(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-746) · [Адаптер LMX: image.lm2:7352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7352) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_902ee04c0b1dda2b).

  **По теме:** [DevDocs: glWindowPos2i](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L7364)

  **Форма вызова [`glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L7364):**

  ```lm2
  image\gpu\sdl\glWindowPos2iARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5222) · [Адаптер LMX: image.lm2:7352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7352) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3e5b0c5852feeee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L7370)

  **Форма вызова [`glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L7370):**

  ```lm2
  image\gpu\sdl\glWindowPos2iMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9750) · [Адаптер LMX: image.lm2:7352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7352) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_345a92efb0811fd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L48194)

  **Форма вызова [`glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L48194):**

  ```lm2
  image\gpu\sdl\glWindowPos2iv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-747) · [Адаптер LMX: image.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48168) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_558d646701edb072).

  **По теме:** [DevDocs: glWindowPos2iv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L48200)

  **Форма вызова [`glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L48200):**

  ```lm2
  image\gpu\sdl\glWindowPos2ivARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5223) · [Адаптер LMX: image.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48168) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa4a6b779ba58077).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L48206)

  **Форма вызова [`glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L48206):**

  ```lm2
  image\gpu\sdl\glWindowPos2ivMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9751) · [Адаптер LMX: image.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48168) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4e0e46fe7f09e7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L7694)

  **Форма вызова [`glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L7694):**

  ```lm2
  image\gpu\sdl\glWindowPos2s(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-748) · [Адаптер LMX: image.lm2:7688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7688) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ba0e9f83c3ac70b).

  **По теме:** [DevDocs: glWindowPos2s](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L7700)

  **Форма вызова [`glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L7700):**

  ```lm2
  image\gpu\sdl\glWindowPos2sARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5224) · [Адаптер LMX: image.lm2:7688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7688) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf6b11f49c18389e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L7706)

  **Форма вызова [`glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L7706):**

  ```lm2
  image\gpu\sdl\glWindowPos2sMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9752) · [Адаптер LMX: image.lm2:7688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7688) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c77f9bebff0c405d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L48362)

  **Форма вызова [`glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L48362):**

  ```lm2
  image\gpu\sdl\glWindowPos2sv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-749) · [Адаптер LMX: image.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48336) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f120445fe018e017).

  **По теме:** [DevDocs: glWindowPos2sv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L48368)

  **Форма вызова [`glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L48368):**

  ```lm2
  image\gpu\sdl\glWindowPos2svARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5225) · [Адаптер LMX: image.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48336) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c366c909f7046907).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L48374)

  **Форма вызова [`glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L48374):**

  ```lm2
  image\gpu\sdl\glWindowPos2svMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9753) · [Адаптер LMX: image.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48336) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70a1ead431ea2bf4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L4608)

  **Форма вызова [`glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L4608):**

  ```lm2
  image\gpu\sdl\glWindowPos3d(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-750) · [Адаптер LMX: image.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4601) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96e8c778a512b3f5).

  **По теме:** [DevDocs: glWindowPos3d](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L4615)

  **Форма вызова [`glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L4615):**

  ```lm2
  image\gpu\sdl\glWindowPos3dARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5226) · [Адаптер LMX: image.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4601) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97d5e34e34a344f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L4622)

  **Форма вызова [`glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L4622):**

  ```lm2
  image\gpu\sdl\glWindowPos3dMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9754) · [Адаптер LMX: image.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4601) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1195c5702351856).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L47504)

  **Форма вызова [`glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L47504):**

  ```lm2
  image\gpu\sdl\glWindowPos3dv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-751) · [Адаптер LMX: image.lm2:47460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47460) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90160f55433b0666).

  **По теме:** [DevDocs: glWindowPos3dv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L47510)

  **Форма вызова [`glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L47510):**

  ```lm2
  image\gpu\sdl\glWindowPos3dvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5227) · [Адаптер LMX: image.lm2:47460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47460) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c3c9c32eab0dd7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47516)

  **Форма вызова [`glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47516):**

  ```lm2
  image\gpu\sdl\glWindowPos3dvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9755) · [Адаптер LMX: image.lm2:47460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47460) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70fe03361e5462cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L6686)

  **Форма вызова [`glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L6686):**

  ```lm2
  image\gpu\sdl\glWindowPos3f(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-752) · [Адаптер LMX: image.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6679) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37a324de5c924af8).

  **По теме:** [DevDocs: glWindowPos3f](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L6693)

  **Форма вызова [`glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L6693):**

  ```lm2
  image\gpu\sdl\glWindowPos3fARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5228) · [Адаптер LMX: image.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6679) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8b9120b36b66873).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L6700)

  **Форма вызова [`glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L6700):**

  ```lm2
  image\gpu\sdl\glWindowPos3fMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9756) · [Адаптер LMX: image.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6679) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23d5c56b1aad73df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L47957)

  **Форма вызова [`glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L47957):**

  ```lm2
  image\gpu\sdl\glWindowPos3fv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-753) · [Адаптер LMX: image.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47913) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44dab9b7eecac233).

  **По теме:** [DevDocs: glWindowPos3fv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L47963)

  **Форма вызова [`glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L47963):**

  ```lm2
  image\gpu\sdl\glWindowPos3fvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5229) · [Адаптер LMX: image.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47913) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf8b3cabfa664709).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47969)

  **Форма вызова [`glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47969):**

  ```lm2
  image\gpu\sdl\glWindowPos3fvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9757) · [Адаптер LMX: image.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47913) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f292029fbfdcbd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L7399)

  **Форма вызова [`glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L7399):**

  ```lm2
  image\gpu\sdl\glWindowPos3i(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-754) · [Адаптер LMX: image.lm2:7392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7392) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e30bdab71f4ab56).

  **По теме:** [DevDocs: glWindowPos3i](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L7406)

  **Форма вызова [`glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L7406):**

  ```lm2
  image\gpu\sdl\glWindowPos3iARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5230) · [Адаптер LMX: image.lm2:7392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7392) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c18f88d098da870).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L7413)

  **Форма вызова [`glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L7413):**

  ```lm2
  image\gpu\sdl\glWindowPos3iMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9758) · [Адаптер LMX: image.lm2:7392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7392) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b5a4e69552e366f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L48212)

  **Форма вызова [`glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L48212):**

  ```lm2
  image\gpu\sdl\glWindowPos3iv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-755) · [Адаптер LMX: image.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48168) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8654ba83bae63f08).

  **По теме:** [DevDocs: glWindowPos3iv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L48218)

  **Форма вызова [`glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L48218):**

  ```lm2
  image\gpu\sdl\glWindowPos3ivARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5231) · [Адаптер LMX: image.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48168) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efd0bdf137f84726).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L48224)

  **Форма вызова [`glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L48224):**

  ```lm2
  image\gpu\sdl\glWindowPos3ivMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9759) · [Адаптер LMX: image.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48168) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a01c5b81a7f8929a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L7735)

  **Форма вызова [`glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L7735):**

  ```lm2
  image\gpu\sdl\glWindowPos3s(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-756) · [Адаптер LMX: image.lm2:7728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7728) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c72e4ca3a47bd11).

  **По теме:** [DevDocs: glWindowPos3s](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L7742)

  **Форма вызова [`glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L7742):**

  ```lm2
  image\gpu\sdl\glWindowPos3sARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5232) · [Адаптер LMX: image.lm2:7728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7728) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bf3ad50b0bb4920).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L7749)

  **Форма вызова [`glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L7749):**

  ```lm2
  image\gpu\sdl\glWindowPos3sMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9760) · [Адаптер LMX: image.lm2:7728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7728) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe64270083d72eac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L48380)

  **Форма вызова [`glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L48380):**

  ```lm2
  image\gpu\sdl\glWindowPos3sv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-757) · [Адаптер LMX: image.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48336) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d153fb7dbacfa8bd).

  **По теме:** [DevDocs: glWindowPos3sv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L48386)

  **Форма вызова [`glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L48386):**

  ```lm2
  image\gpu\sdl\glWindowPos3svARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5233) · [Адаптер LMX: image.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48336) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64eea527d6605257).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L48392)

  **Форма вызова [`glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L48392):**

  ```lm2
  image\gpu\sdl\glWindowPos3svMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9761) · [Адаптер LMX: image.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48336) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d74f39cca44b5ff6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L4669)

  **Форма вызова [`glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L4669):**

  ```lm2
  image\gpu\sdl\glWindowPos4dMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9762) · [Адаптер LMX: image.lm2:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4661) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9c0b7a10c4c8f89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47521)

  **Форма вызова [`glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47521):**

  ```lm2
  image\gpu\sdl\glWindowPos4dvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9763) · [Адаптер LMX: image.lm2:47460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47460) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eeaef94130e75ac6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L6747)

  **Форма вызова [`glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L6747):**

  ```lm2
  image\gpu\sdl\glWindowPos4fMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9764) · [Адаптер LMX: image.lm2:6739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6739) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38273e95e9c9e1c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47974)

  **Форма вызова [`glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47974):**

  ```lm2
  image\gpu\sdl\glWindowPos4fvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9765) · [Адаптер LMX: image.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47913) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17b0ca8b39600851).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L7446)

  **Форма вызова [`glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L7446):**

  ```lm2
  image\gpu\sdl\glWindowPos4iMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9766) · [Адаптер LMX: image.lm2:7438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7438) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e3f3e435c0e1d3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L48229)

  **Форма вызова [`glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L48229):**

  ```lm2
  image\gpu\sdl\glWindowPos4ivMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9767) · [Адаптер LMX: image.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48168) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d482c19d1246cde4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L7782)

  **Форма вызова [`glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L7782):**

  ```lm2
  image\gpu\sdl\glWindowPos4sMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9768) · [Адаптер LMX: image.lm2:7774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7774) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ee7731d9b195fc8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L48397)

  **Форма вызова [`glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L48397):**

  ```lm2
  image\gpu\sdl\glWindowPos4svMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9769) · [Адаптер LMX: image.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48336) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fce9def3eb6e48e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L22419)

  **Форма вызова [`glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L22419):**

  ```lm2
  image\gpu\sdl\glWindowRectanglesEXT(input_mode input_count input_box)
  ```

  Источник: [SDL_opengl_glext.h:9375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9375) · [Адаптер LMX: image.lm2:22410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22410) · [gl.xml:29681](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_374453245da453b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L56879)

  получить информацию о цепочке обмена для следующего прохода рендеринга цепочки обмена, вызывать ровно один раз за frame

  **Форма вызова [`sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L56879):**

  ```lm2
  image\gpu\sokol\sapp_acquire_swapchain()
  ```

  **Реализация в заголовке:** [sokol_app.h:15066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15066) · [Адаптер LMX: image.lm2:56873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56873)

  Источник: [sokol_app.h:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2200) · [Адаптер LMX: image.lm2:56873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56873) · [sokol_app.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2201) · [Адаптер LMX: image.lm2:56873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56873)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ea5fcb05c0ab645d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2201 (sokol: sapp_acquire_swapchain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2201) · [Адаптер LMX: image.lm2:56873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56873)

- [`image\gpu\sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L56534)

  Android: получить собственный window handle

  **Форма вызова [`sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L56534):**

  ```lm2
  image\gpu\sokol\sapp_android_get_native_window()
  ```

  **Реализация в заголовке:** [sokol_app.h:15231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15231) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_app.h:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2318) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_app.h:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2319) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1caa34253c77e7de).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2319 (sokol: sapp_android_get_native_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2319) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

- [`image\gpu\sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L56540)

  D3D11: получить pointer на object IDXGISwapChain.

  **Форма вызова [`sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L56540):**

  ```lm2
  image\gpu\sokol\sapp_d3d11_get_swap_chain()
  ```

  **Реализация в заголовке:** [sokol_app.h:15161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15161) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_app.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2298) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_app.h:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2299) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_56db0f47188acfa0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2299 (sokol: sapp_d3d11_get_swap_chain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2299) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

- [`image\gpu\sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L56558)

  iOS: получить мостовой pointer на iOS UIWindow.

  **Форма вызова [`sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L56558):**

  ```lm2
  image\gpu\sokol\sapp_ios_get_window()
  ```

  **Реализация в заголовке:** [sokol_app.h:15151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15151) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_app.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2295) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_app.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2296) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c6812a963cca1085).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2296 (sokol: sapp_ios_get_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2296) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

- [`image\gpu\sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L56773)

  запросить полноэкранный режим

  **Форма вызова [`sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L56773):**

  ```lm2
  image\gpu\sokol\sapp_is_fullscreen()
  ```

  **Реализация в заголовке:** [sokol_app.h:14753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14753) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_app.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2227) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_app.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2228) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a8952dcd462fe061).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2228 (sokol: sapp_is_fullscreen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2228) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

- [`image\gpu\sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L56564)

  macOS: получить мостовой pointer на macOS NSWindow.

  **Форма вызова [`sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L56564):**

  ```lm2
  image\gpu\sokol\sapp_macos_get_window()
  ```

  **Реализация в заголовке:** [sokol_app.h:15141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15141) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_app.h:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2293) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_app.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2294) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cb8db6d5b7fc4ce9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2294 (sokol: sapp_macos_get_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2294) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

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

- [`image\gpu\AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L45025)

  Добавьте набор semaphore синхронизации для текущего frame.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L45025):**

  ```lm2
  image\gpu\sdl\AddVulkanRenderSemaphores(input_renderer input_wait_stage_mask input_wait_semaphore input_signal_semaphore)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Средство визуализации Vulkan будет ждать `wait_semaphore` перед отправкой команд рендеринга и сигнализировать `signal_semaphore` после завершения команд рендеринга для этого frame.

  Это должен быть вызов каждого frame, semaphore которого вы хотите синхронизировать.
  Модуль рендеринга Vulkan может иметь несколько frame в работе на GPU, поэтому у вас должно быть несколько semaphore, которые используются для синхронизации. Запрос SDL_PROP_RENDERER_VULKAN_SWAPCHAIN_IMAGE_COUNT_NUMBER даст вам максимальное количество semaphore, которое вам понадобится.

  безопасность thread: **не**безопасно вызывать эту function из двух thread одновременно.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:5757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5757)

  Источник: [SDL_render.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2731) · [Адаптер LMX: image.lm2:45012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45012) · [SDL_render.h:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2759) · [Адаптер LMX: image.lm2:45012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45012)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff85759048bc7c25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddVulkanRenderSemaphores](https://wiki.libsdl.org/SDL3/SDL_AddVulkanRenderSemaphores) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L47096)

  Получите кодировщик команды Metal для текущего frame.

  **Результат:** `id<MTLRenderCommandEncoder>` в случае успеха или NULL, если средство рендеринга не является средством рендеринга металла или произошла ошибка.

  **Форма вызова [`SDL_GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L47096):**

  ```lm2
  image\gpu\sdl\GetRenderMetalCommandEncoder(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает `void *`, поэтому SDL не обязательно должен включать заголовки Metal, но его можно безопасно привести к `id<MTLRenderCommandEncoder>`.

  Это вернет NULL, если Metal откажется предоставить SDL возможность рисования для рендеринга, что может произойти, если окно скрыто/свернуто/за кадром. Это не относится к кодировщикам команд для целей рендеринга, а только к заднему буферу окна. Проверьте return value!

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderMetalLayer

  </details>

  **Реализация C:** [SDL_render.c:5746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5746)

  Источник: [SDL_render.h:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2707) · [Адаптер LMX: image.lm2:47088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47088) · [SDL_render.h:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2728) · [Адаптер LMX: image.lm2:47088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e31d5e05cd17a2fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderMetalCommandEncoder](https://wiki.libsdl.org/SDL3/SDL_GetRenderMetalCommandEncoder) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L47103)

  Получите CAMetalLayer, связанный с данным средством визуализации металла.

  **Результат:** `CAMetalLayer *` в случае успеха или NULL, если средство рендеринга не является средством рендеринга металла.

  **Форма вызова [`SDL_GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L47103):**

  ```lm2
  image\gpu\sdl\GetRenderMetalLayer(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает `void *`, поэтому SDL не обязательно должен включать заголовки Metal, но его можно безопасно привести к `CAMetalLayer *`.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderMetalCommandEncoder

  </details>

  **Реализация C:** [SDL_render.c:5735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5735)

  Источник: [SDL_render.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2689) · [Адаптер LMX: image.lm2:47088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47088) · [SDL_render.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2705) · [Адаптер LMX: image.lm2:47088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69a13b30f640408d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderMetalLayer](https://wiki.libsdl.org/SDL3/SDL_GetRenderMetalLayer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L10232)

  Получите pointer на резервный CAMetalLayer для данного представления.

  **Результат:** pointer.

  **Форма вызова [`SDL_Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L10232):**

  ```lm2
  image\gpu\sdl\Metal_GetLayer(input_view)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6443)

  Источник: [SDL_metal.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-93) · [Адаптер LMX: image.lm2:10225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10225) · [SDL_metal.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-103) · [Адаптер LMX: image.lm2:10225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10225)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ff9d1a675b80aa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Metal_GetLayer](https://wiki.libsdl.org/SDL3/SDL_Metal_GetLayer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L47244)

  Получите расширения instance Vulkan, необходимые для vkCreateInstance.

  **Результат:** array string имен расширений в случае успеха, NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L47244):**

  ```lm2
  image\gpu\sdl\Vulkan_GetInstanceExtensions(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать либо после вызова SDL_Vulkan_LoadLibrary(), либо после создания SDL_Window с flag `SDL_WINDOW_VULKAN`.

  При возврате переменной, на которую указывает `count`, будет присвоено количество возвращаемых элементов, подходящее для использования с
  VkInstanceCreateInfo::enabledExtensionCount, а возвращаемый array можно использовать с VkInstanceCreateInfo::ppEnabledExtensionNames для вызова vkCreateInstance API.

  Vulkan. Не освобождайте возвращаемый array; он принадлежит SDL.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Vulkan_CreateSurface

  </details>

  **Реализация C:** [SDL_video.c:6327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6327)

  Источник: [SDL_vulkan.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:47236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47236) · [SDL_vulkan.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-200) · [Адаптер LMX: image.lm2:47236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47236)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da331fce399f40c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_GetInstanceExtensions](https://wiki.libsdl.org/SDL3/SDL_Vulkan_GetInstanceExtensions) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L46773)

  Получите адрес function `vkGetInstanceProcAddr`.

  **Результат:** pointer function для `vkGetInstanceProcAddr` или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L46773):**

  ```lm2
  image\gpu\sdl\Vulkan_GetVkGetInstanceProcAddr()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать либо после вызова SDL_Vulkan_LoadLibrary(), либо после создания SDL_Window с flag `SDL_WINDOW_VULKAN`.

  Фактический type возвращаемого pointer function — PFN_vkGetInstanceProcAddr, но он недоступен, поскольку сюда не включены заголовки Vulkan. Вы должны привести return value этой function к этому type, например.

  `vkGetInstanceProcAddr =
  (PFN_vkGetInstanceProcAddr)SDL_Vulkan_GetVkGetInstanceProcAddr();`

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6298)

  Источник: [SDL_vulkan.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-135) · [Адаптер LMX: image.lm2:46765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46765) · [SDL_vulkan.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-154) · [Адаптер LMX: image.lm2:46765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46765)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5feaaa2a1cf5798).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_GetVkGetInstanceProcAddr](https://wiki.libsdl.org/SDL3/SDL_Vulkan_GetVkGetInstanceProcAddr) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L10610)

  Динамически загружайте библиотеку loader Vulkan.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L10610):**

  ```lm2
  image\gpu\sdl\Vulkan_LoadLibrary(input_path)
  ```

  <a id="worked-capi_13a030c667f565b5"></a>
  **Пример на LMX · `SDL_Vulkan_LoadLibrary`**

  Сохраним ответ `Vulkan_LoadLibrary` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\Vulkan_LoadLibrary(path)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать после инициализации видеодрайвера, но перед созданием окон Vulkan. Если библиотека loader Vulkan не загружена, библиотека по умолчанию будет загружена при создании первого окна Vulkan.

  SDL сохраняет счетчик того, сколько раз эта function была успешно вызвана, поэтому можно безопасно вызывать эту function несколько раз, если в конечном итоге она будет сопряжена с эквивалентным количеством вызовов SDL_Vulkan_UnloadLibrary. argument `path` игнорируется, если в данный момент не загружена библиотека и библиотека фактически не выгружается до тех пор, пока не будет выполнено эквивалентное количество вызовов SDL_Vulkan_UnloadLibrary.

  Приложения Vulkan довольно часто связываются с libvulkan вместо того, чтобы явно загружать его во время выполнения. Это будет работать с SDL при условии, что приложение ссылается на динамическую библиотеку, и оно, и SDL используют один и тот же путь поиска.

  Если вы укажете, что приложение, отличное от NULL `path`, an, должно получать все используемые им function Vulkan из динамической библиотеки с помощью SDL_Vulkan_GetVkGetInstanceProcAddr, если только вы не можете гарантировать, что `path` указывает на ту же библиотеку loader Vulkan, с которой связано приложение.

  На устройствах Apple, если `path` равен NULL, SDL , будет предпринята попытка найти адрес `vkGetInstanceProcAddr` во всех образах Mach-O текущего процесса. Это связано с тем, что приложения Vulkan довольно часто связываются с libvulkan (и исторически MoltenVK предоставлялся как статическая библиотека). Если он не найден, на macOS, SDL  попытается загрузить `vulkan.framework/vulkan`, `libvulkan.1.dylib`,
  `MoltenVK.framework/MoltenVK`,  и `libMoltenVK.dylib` в указанном порядке. На iOS, SDL  будет предпринята попытка загрузить `libMoltenVK.dylib`. Приложения, использующие динамическую структуру или .dylib, должны убедиться, что они включены в пакет приложений.

  На устройствах сторонних производителей связывание приложений со статическим libvulkan не поддерживается. Либо не ссылайтесь на loader Vulkan, либо не ссылайтесь на версию динамической библиотеки.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Vulkan_GetVkGetInstanceProcAddr
  са: SDL_Vulkan_UnloadLibrary

  </details>

  **Реализация C:** [SDL_video.c:6274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6274)

  Источник: [SDL_vulkan.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-83) · [Адаптер LMX: image.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10603) · [SDL_vulkan.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13a030c667f565b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_LoadLibrary](https://wiki.libsdl.org/SDL3/SDL_Vulkan_LoadLibrary) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L46798)

  Выгрузите библиотеку Vulkan, ранее загруженную SDL_Vulkan_LoadLibrary().

  **Форма вызова [`SDL_Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L46798):**

  ```lm2
  image\gpu\sdl\Vulkan_UnloadLibrary()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL сохраняет счетчик того, сколько раз вызывалась эта function, поэтому можно безопасно вызывать эту function несколько раз, если она связана с эквивалентным количеством вызовов SDL_Vulkan_LoadLibrary. Библиотека фактически не выгружается до тех пор, пока не будет выполнено эквивалентное количество вызовов SDL_Vulkan_UnloadLibrary.

  Если после выгрузки библиотеки останутся какие-либо instance Vulkan, они, скорее всего, приведут к сбою программы. Очистите все существующие ресурсы Vulkan и уничтожьте соответствующие окна, средства визуализации и устройства GPU перед вызовом этой function.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Vulkan_LoadLibrary

  </details>

  **Реализация C:** [SDL_video.c:6311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6311)

  Источник: [SDL_vulkan.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-156) · [Адаптер LMX: image.lm2:46793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46793) · [SDL_vulkan.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:46793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46793)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c06199c5d4f35b81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_UnloadLibrary](https://wiki.libsdl.org/SDL3/SDL_Vulkan_UnloadLibrary) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L3322)

  **Форма вызова [`eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L3322):**

  ```lm2
  image\gpu\sdl\eglBindAPI(input_api)
  ```

  Источник: [SDL_egl.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-751) · [Адаптер LMX: image.lm2:3317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3317) · [eglBindAPI.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglBindAPI.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02ff8a4d25b10983).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L11548)

  **Форма вызова [`eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L11548):**

  ```lm2
  image\gpu\sdl\eglBindTexImage(input_dpy input_surface input_buffer)
  ```

  Источник: [SDL_egl.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-705) · [Адаптер LMX: image.lm2:11539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11539) · [eglBindTexImage.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglBindTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acdd6a7035213800).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12343)

  **Форма вызова [`eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12343):**

  ```lm2
  image\gpu\sdl\eglBindWaylandDisplayWL(input_dpy input_display)
  ```

  Источник: [SDL_egl.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2333) · [Адаптер LMX: image.lm2:12336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12336) · [egl.xml:2033](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2033)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28e82c32f1599d79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L12331)

  **Форма вызова [`eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L12331):**

  ```lm2
  image\gpu\sdl\eglChooseConfig(input_dpy input_attrib_list input_configs input_config_size input_num_config)
  ```

  Источник: [SDL_egl.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-657) · [Адаптер LMX: image.lm2:12314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12314) · [eglChooseConfig.xml:55](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglChooseConfig.xml#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b67e40ca8786a7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12005)

  **Форма вызова [`eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12005):**

  ```lm2
  image\gpu\sdl\eglClientSignalSyncEXT(input_dpy input_sync input_attrib_list)
  ```

  Источник: [SDL_egl.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1496) · [Адаптер LMX: image.lm2:11996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cf1637caff23144).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11975)

  **Форма вызова [`eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11975):**

  ```lm2
  image\gpu\sdl\eglClientWaitSync(input_dpy input_sync input_flags input_timeout)
  ```

  Источник: [SDL_egl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-853) · [Адаптер LMX: image.lm2:11964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11964) · [egl.xml:1167](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_99d9b2d8d7cf793d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11929)

  **Форма вызова [`eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11929):**

  ```lm2
  image\gpu\sdl\eglClientWaitSyncKHR(input_dpy input_sync input_flags input_timeout)
  ```

  Источник: [SDL_egl.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1010) · [Адаптер LMX: image.lm2:11918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11918) · [egl.xml:1174](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73e4648a7988e49d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12391)

  **Форма вызова [`eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12391):**

  ```lm2
  image\gpu\sdl\eglClientWaitSyncNV(input_sync input_flags input_timeout)
  ```

  Источник: [SDL_egl.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2280) · [Адаптер LMX: image.lm2:12382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12382) · [egl.xml:1182](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3640ea2667cd59d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12474)

  **Форма вызова [`eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12474):**

  ```lm2
  image\gpu\sdl\eglCompositorSetContextAttributesEXT(input_external_ref_id input_context_attributes input_num_entries)
  ```

  Источник: [SDL_egl.h:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1515) · [Адаптер LMX: image.lm2:12464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12464) · [egl.xml:2000](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e66565d37613f046).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L46158)

  **Форма вызова [`eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L46158):**

  ```lm2
  image\gpu\sdl\eglCompositorSetContextListEXT(input_external_ref_ids input_num_entries)
  ```

  Источник: [SDL_egl.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1514) · [Адаптер LMX: image.lm2:46151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46151) · [egl.xml:1995](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2cfdd9b639b12574).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L3374)

  **Форма вызова [`eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L3374):**

  ```lm2
  image\gpu\sdl\eglCompositorSetSizeEXT(input_external_win_id input_width input_height)
  ```

  Источник: [SDL_egl.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1519) · [Адаптер LMX: image.lm2:3367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3367) · [egl.xml:2022](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2022)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24b4406c7edf4399).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L11519)

  **Форма вызова [`eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L11519):**

  ```lm2
  image\gpu\sdl\eglCopyBuffers(input_dpy input_surface input_target)
  ```

  Источник: [SDL_egl.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-658) · [Адаптер LMX: image.lm2:11510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11510)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c37e95e2b34b0d90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L10661)

  **Форма вызова [`eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L10661):**

  ```lm2
  image\gpu\sdl\eglDebugMessageControlKHR(input_callback input_attrib_list)
  ```

  Источник: [SDL_egl.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-981) · [Адаптер LMX: image.lm2:10654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10654) · [egl.xml:1342](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98571b849c3c91b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L11885)

  **Форма вызова [`eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L11885):**

  ```lm2
  image\gpu\sdl\eglDupNativeFenceFDANDROID(input_dpy input_sync)
  ```

  Источник: [SDL_egl.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1407) · [Адаптер LMX: image.lm2:11878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11878)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f7cd0661362d713).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11033)

  **Форма вызова [`eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11033):**

  ```lm2
  image\gpu\sdl\eglExportDMABUFImageMESA(input_dpy input_image input_fds input_strides input_offsets)
  ```

  Источник: [SDL_egl.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1956) · [Адаптер LMX: image.lm2:11021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11021) · [egl.xml:1393](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1393)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_352ca68283566aa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L11050)

  **Форма вызова [`eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L11050):**

  ```lm2
  image\gpu\sdl\eglExportDMABUFImageQueryMESA(input_dpy input_image input_fourcc input_num_planes input_modifiers)
  ```

  Источник: [SDL_egl.h:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1955) · [Адаптер LMX: image.lm2:11038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11038) · [egl.xml:1401](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3de6e5d21d1d9b4b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11016)

  **Форма вызова [`eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11016):**

  ```lm2
  image\gpu\sdl\eglExportDRMImageMESA(input_dpy input_image input_name input_handle input_stride)
  ```

  Источник: [SDL_egl.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1946) · [Адаптер LMX: image.lm2:11005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11005) · [egl.xml:1409](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc99abc5b933bb6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L3264)

  **Форма вызова [`eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L3264):**

  ```lm2
  image\gpu\sdl\eglFenceNV(input_sync)
  ```

  Источник: [SDL_egl.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2279) · [Адаптер LMX: image.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e8d2965dcf8c0be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L11688)

  **Форма вызова [`eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L11688):**

  ```lm2
  image\gpu\sdl\eglGetCompositorTimingANDROID(input_dpy input_surface input_numTimestamps input_names input_values)
  ```

  Источник: [SDL_egl.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1378) · [Адаптер LMX: image.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11674) · [egl.xml:1595](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_094b715e8147cc7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11568)

  **Форма вызова [`eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11568):**

  ```lm2
  image\gpu\sdl\eglGetCompositorTimingSupportedANDROID(input_dpy input_surface input_name)
  ```

  Источник: [SDL_egl.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1377) · [Адаптер LMX: image.lm2:11559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11559) · [egl.xml:1589](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_463b11863bb588ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L10787)

  **Форма вызова [`eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L10787):**

  ```lm2
  image\gpu\sdl\eglGetConfigAttrib(input_dpy input_config input_attribute input_value)
  ```

  Источник: [SDL_egl.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-665) · [Адаптер LMX: image.lm2:10776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10776) · [eglGetConfigAttrib.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetConfigAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c8d39630269c996).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L12213)

  **Форма вызова [`eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L12213):**

  ```lm2
  image\gpu\sdl\eglGetConfigs(input_dpy input_configs input_config_size input_num_config)
  ```

  Источник: [SDL_egl.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-666) · [Адаптер LMX: image.lm2:12202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12202) · [eglGetConfigs.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetConfigs.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7adc493f897365f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L46392)

  **Форма вызова [`eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L46392):**

  ```lm2
  image\gpu\sdl\eglGetCurrentContext()
  ```

  Источник: [SDL_egl.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-787) · [Адаптер LMX: image.lm2:46387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46387)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab5a3a363a74aa45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L46400)

  **Форма вызова [`eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L46400):**

  ```lm2
  image\gpu\sdl\eglGetCurrentDisplay()
  ```

  Источник: [SDL_egl.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-667) · [Адаптер LMX: image.lm2:46395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46395)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54ee7147a83a1121).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L3105)

  **Форма вызова [`eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L3105):**

  ```lm2
  image\gpu\sdl\eglGetDisplay(input_display_id)
  ```

  Источник: [SDL_egl.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-669) · [Адаптер LMX: image.lm2:3100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3100) · [egl.xml:1445](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1445)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e3275b578cadc97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L3026)

  **Форма вызова [`eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L3026):**

  ```lm2
  image\gpu\sdl\eglGetDisplayDriverConfig(input_dpy)
  ```

  Источник: [SDL_egl.h:1975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1975) · [Адаптер LMX: image.lm2:3021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3021)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42c148a00f9aca83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L3035)

  **Форма вызова [`eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L3035):**

  ```lm2
  image\gpu\sdl\eglGetDisplayDriverName(input_dpy)
  ```

  Источник: [SDL_egl.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1976) · [Адаптер LMX: image.lm2:3030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3030)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91854af948eca44e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetError`](../../docs/core_catalog/bindings/image.lm2#L46416)

  **Форма вызова [`eglGetError`](../../docs/core_catalog/bindings/image.lm2#L46416):**

  ```lm2
  image\gpu\sdl\eglGetError()
  ```

  Источник: [SDL_egl.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-670) · [Адаптер LMX: image.lm2:46411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46411)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e85821253b9e5969).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11581)

  **Форма вызова [`eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11581):**

  ```lm2
  image\gpu\sdl\eglGetFrameTimestampSupportedANDROID(input_dpy input_surface input_timestamp)
  ```

  Источник: [SDL_egl.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1380) · [Адаптер LMX: image.lm2:11572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11572) · [egl.xml:1609](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5197d802c32c6150).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11739)

  **Форма вызова [`eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11739):**

  ```lm2
  image\gpu\sdl\eglGetFrameTimestampsANDROID(input_dpy input_surface input_frameId input_numTimestamps input_timestamps input_values)
  ```

  Источник: [SDL_egl.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1381) · [Адаптер LMX: image.lm2:11723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11723) · [egl.xml:1615](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5aa11ab7f5dd62c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L11798)

  **Форма вызова [`eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L11798):**

  ```lm2
  image\gpu\sdl\eglGetMscRateANGLE(input_dpy input_surface input_numerator input_denominator)
  ```

  Источник: [SDL_egl.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1451) · [Адаптер LMX: image.lm2:11788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11788) · [egl.xml:1460](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a59b65810a58003f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L48630)

  **Форма вызова [`eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L48630):**

  ```lm2
  image\gpu\sdl\eglGetNativeClientBufferANDROID(input_buffer)
  ```

  Источник: [SDL_egl.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1390) · [Адаптер LMX: image.lm2:48625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48625) · [egl.xml:1467](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c5d4deb6204f75b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L11812)

  **Форма вызова [`eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L11812):**

  ```lm2
  image\gpu\sdl\eglGetNextFrameIdANDROID(input_dpy input_surface input_frameId)
  ```

  Источник: [SDL_egl.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1379) · [Адаптер LMX: image.lm2:11803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11803) · [egl.xml:1603](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b4f8eb1a017d47a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L12268)

  **Форма вызова [`eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L12268):**

  ```lm2
  image\gpu\sdl\eglGetOutputLayersEXT(input_dpy input_attrib_list input_layers input_max_layers input_num_layers)
  ```

  Источник: [SDL_egl.h:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1717) · [Адаптер LMX: image.lm2:12255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12255) · [egl.xml:1471](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfa941e5d1410ce4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L12286)

  **Форма вызова [`eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L12286):**

  ```lm2
  image\gpu\sdl\eglGetOutputPortsEXT(input_dpy input_attrib_list input_ports input_max_ports input_num_ports)
  ```

  Источник: [SDL_egl.h:1718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1718) · [Адаптер LMX: image.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12273) · [egl.xml:1479](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64c68904a6b7749e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L12419)

  **Форма вызова [`eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L12419):**

  ```lm2
  image\gpu\sdl\eglGetPlatformDisplay(input_platform input_native_display input_attrib_list)
  ```

  Источник: [SDL_egl.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-857) · [Адаптер LMX: image.lm2:12410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12410) · [eglGetPlatformDisplay.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetPlatformDisplay.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9432aca6bfeb9bbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L12433)

  **Форма вызова [`eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L12433):**

  ```lm2
  image\gpu\sdl\eglGetPlatformDisplayEXT(input_platform input_native_display input_attrib_list)
  ```

  Источник: [SDL_egl.h:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1754) · [Адаптер LMX: image.lm2:12424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12424) · [egl.xml:1493](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1493)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21909c6637748dac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L10619)

  **Форма вызова [`eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L10619):**

  ```lm2
  image\gpu\sdl\eglGetProcAddress(input_procname)
  ```

  Источник: [SDL_egl.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-671) · [Адаптер LMX: image.lm2:10614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10614) · [egl.xml:1499](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1499)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52d0bdfee9a587d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11221)

  **Форма вызова [`eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11221):**

  ```lm2
  image\gpu\sdl\eglGetStreamFileDescriptorKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1254) · [Адаптер LMX: image.lm2:11214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11214)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d67df6de337c54e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L11991)

  **Форма вызова [`eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L11991):**

  ```lm2
  image\gpu\sdl\eglGetSyncAttrib(input_dpy input_sync input_attribute input_value)
  ```

  Источник: [SDL_egl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-854) · [Адаптер LMX: image.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11980) · [egl.xml:1508](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6410fe2e956a774a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11945)

  **Форма вызова [`eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11945):**

  ```lm2
  image\gpu\sdl\eglGetSyncAttribKHR(input_dpy input_sync input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1011) · [Адаптер LMX: image.lm2:11934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11934) · [egl.xml:1515](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1515)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_724b889b7a70ce6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12405)

  **Форма вызова [`eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12405):**

  ```lm2
  image\gpu\sdl\eglGetSyncAttribNV(input_sync input_attribute input_value)
  ```

  Источник: [SDL_egl.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2282) · [Адаптер LMX: image.lm2:12396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12396) · [egl.xml:1522](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc6045eb88ee89cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L46424)

  **Форма вызова [`eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L46424):**

  ```lm2
  image\gpu\sdl\eglGetSystemTimeFrequencyNV()
  ```

  Источник: [SDL_egl.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2294) · [Адаптер LMX: image.lm2:46419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46419)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5844014b1a6080c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L46429)

  **Форма вызова [`eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L46429):**

  ```lm2
  image\gpu\sdl\eglGetSystemTimeNV()
  ```

  Источник: [SDL_egl.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2295) · [Адаптер LMX: image.lm2:46419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46419)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31568d14dd3f5e8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L12049)

  **Форма вызова [`eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L12049):**

  ```lm2
  image\gpu\sdl\eglLabelObjectKHR(input_display input_objectType input_object input_label)
  ```

  Источник: [SDL_egl.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-983) · [Адаптер LMX: image.lm2:12038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12038) · [egl.xml:1540](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b1c41703cb9110d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L11534)

  **Форма вызова [`eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L11534):**

  ```lm2
  image\gpu\sdl\eglMakeCurrent(input_dpy input_draw input_read input_ctx)
  ```

  Источник: [SDL_egl.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-673) · [Адаптер LMX: image.lm2:11524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11524) · [eglMakeCurrent.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglMakeCurrent.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_774ae5dfcc26c862).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11092)

  **Форма вызова [`eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11092):**

  ```lm2
  image\gpu\sdl\eglOutputLayerAttribEXT(input_dpy input_layer input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1719) · [Адаптер LMX: image.lm2:11081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11081) · [egl.xml:1560](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1560)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca433c8c33a43473).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11138)

  **Форма вызова [`eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11138):**

  ```lm2
  image\gpu\sdl\eglOutputPortAttribEXT(input_dpy input_port input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1722) · [Адаптер LMX: image.lm2:11127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11127) · [egl.xml:1567](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4430342bed1c90ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L11613)

  **Форма вызова [`eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L11613):**

  ```lm2
  image\gpu\sdl\eglPostSubBufferNV(input_dpy input_surface input_x input_y input_width input_height)
  ```

  Источник: [SDL_egl.h:2064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2064) · [Адаптер LMX: image.lm2:11601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11601) · [egl.xml:1574](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37d04b1e6e173cc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L46408)

  **Форма вызова [`eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L46408):**

  ```lm2
  image\gpu\sdl\eglQueryAPI()
  ```

  Источник: [SDL_egl.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-752) · [Адаптер LMX: image.lm2:46403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46403)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ed0edb11bff6bbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L10965)

  **Форма вызова [`eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L10965):**

  ```lm2
  image\gpu\sdl\eglQueryContext(input_dpy input_ctx input_attribute input_value)
  ```

  Источник: [SDL_egl.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-674) · [Адаптер LMX: image.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10954) · [eglQueryContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQueryContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98f121e519c96138).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L12445)

  **Форма вызова [`eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L12445):**

  ```lm2
  image\gpu\sdl\eglQueryDebugKHR(input_attribute input_value)
  ```

  Источник: [SDL_egl.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-982) · [Адаптер LMX: image.lm2:12438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12438) · [egl.xml:1634](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1634)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06f5f8f3304237e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10704)

  **Форма вызова [`eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10704):**

  ```lm2
  image\gpu\sdl\eglQueryDeviceAttribEXT(input_device input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1548) · [Адаптер LMX: image.lm2:10695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10695) · [egl.xml:1639](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1639)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f4e8a32203bb723).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L10690)

  **Форма вызова [`eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L10690):**

  ```lm2
  image\gpu\sdl\eglQueryDeviceBinaryEXT(input_device input_name input_max_size input_value input_size)
  ```

  Источник: [SDL_egl.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1583) · [Адаптер LMX: image.lm2:10678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10678) · [egl.xml:2085](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2085)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc87f8bc8e3115f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10673)

  **Форма вызова [`eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10673):**

  ```lm2
  image\gpu\sdl\eglQueryDeviceStringEXT(input_device input_name)
  ```

  Источник: [SDL_egl.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1549) · [Адаптер LMX: image.lm2:10666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10666) · [egl.xml:1645](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1645)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28d6363a7fee9a95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L12459)

  **Форма вызова [`eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L12459):**

  ```lm2
  image\gpu\sdl\eglQueryDevicesEXT(input_max_devices input_devices input_num_devices)
  ```

  Источник: [SDL_egl.h:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1550) · [Адаптер LMX: image.lm2:12450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12450) · [egl.xml:1650](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_584dc2cdc15921d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L12162)

  **Форма вызова [`eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L12162):**

  ```lm2
  image\gpu\sdl\eglQueryDisplayAttribEXT(input_dpy input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1551) · [Адаптер LMX: image.lm2:12153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12153) · [egl.xml:1656](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1656)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a9bcc98d12ec94e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12182)

  **Форма вызова [`eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12182):**

  ```lm2
  image\gpu\sdl\eglQueryDisplayAttribKHR(input_dpy input_name input_value)
  ```

  Источник: [SDL_egl.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-992) · [Адаптер LMX: image.lm2:12173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12173) · [egl.xml:1663](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1663)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5752b2c7fe9ebaa0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12169)

  **Форма вызова [`eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12169):**

  ```lm2
  image\gpu\sdl\eglQueryDisplayAttribNV(input_dpy input_attribute input_value)
  ```

  Источник: [SDL_egl.h:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2183) · [Адаптер LMX: image.lm2:12153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12153) · [egl.xml:1669](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1669)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd4ebbb615eafef9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L12197)

  **Форма вызова [`eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L12197):**

  ```lm2
  image\gpu\sdl\eglQueryDmaBufFormatsEXT(input_dpy input_max_formats input_formats input_num_formats)
  ```

  Источник: [SDL_egl.h:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1677) · [Адаптер LMX: image.lm2:12187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12187) · [egl.xml:1676](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d79880b85aa41c4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L12148)

  **Форма вызова [`eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L12148):**

  ```lm2
  image\gpu\sdl\eglQueryDmaBufModifiersEXT(input_dpy input_format input_max_modifiers input_modifiers input_external_only input_num_modifiers)
  ```

  Источник: [SDL_egl.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1678) · [Адаптер LMX: image.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12134) · [egl.xml:1683](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1683)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8705e521907f6d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L12225)

  **Форма вызова [`eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L12225):**

  ```lm2
  image\gpu\sdl\eglQueryNativeDisplayNV(input_dpy input_display_id)
  ```

  Источник: [SDL_egl.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2049) · [Адаптер LMX: image.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12218) · [egl.xml:1692](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6215f27a607ce014).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L11753)

  **Форма вызова [`eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L11753):**

  ```lm2
  image\gpu\sdl\eglQueryNativePixmapNV(input_dpy input_surf input_pixmap)
  ```

  Источник: [SDL_egl.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2051) · [Адаптер LMX: image.lm2:11744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11744) · [egl.xml:1697](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1697)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71c8724274c6dd3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11108)

  **Форма вызова [`eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11108):**

  ```lm2
  image\gpu\sdl\eglQueryOutputLayerAttribEXT(input_dpy input_layer input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1720) · [Адаптер LMX: image.lm2:11097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11097) · [egl.xml:1709](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1709)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13614f7fff67564b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11076)

  **Форма вызова [`eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11076):**

  ```lm2
  image\gpu\sdl\eglQueryOutputLayerStringEXT(input_dpy input_layer input_name)
  ```

  Источник: [SDL_egl.h:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1721) · [Адаптер LMX: image.lm2:11067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11067) · [egl.xml:1716](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1716)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_225c3c5823455319).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11154)

  **Форма вызова [`eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11154):**

  ```lm2
  image\gpu\sdl\eglQueryOutputPortAttribEXT(input_dpy input_port input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1723) · [Адаптер LMX: image.lm2:11143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11143) · [egl.xml:1722](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1722)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42cd17d55b4c5b7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11122)

  **Форма вызова [`eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11122):**

  ```lm2
  image\gpu\sdl\eglQueryOutputPortStringEXT(input_dpy input_port input_name)
  ```

  Источник: [SDL_egl.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1724) · [Адаптер LMX: image.lm2:11113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11113) · [egl.xml:1729](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05c074c60018df34).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11337)

  **Форма вызова [`eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11337):**

  ```lm2
  image\gpu\sdl\eglQueryStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1224) · [Адаптер LMX: image.lm2:11326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11326) · [egl.xml:1742](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1742)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c6fea6b29387086).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L11269)

  **Форма вызова [`eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L11269):**

  ```lm2
  image\gpu\sdl\eglQueryStreamConsumerEventNV(input_dpy input_stream input_timeout input_event input_aux)
  ```

  Источник: [SDL_egl.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2090) · [Адаптер LMX: image.lm2:11256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11256) · [egl.xml:2063](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2063)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b94d2788741d4a2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11369)

  **Форма вызова [`eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11369):**

  ```lm2
  image\gpu\sdl\eglQueryStreamKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1207) · [Адаптер LMX: image.lm2:11358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11358) · [egl.xml:1735](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1735)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29d89e5146fe58d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11321)

  **Форма вызова [`eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11321):**

  ```lm2
  image\gpu\sdl\eglQueryStreamMetadataNV(input_dpy input_stream input_name input_n input_offset input_size input_data)
  ```

  Источник: [SDL_egl.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2185) · [Адаптер LMX: image.lm2:11306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11306) · [egl.xml:1749](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff61588a7d636219).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L11353)

  **Форма вызова [`eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L11353):**

  ```lm2
  image\gpu\sdl\eglQueryStreamTimeKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1269) · [Адаптер LMX: image.lm2:11342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11342) · [egl.xml:1759](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1759)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f3d4cb47dd5097d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L11385)

  **Форма вызова [`eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L11385):**

  ```lm2
  image\gpu\sdl\eglQueryStreamu64KHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1208) · [Адаптер LMX: image.lm2:11374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11374) · [egl.xml:1766](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1766)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04b0e0acb9ff515e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L12129)

  **Форма вызова [`eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L12129):**

  ```lm2
  image\gpu\sdl\eglQueryString(input_dpy input_name)
  ```

  Источник: [SDL_egl.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-675) · [Адаптер LMX: image.lm2:12121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12121) · [eglQueryString.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQueryString.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee52b00a4ce4a142).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L10871)

  **Форма вызова [`eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L10871):**

  ```lm2
  image\gpu\sdl\eglQuerySupportedCompressionRatesEXT(input_dpy input_config input_attrib_list input_rates input_rate_size input_num_rates)
  ```

  Источник: [SDL_egl.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1846) · [Адаптер LMX: image.lm2:10856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10856) · [egl.xml:1778](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04ed6e04b8567fcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L12365)

  **Форма вызова [`eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L12365):**

  ```lm2
  image\gpu\sdl\eglQueryWaylandBufferWL(input_dpy input_buffer input_attribute input_value)
  ```

  Источник: [SDL_egl.h:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2335) · [Адаптер LMX: image.lm2:12354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12354) · [egl.xml:2043](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2043)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8791fc6d52033524).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L11186)

  **Форма вызова [`eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L11186):**

  ```lm2
  image\gpu\sdl\eglResetStreamNV(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2222) · [Адаптер LMX: image.lm2:11173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3bb42adc307cbad4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11168)

  **Форма вызова [`eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11168):**

  ```lm2
  image\gpu\sdl\eglSetBlobCacheFuncsANDROID(input_dpy input_set input_get)
  ```

  Источник: [SDL_egl.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1327) · [Адаптер LMX: image.lm2:11159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11159) · [egl.xml:1822](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1822)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a52b91bb2a20eb56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L11783)

  **Форма вызова [`eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L11783):**

  ```lm2
  image\gpu\sdl\eglSetDamageRegionKHR(input_dpy input_surface input_rects input_n_rects)
  ```

  Источник: [SDL_egl.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1135) · [Адаптер LMX: image.lm2:11772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11772) · [egl.xml:1828](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1828)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c794fb7758c7ad8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11285)

  **Форма вызова [`eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11285):**

  ```lm2
  image\gpu\sdl\eglSetStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1223) · [Адаптер LMX: image.lm2:11274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11274) · [egl.xml:1835](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46eb99aacb8c6adc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11419)

  **Форма вызова [`eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11419):**

  ```lm2
  image\gpu\sdl\eglSetStreamMetadataNV(input_dpy input_stream input_n input_offset input_size input_data)
  ```

  Источник: [SDL_egl.h:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2184) · [Адаптер LMX: image.lm2:11406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11406) · [egl.xml:1842](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1842)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5decf05daf5e8cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11899)

  **Форма вызова [`eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11899):**

  ```lm2
  image\gpu\sdl\eglSignalSyncKHR(input_dpy input_sync input_mode)
  ```

  Источник: [SDL_egl.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1175) · [Адаптер LMX: image.lm2:11890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11890) · [egl.xml:1851](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1851)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4ef8b4a12aaf0dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12377)

  **Форма вызова [`eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12377):**

  ```lm2
  image\gpu\sdl\eglSignalSyncNV(input_sync input_mode)
  ```

  Источник: [SDL_egl.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2281) · [Адаптер LMX: image.lm2:12370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12370) · [egl.xml:1857](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1857)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_390c0be95c56aff9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L11453)

  **Форма вызова [`eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L11453):**

  ```lm2
  image\gpu\sdl\eglStreamAcquireImageNV(input_dpy input_stream input_pImage input_sync)
  ```

  Источник: [SDL_egl.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2091) · [Адаптер LMX: image.lm2:11442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11442)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b219ae3fbf269aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11301)

  **Форма вызова [`eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11301):**

  ```lm2
  image\gpu\sdl\eglStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1206) · [Адаптер LMX: image.lm2:11290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11290) · [egl.xml:1862](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1862)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f6aa49eb42bf131).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11467)

  **Форма вызова [`eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11467):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerAcquireAttribKHR(input_dpy input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1225) · [Адаптер LMX: image.lm2:11458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11458)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_855233d3db5f5daf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L11192)

  **Форма вызова [`eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L11192):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerAcquireKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1240) · [Адаптер LMX: image.lm2:11173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67d99719f59b49b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L11474)

  **Форма вызова [`eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L11474):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerGLTextureExternalAttribsNV(input_dpy input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2103) · [Адаптер LMX: image.lm2:11458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11458)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_47baf6dd795c2636).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L11198)

  **Форма вызова [`eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L11198):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerGLTextureExternalKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1239) · [Адаптер LMX: image.lm2:11173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8afed72a0428db1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L11251)

  **Форма вызова [`eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L11251):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerOutputEXT(input_dpy input_stream input_layer)
  ```

  Источник: [SDL_egl.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1800) · [Адаптер LMX: image.lm2:11242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11242) · [egl.xml:1891](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b94ffe1c6133cb1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L11210)

  **Форма вызова [`eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L11210):**

  ```lm2
  image\gpu\sdl\eglStreamFlushNV(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2153) · [Адаптер LMX: image.lm2:11173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d464b27844a3761).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L11437)

  **Форма вызова [`eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L11437):**

  ```lm2
  image\gpu\sdl\eglStreamImageConsumerConnectNV(input_dpy input_stream input_num_modifiers input_modifiers input_attrib_list)
  ```

  Источник: [SDL_egl.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2089) · [Адаптер LMX: image.lm2:11424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11424) · [egl.xml:2055](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d65b5f934b4b85a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L3017)

  **Форма вызова [`eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L3017):**

  ```lm2
  image\gpu\sdl\eglTerminate(input_dpy)
  ```

  Источник: [SDL_egl.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-678) · [Адаптер LMX: image.lm2:3012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3012) · [eglTerminate.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglTerminate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_633462e1bcea5d1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12349)

  **Форма вызова [`eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12349):**

  ```lm2
  image\gpu\sdl\eglUnbindWaylandDisplayWL(input_dpy input_display)
  ```

  Источник: [SDL_egl.h:2334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2334) · [Адаптер LMX: image.lm2:12336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12336) · [egl.xml:2038](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2038)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfba6186f9744452).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12012)

  **Форма вызова [`eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12012):**

  ```lm2
  image\gpu\sdl\eglUnsignalSyncEXT(input_dpy input_sync input_attrib_list)
  ```

  Источник: [SDL_egl.h:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1862) · [Адаптер LMX: image.lm2:11996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ea7329d53a067c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L46379)

  **Форма вызова [`eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L46379):**

  ```lm2
  image\gpu\sdl\eglWaitClient()
  ```

  Источник: [SDL_egl.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-755) · [Адаптер LMX: image.lm2:46369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3205d64c8342ab79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L46384)

  **Форма вызова [`eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L46384):**

  ```lm2
  image\gpu\sdl\eglWaitGL()
  ```

  Источник: [SDL_egl.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-679) · [Адаптер LMX: image.lm2:46369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e53c107c7874eeaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L3344)

  **Форма вызова [`eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L3344):**

  ```lm2
  image\gpu\sdl\eglWaitNative(input_engine)
  ```

  Источник: [SDL_egl.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-680) · [Адаптер LMX: image.lm2:3339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3339) · [eglWaitNative.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglWaitNative.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_769e33f6e30797e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11959)

  **Форма вызова [`eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11959):**

  ```lm2
  image\gpu\sdl\eglWaitSync(input_dpy input_sync input_flags)
  ```

  Источник: [SDL_egl.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-860) · [Адаптер LMX: image.lm2:11950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11950) · [egl.xml:1983](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7357477a05f92287).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11913)

  **Форма вызова [`eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11913):**

  ```lm2
  image\gpu\sdl\eglWaitSyncKHR(input_dpy input_sync input_flags)
  ```

  Источник: [SDL_egl.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1312) · [Адаптер LMX: image.lm2:11904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11904) · [egl.xml:1989](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69e5607e8ffac7ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L56528)

  Android: получить собственный handle активности

  **Форма вызова [`sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L56528):**

  ```lm2
  image\gpu\sokol\sapp_android_get_native_activity()
  ```

  **Реализация в заголовке:** [sokol_app.h:15221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15221) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_app.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2316) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_app.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2317) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0dc38fbfb164aaeb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2317 (sokol: sapp_android_get_native_activity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2317) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

- [`image\gpu\sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L56047)

  свяжите собственное изображение курсора мыши с записью перечисления sapp_mouse_cursor

  **Форма вызова [`sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L56047):**

  ```lm2
  image\gpu\sokol\sapp_bind_mouse_cursor_image(input_cursor input_desc)
  ```

  **Реализация в заголовке:** [sokol_app.h:14823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14823) · [Адаптер LMX: image.lm2:56039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56039)

  Источник: [sokol_app.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2243) · [Адаптер LMX: image.lm2:56039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56039) · [sokol_app.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2244) · [Адаптер LMX: image.lm2:56039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56039)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4280226fe6e1f2d1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2244 (sokol: sapp_bind_mouse_cursor_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2244) · [Адаптер LMX: image.lm2:56039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56039)

- [`image\gpu\sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L56546)

  EGL: получить object EGLContext

  **Форма вызова [`sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L56546):**

  ```lm2
  image\gpu\sokol\sapp_egl_get_context()
  ```

  **Реализация в заголовке:** [sokol_app.h:14728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14728) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_app.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2283) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_app.h:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2284) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_88a795716111079c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2284 (sokol: sapp_egl_get_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2284) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

- [`image\gpu\sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L56552)

  EGL: получить object EGLDisplay

  **Форма вызова [`sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L56552):**

  ```lm2
  image\gpu\sokol\sapp_egl_get_display()
  ```

  **Реализация в заголовке:** [sokol_app.h:14717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14717) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_app.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2281) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_app.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2282) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2e1b6fe12d0bd646).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2282 (sokol: sapp_egl_get_display)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2282) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

<a id="family-context-input"></a>
### Курсор и ввод

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс касания в текущем событии. |
| `lock` | Блокировка курсора, его видимость и выбранная форма. |
| `request`, `str` | Запрос доступа к перетаскиваемому файлу либо текст буфера обмена. |

- [`image\gpu\sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L56519)

  прочитать string из буфера обмена (обычно во время SAPP_EVENTTYPE_CLIPBOARD_PASTED)

  **Форма вызова [`sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L56519):**

  ```lm2
  image\gpu\sokol\sapp_get_clipboard_string()
  ```

  **Реализация в заголовке:** [sokol_app.h:14914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14914) · [Адаптер LMX: image.lm2:56513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56513)

  Источник: [sokol_app.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2267) · [Адаптер LMX: image.lm2:56513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56513) · [sokol_app.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2268) · [Адаптер LMX: image.lm2:56513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56513)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f719405f94d55f13).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2268 (sokol: sapp_get_clipboard_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2268) · [Адаптер LMX: image.lm2:56513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56513)

- [`image\gpu\sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L55529)

  получает пути к удаленным файлам

  **Форма вызова [`sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L55529):**

  ```lm2
  image\gpu\sokol\sapp_get_dropped_file_path(input_index)
  ```

  **Реализация в заголовке:** [sokol_app.h:14979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14979) · [Адаптер LMX: image.lm2:55523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55523)

  Источник: [sokol_app.h:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2275) · [Адаптер LMX: image.lm2:55523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55523) · [sokol_app.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2276) · [Адаптер LMX: image.lm2:55523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55523)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f67e8a425105e334).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2276 (sokol: sapp_get_dropped_file_path)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2276) · [Адаптер LMX: image.lm2:55523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55523)

- [`image\gpu\sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L56855)

  получить текущий type курсора мыши

  **Форма вызова [`sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L56855):**

  ```lm2
  image\gpu\sokol\sapp_get_mouse_cursor()
  ```

  **Реализация в заголовке:** [sokol_app.h:14819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14819) · [Адаптер LMX: image.lm2:56849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56849)

  Источник: [sokol_app.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2241) · [Адаптер LMX: image.lm2:56849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56849) · [sokol_app.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2242) · [Адаптер LMX: image.lm2:56849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56849)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_37d26a94174446af).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2242 (sokol: sapp_get_mouse_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2242) · [Адаптер LMX: image.lm2:56849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56849)

- [`image\gpu\sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L56693)

  получает общее количество удаленных файлов (после события SAPP_EVENTTYPE_FILES_DROPPED)

  **Форма вызова [`sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L56693):**

  ```lm2
  image\gpu\sokol\sapp_get_num_dropped_files()
  ```

  **Реализация в заголовке:** [sokol_app.h:14972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14972) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  Источник: [sokol_app.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2273) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687) · [sokol_app.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2274) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4a53f0adacf3d09f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2274 (sokol: sapp_get_num_dropped_files)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2274) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

- [`image\gpu\sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L57374)

  HTML5: асинхронно загружать содержимое переброшенного файла.

  **Форма вызова [`sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L57374):**

  ```lm2
  image\gpu\sokol\sapp_html5_fetch_dropped_file(input_request)
  ```

  **Реализация в заголовке:** [sokol_app.h:15004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15004) · [Адаптер LMX: image.lm2:57368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57368)

  Источник: [sokol_app.h:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2290) · [Адаптер LMX: image.lm2:57368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57368) · [sokol_app.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2291) · [Адаптер LMX: image.lm2:57368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57368)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f9c702824701754a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2291 (sokol: sapp_html5_fetch_dropped_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2291) · [Адаптер LMX: image.lm2:57368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57368)

- [`image\gpu\sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L55551)

  HTML5: получить размер переброшенного файла в byte.

  **Форма вызова [`sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L55551):**

  ```lm2
  image\gpu\sokol\sapp_html5_get_dropped_file_size(input_index)
  ```

  <a id="worked-capi_083771a9cc950cc0"></a>
  **Пример на LMX · `sapp_html5_get_dropped_file_size`**

  Сравним результат `sapp_html5_get_dropped_file_size` с порогом 16, включая саму границу.

  ```lm2
  uint32_t: measured := image\gpu\sokol\sapp_html5_get_dropped_file_size(index)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [sokol_app.h:14991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14991) · [Адаптер LMX: image.lm2:55545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55545)

  Источник: [sokol_app.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2288) · [Адаптер LMX: image.lm2:55545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55545) · [sokol_app.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2289) · [Адаптер LMX: image.lm2:55545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55545)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_083771a9cc950cc0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2289 (sokol: sapp_html5_get_dropped_file_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2289) · [Адаптер LMX: image.lm2:55545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55545)

- [`image\gpu\sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L56785)

  вернуть true, если в данный момент отображается экранная клавиатура мобильного устройства

  **Форма вызова [`sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L56785):**

  ```lm2
  image\gpu\sokol\sapp_keyboard_shown()
  ```

  **Реализация в заголовке:** [sokol_app.h:14749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14749) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_app.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2225) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_app.h:2226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2226) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_09b7d6954ccbf63e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2226 (sokol: sapp_keyboard_shown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2226) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

- [`image\gpu\sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L56494)

  включить/выключить режим lock pointer мыши

  **Форма вызова [`sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L56494):**

  ```lm2
  image\gpu\sokol\sapp_lock_mouse(input_lock)
  ```

  **Реализация в заголовке:** [sokol_app.h:14794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14794) · [Адаптер LMX: image.lm2:56489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56489)

  Источник: [sokol_app.h:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2235) · [Адаптер LMX: image.lm2:56489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56489) · [sokol_app.h:2236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2236) · [Адаптер LMX: image.lm2:56489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56489)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ba882ce11468e55a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2236 (sokol: sapp_lock_mouse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2236) · [Адаптер LMX: image.lm2:56489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56489)

- [`image\gpu\sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L56791)

  возвращает true, если находится в режиме lock pointer мыши (это может переключиться через несколько frame)

  **Форма вызова [`sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L56791):**

  ```lm2
  image\gpu\sokol\sapp_mouse_locked()
  ```

  **Реализация в заголовке:** [sokol_app.h:14808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14808) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_app.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2237) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_app.h:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2238) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_855b2eeaa5fe6064).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2238 (sokol: sapp_mouse_locked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2238) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

- [`image\gpu\sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L56797)

  показать или скрыть курсор мыши

  **Форма вызова [`sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L56797):**

  ```lm2
  image\gpu\sokol\sapp_mouse_shown()
  ```

  **Реализация в заголовке:** [sokol_app.h:14790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14790) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_app.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2233) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_app.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2234) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6c5c5270c1bb6cbc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2234 (sokol: sapp_mouse_shown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2234) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

- [`image\gpu\sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L55046)

  записать string в буфер обмена

  **Форма вызова [`sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L55046):**

  ```lm2
  image\gpu\sokol\sapp_set_clipboard_string(input_str)
  ```

  **Реализация в заголовке:** [sokol_app.h:14895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14895) · [Адаптер LMX: image.lm2:55041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55041)

  Источник: [sokol_app.h:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2265) · [Адаптер LMX: image.lm2:55041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55041) · [sokol_app.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2266) · [Адаптер LMX: image.lm2:55041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55041)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8876c61ce2715fb6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2266 (sokol: sapp_set_clipboard_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2266) · [Адаптер LMX: image.lm2:55041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55041)

<a id="family-context-properties"></a>
### Параметры окна и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `window` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `desc`, `props` | Настройки приложения/окна, объект свойств и описание значков окна. |
| `format_flags`, `texture`, `name` | Проверяемые форматы GPU, текстура или имя запрашиваемой возможности/драйвера. |

- [`image\gpu\GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L10314)

  Проверяет поддержку среды выполнения GPU.

  **Результат:** true, если поддерживается, и false в противном случае.

  **Форма вызова [`SDL_GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L10314):**

  ```lm2
  image\gpu\sdl\GPUSupportsProperties(input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUDeviceWithProperties

  </details>

  **Реализация C:** [SDL_gpu.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-685)

  Источник: [SDL_gpu.h:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2217) · [Адаптер LMX: image.lm2:10307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10307) · [SDL_gpu.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2227) · [Адаптер LMX: image.lm2:10307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10307)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad759623fa6b061e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GPUSupportsProperties](https://wiki.libsdl.org/SDL3/SDL_GPUSupportsProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L43597)

  Проверяет поддержку среды выполнения GPU.

  **Результат:** true, если поддерживается, и false в противном случае.

  **Форма вызова [`SDL_GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L43597):**

  ```lm2
  image\gpu\sdl\GPUSupportsShaderFormats(input_format_flags input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-668)

  Источник: [SDL_gpu.h:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2200) · [Адаптер LMX: image.lm2:43588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43588) · [SDL_gpu.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2213) · [Адаптер LMX: image.lm2:43588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d2ba5973fde80cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GPUSupportsShaderFormats](https://wiki.libsdl.org/SDL3/SDL_GPUSupportsShaderFormats) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L46958)

  Возвращает имя серверной части, использованной для создания context GPU.

  **Результат:** имя драйвера устройства или NULL в случае ошибки.

  **Форма вызова [`SDL_GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L46958):**

  ```lm2
  image\gpu\sdl\GetGPUDeviceDriver(input_device)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-781)

  Источник: [SDL_gpu.h:2467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2467) · [Адаптер LMX: image.lm2:46951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46951) · [SDL_gpu.h:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2475) · [Адаптер LMX: image.lm2:46951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46951)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb87f3ac1dcc4be0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetGPUDeviceDriver](https://wiki.libsdl.org/SDL3/SDL_GetGPUDeviceDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L46947)

  Получите свойства, связанные с устройством GPU.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L46947):**

  ```lm2
  image\gpu\sdl\GetGPUDeviceProperties(input_device)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Все свойства являются необязательными и могут различаться в зависимости от версии GPU и версии SDL.

  Следующие свойства предоставляются SDL:

  `SDL_PROP_GPU_DEVICE_NAME_STRING`: . Содержит имя базового устройства, сообщенное системным драйвером. Эта string не имеет стандартизированного format, сильно несовместима между аппаратными устройствами и драйверами и может измениться в любое время. Не пытайтесь анализировать эту string, так как в какой-то момент в будущем она обязательно потерпит неудачу, когда будут обновлены системные драйверы, представлены новые аппаратные устройства или когда SDL добавит новые серверные части GPU или изменит существующие.

  На практике встречались следующие string:

  - GTX 970
  - GeForce GTX 970
  - NVIDIA GeForce GTX 970
  - Microsoft Direct3D12 (NVIDIA GeForce GTX 970)
  - NVIDIA Graphics Device
  - GeForce GPU
  - P106-100
  - AMD 15D8:C9
  - AMD Custom GPU 0405
  - AMD Radeon (TM) Graphics
  - ASUS Radeon RX 470 Series
  - Intel(R) Arc(tm) A380 Graphics (DG2)
  - Virtio-GPU Venus (NVIDIA TITAN V)
  - SwiftShader Device (LLVM 16.0.0)
  - llvmpipe (LLVM 15.0.4, 256 bits)
  - Microsoft Basic Render Driver
  - unknown device

  В приведенном выше списке показано, что одно и то же устройство может иметь разные format, имя поставщика может появляться или не появляться в string, включенное имя поставщика может не совпадать с названием поставщика набора микросхем на устройстве, некоторые производители включают псевдоюридические знаки, а другие нет, некоторые устройства могут не использовать в string маркетинговое название, string устройства может быть заключена в имя интерфейса перевода, устройство может эмулироваться в программном обеспечении или string может содержать общий текст, который вообще не идентифицирует устройство.

  `SDL_PROP_GPU_DEVICE_DRIVER_NAME_STRING`: Содержит сообщенное пользователем имя базового системного драйвера.

  На практике встречались следующие string:

  - Intel Corporation
  - Intel open-source Mesa driver
  - Qualcomm Technologies Inc. Adreno Vulkan Driver
  - MoltenVK
  - Mali-G715
  - venus

  `SDL_PROP_GPU_DEVICE_DRIVER_VERSION_STRING`: Содержит версию базового системного драйвера, сообщенную пользователем. Это относительно короткая string версии в неопределенном format. Если SDL_PROP_GPU_DEVICE_DRIVER_INFO_STRING доступен, то это свойство должно быть предпочтительнее этого, поскольку оно может содержать дополнительную информацию, полезную для определения точной версии используемого драйвера.

  На практике встречались следующие string:

  - 53.0.0
  - 0.405.2463
  - 32.0.15.6614

  `SDL_PROP_GPU_DEVICE_DRIVER_INFO_STRING`:  Содержит подробную информацию о версии базового системного драйвера, сообщаемую драйвером. Это произвольная string без стандартизированного format, которая может содержать символы новой string. Это свойство должно быть предпочтительнее SDL_PROP_GPU_DEVICE_DRIVER_VERSION_STRING, если оно доступно, поскольку оно обычно содержит ту же информацию, но в format, который легче читать.

  На практике встречались следующие string:

  - 101.6559
  - 1.2.11
  - Mesa 21.2.2 (LLVM 12.0.1)
  - Mesa 22.2.0-devel (git-f226222 2022-04-14 impish-oibaf-ppa)
  - v1.r53p0-00eac0.824c4f31403fb1fbf8ee1042422c2129

  Также было замечено, что эта string является многострочной (с завершающим символом новой string):

  ```
  Driver Build: 85da404, I46ff5fc46f, 1606794520
  Date: 11/30/20
  Compiler Version: EV031.31.04.01
  Driver Branch: promo490_3_Google
  ```

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_gpu.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-793)

  Источник: [SDL_gpu.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2488) · [Адаптер LMX: image.lm2:46940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46940) · [SDL_gpu.h:2590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2590) · [Адаптер LMX: image.lm2:46940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46940)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a88584c9abe50328).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetGPUDeviceProperties](https://wiki.libsdl.org/SDL3/SDL_GetGPUDeviceProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L47115)

  Верните устройство GPU, используемое средством рендеринга.

  **Результат:** устройство GPU, используемое средством рендеринга, или NULL, если средство рендеринга не является средством рендеринга GPU; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L47115):**

  ```lm2
  image\gpu\sdl\GetGPURendererDevice(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_render.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1306)

  Источник: [SDL_render.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-389) · [Адаптер LMX: image.lm2:47107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47107) · [SDL_render.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-400) · [Адаптер LMX: image.lm2:47107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27184c2d7def8607).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetGPURendererDevice](https://wiki.libsdl.org/SDL3/SDL_GetGPURendererDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L47231)

  Получите средство визуализации, связанное с окном.

  **Результат:** context рендеринга в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L47231):**

  ```lm2
  image\gpu\sdl\GetRenderer(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1339)

  Источник: [SDL_render.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-423) · [Адаптер LMX: image.lm2:47224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47224) · [SDL_render.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-434) · [Адаптер LMX: image.lm2:47224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47224)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_118141c35c2b3609).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderer](https://wiki.libsdl.org/SDL3/SDL_GetRenderer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L47193)

  Получите средство визуализации, создавшее SDL_Texture.

  **Результат:** pointer на SDL_Renderer, создавший texture, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L47193):**

  ```lm2
  image\gpu\sdl\GetRendererFromTexture(input_texture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1905)

  Источник: [SDL_render.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-966) · [Адаптер LMX: image.lm2:47185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47185) · [SDL_render.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-977) · [Адаптер LMX: image.lm2:47185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63578cd71f6d8a33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRendererFromTexture](https://wiki.libsdl.org/SDL3/SDL_GetRendererFromTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L47044)

  Получите имя рендерера.

  **Результат:** имя выбранного рендерера или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L47044):**

  ```lm2
  image\gpu\sdl\GetRendererName(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateRenderer
  са: SDL_CreateRendererWithProperties

  </details>

  **Реализация C:** [SDL_render.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1350)

  Источник: [SDL_render.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-449) · [Адаптер LMX: image.lm2:47037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47037) · [SDL_render.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-463) · [Адаптер LMX: image.lm2:47037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47037)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3cf8819ad0d6a20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRendererName](https://wiki.libsdl.org/SDL3/SDL_GetRendererName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L47033)

  Получите свойства, связанные с средством визуализации.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L47033):**

  ```lm2
  image\gpu\sdl\GetRendererProperties(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие свойства, доступные read-only, предоставляются SDL:

  - `SDL_PROP_RENDERER_NAME_STRING`:  — имя драйвера рендеринга.
  - `SDL_PROP_RENDERER_WINDOW_POINTER`: окно, в котором отображается рендеринг, если таковой имеется
  - `SDL_PROP_RENDERER_SURFACE_POINTER`: поверхность, на которой отображается рендеринг, если это программный рендерер без окна
  - `SDL_PROP_RENDERER_VSYNC_NUMBER`: текущая настройка вертикальной синхронизации.
  - `SDL_PROP_RENDERER_MAX_TEXTURE_SIZE_NUMBER`: максимальная ширина и высота texture.
  - `SDL_PROP_RENDERER_TEXTURE_FORMATS_POINTER`: (const SDL_PixelFormat *) array format пикселей, оканчивающийся SDL_PIXELFORMAT_UNKNOWN,
  представляющие доступные texture format для этого средства визуализации.
  - `SDL_PROP_RENDERER_TEXTURE_WRAPPING_BOOLEAN`: true, если средство рендеринга поддерживает SDL_TEXTURE_ADDRESS_WRAP для texture, не являющихся степенью двойки.
  - `SDL_PROP_RENDERER_OUTPUT_COLORSPACE_NUMBER`: значение SDL_Colorspace, описывающее цветовое пространство для вывода на дисплей, по умолчанию равно SDL_COLORSPACE_SRGB.
  - `SDL_PROP_RENDERER_HDR_ENABLED_BOOLEAN`: true, если выходное цветовое пространство — SDL_COLORSPACE_SRGB_LINEAR и средство визуализации отображается на дисплее с включенным HDR. Это свойство может изменяться динамически при отправке SDL_EVENT_WINDOW_HDR_STATE_CHANGED.
  - `SDL_PROP_RENDERER_SDR_WHITE_POINT_FLOAT`: значение белого цвета SDR в
  Цветовое пространство SDL_COLORSPACE_SRGB_LINEAR. Когда HDR включен, это значение автоматически умножается на цветовую шкалу. Это свойство может изменяться динамически при отправке SDL_EVENT_WINDOW_HDR_STATE_CHANGED.
  - `SDL_PROP_RENDERER_HDR_HEADROOM_FLOAT`: дополнительный расширенный динамический диапазон, который может отображаться с помощью точки белого SDR. Если HDR не включен, это будет 1.0. Это свойство может изменяться динамически при отправке SDL_EVENT_WINDOW_HDR_STATE_CHANGED.

  С помощью рендерера direct3d:

  - `SDL_PROP_RENDERER_D3D9_DEVICE_POINTER`: связанный Idirect3dDevice9.
  с рендерером

  С рендерером direct3d11:

  - `SDL_PROP_RENDERER_D3D11_DEVICE_POINTER`: устройство ID3D11Device, связанное с модулем рендеринга.
  - `SDL_PROP_RENDERER_D3D11_SWAPCHAIN_POINTER`: IDXGISwapChain1, связанный с средством визуализации. Это может измениться при изменении размера окна.

  С рендерером direct3d12:

  - `SDL_PROP_RENDERER_D3D12_DEVICE_POINTER`: устройство ID3D12Device, связанное с средством рендеринга.
  - `SDL_PROP_RENDERER_D3D12_SWAPCHAIN_POINTER`: IDXGISwapChain4, связанный с средством визуализации.
  - `SDL_PROP_RENDERER_D3D12_COMMAND_QUEUE_POINTER`: ID3D12CommandQueue, связанный с средством рендеринга.

  С помощью рендерера Vulkan:

  - `SDL_PROP_RENDERER_VULKAN_INSTANCE_POINTER`: VkInstance, связанный с средством рендеринга.
  - `SDL_PROP_RENDERER_VULKAN_SURFACE_NUMBER`: VkSurfaceKHR, связанный с рендерером.
  - `SDL_PROP_RENDERER_VULKAN_PHYSICAL_DEVICE_POINTER`: VkPhysicalDevice, связанный с средством рендеринга.
  - `SDL_PROP_RENDERER_VULKAN_DEVICE_POINTER`: VkDevice, связанный с рендерером.
  - `SDL_PROP_RENDERER_VULKAN_GRAPHICS_QUEUE_FAMILY_INDEX_NUMBER`: index семейства queue, используемый для рендеринга.
  - `SDL_PROP_RENDERER_VULKAN_PRESENT_QUEUE_FAMILY_INDEX_NUMBER`: index семейства queue, используемый для представления.
  - `SDL_PROP_RENDERER_VULKAN_SWAPCHAIN_IMAGE_COUNT_NUMBER`: количество изображений цепочки обмена или потенциальных frame в полете, используемых средством рендеринга Vulkan.

  С рендерером графического процессора:

  - `SDL_PROP_RENDERER_GPU_DEVICE_POINTER`: SDL_GPUDevice, связанный с средством рендеринга.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1357)

  Источник: [SDL_render.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-465) · [Адаптер LMX: image.lm2:47026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47026) · [SDL_render.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-551) · [Адаптер LMX: image.lm2:47026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47026)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d3c9f24319558dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRendererProperties](https://wiki.libsdl.org/SDL3/SDL_GetRendererProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L57116)

  отменить ожидающий выход (когда получен SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L57116):**

  ```lm2
  image\gpu\sokol\sapp_cancel_quit()
  ```

  **Реализация в заголовке:** [sokol_app.h:14882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14882) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_app.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2253) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_app.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2254) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_20d3718a1efdda46).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2254 (sokol: sapp_cancel_quit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2254) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L56864)

  получить format пикселей цветового framebuffer по умолчанию

  **Форма вызова [`sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L56864):**

  ```lm2
  image\gpu\sokol\sapp_color_format()
  ```

  **Реализация в заголовке:** [sokol_app.h:14632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14632) · [Адаптер LMX: image.lm2:56858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56858)

  Источник: [sokol_app.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2213) · [Адаптер LMX: image.lm2:56858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56858) · [sokol_app.h:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2214) · [Адаптер LMX: image.lm2:56858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56858)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c82c74ae38032841).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2214 (sokol: sapp_color_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2214) · [Адаптер LMX: image.lm2:56858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56858)

- [`image\gpu\sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L56870)

  получить format пикселей глубины framebuffer по умолчанию

  **Форма вызова [`sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L56870):**

  ```lm2
  image\gpu\sokol\sapp_depth_format()
  ```

  **Реализация в заголовке:** [sokol_app.h:14701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14701) · [Адаптер LMX: image.lm2:56858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56858)

  Источник: [sokol_app.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2215) · [Адаптер LMX: image.lm2:56858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56858) · [sokol_app.h:2216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2216) · [Адаптер LMX: image.lm2:56858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56858)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fa045acd9bd93e4f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2216 (sokol: sapp_depth_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2216) · [Адаптер LMX: image.lm2:56858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56858)

- [`image\gpu\sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L56672)

  возвращает коэффициент масштабирования dpi (пиксели окна в пиксели framebuffer)

  **Форма вызова [`sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L56672):**

  ```lm2
  image\gpu\sokol\sapp_dpi_scale()
  ```

  **Реализация в заголовке:** [sokol_app.h:14713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14713) · [Адаптер LMX: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56666)

  Источник: [sokol_app.h:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2221) · [Адаптер LMX: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56666) · [sokol_app.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2222) · [Адаптер LMX: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56666)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9080c6cabed50b03).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2222 (sokol: sapp_dpi_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2222) · [Адаптер LMX: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56666)

- [`image\gpu\sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L56846)

  получить информацию о среде выполнения

  **Форма вызова [`sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L56846):**

  ```lm2
  image\gpu\sokol\sapp_get_environment()
  ```

  **Реализация в заголовке:** [sokol_app.h:15040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15040) · [Адаптер LMX: image.lm2:56840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56840)

  Источник: [sokol_app.h:2198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2198) · [Адаптер LMX: image.lm2:56840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56840) · [sokol_app.h:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2199) · [Адаптер LMX: image.lm2:56840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56840)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7fd7ba67608b0f7f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2199 (sokol: sapp_get_environment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2199) · [Адаптер LMX: image.lm2:56840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56840)

- [`image\gpu\sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L56699)

  GL: получить основную версию

  **Форма вызова [`sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L56699):**

  ```lm2
  image\gpu\sokol\sapp_gl_get_major_version()
  ```

  **Реализация в заголовке:** [sokol_app.h:15179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15179) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  Источник: [sokol_app.h:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2304) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687) · [sokol_app.h:2305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2305) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c4b7cf648a223473).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2305 (sokol: sapp_gl_get_major_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2305) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

- [`image\gpu\sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L56705)

  GL: получить минорную версию

  **Форма вызова [`sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L56705):**

  ```lm2
  image\gpu\sokol\sapp_gl_get_minor_version()
  ```

  **Реализация в заголовке:** [sokol_app.h:15188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15188) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  Источник: [sokol_app.h:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2306) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687) · [sokol_app.h:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2307) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5f5665eced2a0e2a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2307 (sokol: sapp_gl_get_minor_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2307) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

- [`image\gpu\sapp_height`](../../docs/core_catalog/bindings/image.lm2#L56711)

  возвращает текущую высоту фреймбуфера в пикселях

  **Форма вызова [`sapp_height`](../../docs/core_catalog/bindings/image.lm2#L56711):**

  ```lm2
  image\gpu\sokol\sapp_height()
  ```

  **Реализация в заголовке:** [sokol_app.h:14624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14624) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  Источник: [sokol_app.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2209) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687) · [sokol_app.h:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2210) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_49df59d9cce996ad).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2210 (sokol: sapp_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2210) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

- [`image\gpu\sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L56678)

  то же, что sapp_height(), но возвращает float

  **Форма вызова [`sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L56678):**

  ```lm2
  image\gpu\sokol\sapp_heightf()
  ```

  <a id="worked-capi_92c9b5f64733519e"></a>
  **Пример на LMX · `sapp_heightf`**

  Разделим экран горизонтально между двумя игроками.

  ```lm2
  float: height := image\gpu\sokol\sapp_heightf(), halfHeight := height / 2.0
  ```

  При высоте 1080 пикселей каждый вид получит по 540.

  **Реализация в заголовке:** [sokol_app.h:14628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14628) · [Адаптер LMX: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56666)

  Источник: [sokol_app.h:2211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2211) · [Адаптер LMX: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56666) · [sokol_app.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2212) · [Адаптер LMX: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56666)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_92c9b5f64733519e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2212 (sokol: sapp_heightf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2212) · [Адаптер LMX: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56666)

- [`image\gpu\sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L56767)

  возвращает true, когда high_dpi был запрошен и фактически выполняется в сценарии с высоким разрешением

  **Форма вызова [`sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L56767):**

  ```lm2
  image\gpu\sokol\sapp_high_dpi()
  ```

  **Реализация в заголовке:** [sokol_app.h:14709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14709) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_app.h:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2219) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_app.h:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2220) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_61014fbc9ed4db07).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2220 (sokol: sapp_high_dpi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2220) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

- [`image\gpu\sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L56779)

  возвращает true после инициализации приложения sokol

  **Форма вызова [`sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L56779):**

  ```lm2
  image\gpu\sokol\sapp_isvalid()
  ```

  **Реализация в заголовке:** [sokol_app.h:14579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14579) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_app.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2203) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_app.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2204) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8258145ffae37235).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2204 (sokol: sapp_isvalid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2204) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

- [`image\gpu\sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L56837)

  вернуть копию structure sapp_desc

  **Форма вызова [`sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L56837):**

  ```lm2
  image\gpu\sokol\sapp_query_desc()
  ```

  **Реализация в заголовке:** [sokol_app.h:14587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14587) · [Адаптер LMX: image.lm2:56831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56831)

  Источник: [sokol_app.h:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2249) · [Адаптер LMX: image.lm2:56831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56831) · [sokol_app.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2250) · [Адаптер LMX: image.lm2:56831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56831)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8357d0cbe844e672).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2250 (sokol: sapp_query_desc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2250) · [Адаптер LMX: image.lm2:56831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56831)

- [`image\gpu\sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L57128)

  инициировать "hard quit" (закрыть приложение без отправки SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L57128):**

  ```lm2
  image\gpu\sokol\sapp_quit()
  ```

  **Реализация в заголовке:** [sokol_app.h:14886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14886) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_app.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2255) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_app.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2256) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_490a09576b9fb415).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2256 (sokol: sapp_quit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2256) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L57134)

  инициировать "soft quit" (отправляет SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L57134):**

  ```lm2
  image\gpu\sokol\sapp_request_quit()
  ```

  **Реализация в заголовке:** [sokol_app.h:14878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14878) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_app.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2251) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_app.h:2252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2252) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_da473aa61e98e4e4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2252 (sokol: sapp_request_quit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2252) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sapp_run`](../../docs/core_catalog/bindings/image.lm2#L57363)

  специальная function запуска для SOKOL_NO_ENTRY (в стандартном режиме это пустая заглушка)

  **Форма вызова [`sapp_run`](../../docs/core_catalog/bindings/image.lm2#L57363):**

  ```lm2
  image\gpu\sokol\sapp_run(input_desc)
  ```

  **Реализация в заголовке — варианты исходников:** [sokol_app.h:14548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14548) · [Адаптер LMX: image.lm2:57358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57358) · [sokol_app.h:14574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14574) · [Адаптер LMX: image.lm2:57358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57358)

  Источник: [sokol_app.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2278) · [Адаптер LMX: image.lm2:57358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57358) · [sokol_app.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2279) · [Адаптер LMX: image.lm2:57358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57358)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_235e5a78a9c0715a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2279 (sokol: sapp_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2279) · [Адаптер LMX: image.lm2:57358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57358)

- [`image\gpu\sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L56717)

  получить количество выборок framebuffer по умолчанию

  **Форма вызова [`sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L56717):**

  ```lm2
  image\gpu\sokol\sapp_sample_count()
  ```

  **Реализация в заголовке:** [sokol_app.h:14705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14705) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  Источник: [sokol_app.h:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2217) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687) · [sokol_app.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2218) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0d9435c8130395e8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2218 (sokol: sapp_sample_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2218) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

<a id="family-context-events"></a>
### События и время кадра

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ask` | Признак запроса подтверждения перед закрытием вкладки/окна приложения. |

- [`image\gpu\sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L57122)

  вызвать callback внутреннего события, чтобы использовать текущее событие (не пересылать на платформу)

  **Форма вызова [`sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L57122):**

  ```lm2
  image\gpu\sokol\sapp_consume_event()
  ```

  **Реализация в заголовке:** [sokol_app.h:14890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14890) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_app.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2257) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_app.h:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2258) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_80674dcc4a1400e8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2258 (sokol: sapp_consume_event)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2258) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L57103)

  получить текущий счетчик frame (для сравнения с sapp_event.frame_count)

  **Форма вызова [`sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L57103):**

  ```lm2
  image\gpu\sokol\sapp_frame_count()
  ```

  **Реализация в заголовке:** [sokol_app.h:14591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14591) · [Адаптер LMX: image.lm2:57097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57097)

  Источник: [sokol_app.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2259) · [Адаптер LMX: image.lm2:57097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57097) · [sokol_app.h:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2260) · [Адаптер LMX: image.lm2:57097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57097)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8f6d09523ef35872).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2260 (sokol: sapp_frame_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2260) · [Адаптер LMX: image.lm2:57097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57097)

- [`image\gpu\sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L56657)

  получить усредненную/сглаженную длительность frame в секундах

  **Форма вызова [`sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L56657):**

  ```lm2
  image\gpu\sokol\sapp_frame_duration()
  ```

  <a id="worked-capi_a6411ebad487be8d"></a>
  **Пример на LMX · `sapp_frame_duration`**

  Переведём среднюю длительность кадра из секунд в миллисекунды.

  ```lm2
  double: seconds := image\gpu\sokol\sapp_frame_duration(), milliseconds := seconds * 1000.0
  ```

  При частоте 60 кадров в секунду кадр длится около 16,67 мс.

  **Реализация в заголовке:** [sokol_app.h:14595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14595) · [Адаптер LMX: image.lm2:56651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56651)

  Источник: [sokol_app.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2261) · [Адаптер LMX: image.lm2:56651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56651) · [sokol_app.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2262) · [Адаптер LMX: image.lm2:56651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56651)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a6411ebad487be8d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2262 (sokol: sapp_frame_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2262) · [Адаптер LMX: image.lm2:56651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56651)

- [`image\gpu\sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L56663)

  получить 'raw' длительность нефильтрованного frame в секундах

  **Форма вызова [`sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L56663):**

  ```lm2
  image\gpu\sokol\sapp_frame_duration_unfiltered()
  ```

  **Реализация в заголовке:** [sokol_app.h:14612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14612) · [Адаптер LMX: image.lm2:56651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56651)

  Источник: [sokol_app.h:2263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2263) · [Адаптер LMX: image.lm2:56651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56651) · [sokol_app.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2264) · [Адаптер LMX: image.lm2:56651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56651)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_27d99a95fa7349c7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2264 (sokol: sapp_frame_duration_unfiltered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2264) · [Адаптер LMX: image.lm2:56651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56651)

- [`image\gpu\sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L56485)

  HTML5: включить или отключить аппаратное диалоговое окно "Leave Site?".

  **Форма вызова [`sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L56485):**

  ```lm2
  image\gpu\sokol\sapp_html5_ask_leave_site(input_ask)
  ```

  **Реализация в заголовке:** [sokol_app.h:15239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15239) · [Адаптер LMX: image.lm2:56480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56480)

  Источник: [sokol_app.h:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2286) · [Адаптер LMX: image.lm2:56480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56480) · [sokol_app.h:2287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2287) · [Адаптер LMX: image.lm2:56480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56480)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_115d6c5f6c6f923e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2287 (sokol: sapp_html5_ask_leave_site)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2287) · [Адаптер LMX: image.lm2:56480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56480)

<a id="family-context-environment"></a>
### Backend и окружение приложения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pname`, `params` | Селектор и данные расширения igloo; формат params задаётся выбранным pname. |

- [`image\gpu\glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L24902)

  **Форма вызова [`glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L24902):**

  ```lm2
  image\gpu\sdl\glIglooInterfaceSGIX(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12740) · [Адаптер LMX: image.lm2:24894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24894) · [gl.xml:16598](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5016b781c111bbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L56954)

  Скомпилированный API, доступный для запроса до того, как хост создаст context/устройство. Вместо этого восходящий sg_query_backend() описывает инициализированное состояние sg_setup.

  **Форма вызова [`lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L56954):**

  ```lm2
  image\gpu\sokol\lmx_sokol_compiled_backend()
  ```

  **Реализация C:** [sokol_renderer.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Fsrc%2Fsokol_renderer.c&lang=ru#line-9)

  Источник: [lmx_sokol_backend.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=ru#line-7) · [Адаптер LMX: image.lm2:56947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56947) · [lmx_sokol_backend.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=ru#line-9) · [Адаптер LMX: image.lm2:56947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56947)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d8a3397a06caea26).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L56761)

  GL: возвращает true, если context GLES.

  **Форма вызова [`sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L56761):**

  ```lm2
  image\gpu\sokol\sapp_gl_is_gles()
  ```

  <a id="worked-capi_e07b2847eda459da"></a>
  **Пример на LMX · `sapp_gl_is_gles`**

  Сохраним ответ `sapp_gl_is_gles` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sokol\sapp_gl_is_gles()
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_app.h:15197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15197) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_app.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2308) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_app.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2309) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e07b2847eda459da).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2309 (sokol: sapp_gl_is_gles)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2309) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
